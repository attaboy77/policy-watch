# -*- coding: utf-8 -*-
"""수집 실패 알림(sources/crawl_alert.py) — 관리자에게만, 수집 코드와 무관하게 (2027-01-02)."""
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

from sources import _ops_mail, crawl_alert

ROOT = Path(__file__).resolve().parents[1]
RUN_URL = "https://github.com/o/r/actions/runs/123"


@pytest.fixture
def sent(monkeypatch):
    calls = []
    monkeypatch.setattr(_ops_mail, "send_via_gmail", lambda *a: calls.append(a))
    for key, value in {"GMAIL_USER": "u@gmail.com", "GMAIL_APP_PASSWORD": "pw", "MAIL_TO": "first@x.com,all@x.com",
                       "MAIL_TO_ADMIN": "admin@x.com", "RUN_URL": RUN_URL, "DASHBOARD_URL": ""}.items():
        monkeypatch.setenv(key, value)
    return calls


def test_sends_to_admin_only_with_run_url(sent):
    assert crawl_alert.main() == 0
    assert len(sent) == 1
    subject, text, html_body, recipients, user, password = sent[0]
    assert subject.startswith("[Policy Watch][점검] 수집 실패 - ")
    assert RUN_URL in text and RUN_URL in html_body
    assert recipients == ["admin@x.com"]
    assert (user, password) == ("u@gmail.com", "pw")


def test_falls_back_to_first_mail_to(sent, monkeypatch):
    monkeypatch.setenv("MAIL_TO_ADMIN", "")
    crawl_alert.main()
    assert sent[0][3] == ["first@x.com"]


def test_missing_settings_skip(sent, monkeypatch):
    monkeypatch.setenv("GMAIL_APP_PASSWORD", "")
    assert crawl_alert.main() == 0
    assert sent == []


def test_send_failure_is_visible(sent, monkeypatch):
    def boom(*a):
        raise OSError("smtp")
    monkeypatch.setattr(_ops_mail, "send_via_gmail", boom)
    assert crawl_alert.main() == 1


def test_runs_without_collector_code_packages_or_data(tmp_path):
    """수집 모듈·설치 패키지(-S)·data.json이 하나도 없어도 돈다. 메일 설정이 없으니 발송은 안 한다."""
    (tmp_path / "sources").mkdir()
    for name in ("__init__.py", "_ops_mail.py", "crawl_alert.py"):
        shutil.copy(ROOT / "sources" / name, tmp_path / "sources" / name)
    env = {k: v for k, v in os.environ.items() if not k.startswith(("GMAIL_", "MAIL_", "PYTHONPATH"))}
    r = subprocess.run([sys.executable, "-S", "-X", "utf8", "-m", "sources.crawl_alert"], cwd=tmp_path, env=env,
                       capture_output=True, encoding="utf-8", timeout=60)
    assert r.returncode == 0, r.stderr
    assert "건너뜁니다" in r.stdout


def test_workflow_alert_job():
    jobs = yaml.safe_load((ROOT / ".github/workflows/crawl.yml").read_text(encoding="utf-8"))["jobs"]
    alert = jobs["alert"]
    assert alert["needs"] == "crawl"
    assert alert["if"] == "failure() && needs.crawl.result == 'failure'"
    step = alert["steps"][-1]
    assert step["run"] == "python3 -m sources.crawl_alert"
    assert step["env"]["RUN_URL"].endswith("/actions/runs/${{ github.run_id }}")
    assert "MAIL_TO_ADMIN" in step["env"]
    assert not any("pip install" in s.get("run", "") for s in alert["steps"])
