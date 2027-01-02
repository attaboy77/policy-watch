# -*- coding: utf-8 -*-
"""전원 메일은 그날 08:00 이후 첫 예약 실행 한 번뿐, 그 외 실행은 관리자 [확인용] (2027-01-02 사용자 지시)."""
from datetime import datetime

import pytest

from sources import notify_mail as nm
from test_mail_daily_once import Harness, _FSS_FAIL, _item

ALL, ADMIN = ["a@x.com", "b@x.com"], ["admin@x.com"]
# conftest가 테스트마다 비우기 전의 실제 값
REAL_HOLD_DATES = nm.MAIL_HOLD_DATES


@pytest.fixture
def h(monkeypatch, tmp_path):
    h = Harness(monkeypatch, tmp_path)
    monkeypatch.setenv("MAIL_TO_ADMIN", ADMIN[0])
    h.items = [_item("a")]
    return h


def _event(monkeypatch, name):
    if name is None:
        monkeypatch.delenv("GITHUB_EVENT_NAME", raising=False)
    else:
        monkeypatch.setenv("GITHUB_EVENT_NAME", name)


def _files(h):
    return {n: (h.tmp / n).read_bytes() if (h.tmp / n).exists() else None for n in ("sent_log.json", "sent_keys.json")}


@pytest.mark.parametrize("event", ["push", "workflow_dispatch", "", None])
def test_non_scheduled_goes_to_admin_only_then_schedule_mails_everyone(h, monkeypatch, event):
    _event(monkeypatch, event)
    # 90일 지난 기록이 있어도 예약 실행이 아니면 파일을 정리하지 않는다
    (h.tmp / "sent_log.json").write_text('{"old": "2026-01-01"}', encoding="utf-8")
    before = _files(h)
    mails = h.run("09:00", [_item("a"), _item("b")])
    assert [m[3] for m in mails] == [ADMIN]
    assert mails[0][0].startswith("[확인용] [Policy Watch] 신규 1건") and "제목 b" in mails[0][1]
    assert _files(h) == before
    state = h.state()
    assert set(state["mail_pending"]) == {"b"}
    assert "last_mail_date" not in state and "mail_chance_date" not in state

    _event(monkeypatch, "schedule")
    mails = h.run("10:37", [_item("a"), _item("b")])
    assert [m[3] for m in mails] == [ALL]
    assert mails[0][0].startswith("[Policy Watch] 신규 1건") and "제목 b" in mails[0][1]
    assert h.state()["mail_pending"] == {} and "b" in h.sent_log()


def test_preview_shows_only_items_new_in_this_run(h, monkeypatch):
    assert h.run("06:37", [_item("a"), _item("b")]) == []  # 08:00 전 예약 실행 — 보류만
    assert set(h.state()["mail_pending"]) == {"b"}
    _event(monkeypatch, "push")
    assert h.run("07:00", [_item("a"), _item("b")]) == []  # 보류분만 있고 새로 잡힌 건 없음
    mails = h.run("07:30", [_item("a"), _item("b"), _item("c")])
    assert len(mails) == 1 and "제목 c" in mails[0][1] and "제목 b" not in mails[0][1]
    assert set(h.state()["mail_pending"]) == {"b", "c"}


def test_preview_after_daily_mail_keeps_that_days_record(h, monkeypatch):
    assert [m[3] for m in h.run("10:37", [_item("a"), _item("b")])] == [ALL]
    before, state = _files(h), h.state()
    _event(monkeypatch, "workflow_dispatch")
    assert [m[3] for m in h.run("13:00", [_item("a"), _item("b"), _item("c")])] == [ADMIN]
    assert _files(h) == before
    assert {k: h.state()[k] for k in ("last_mail_date", "mail_chance_date")} == {
        k: state[k] for k in ("last_mail_date", "mail_chance_date")}
    _event(monkeypatch, "schedule")
    assert h.run("14:37", [_item("a"), _item("b"), _item("c")]) == []
    mails = h.run("10:37", [_item("a"), _item("b"), _item("c")], day_offset=1)
    assert [m[3] for m in mails] == [ALL] and "제목 c" in mails[0][1]


def test_force_mail_with_nothing_new_goes_to_admin_only(h, monkeypatch):
    h.run("06:37", [_item("a"), _item("b")])
    _event(monkeypatch, "workflow_dispatch")
    monkeypatch.setenv("FORCE_MAIL", "true")
    mails = h.run("09:00", [_item("a"), _item("b")])
    assert [m[3] for m in mails] == [ADMIN] and mails[0][0].startswith("[확인용]") and "신규 0건" in mails[0][0]
    assert set(h.state()["mail_pending"]) == {"b"} and "mail_chance_date" not in h.state()


def test_first_scheduled_run_in_afternoon_mails_everyone(h):
    assert [m[3] for m in h.run("17:20", [_item("a"), _item("b")])] == [ALL]


def test_failed_send_is_retried_by_next_scheduled_run(h, monkeypatch):
    def boom(*a, **k):
        raise RuntimeError("smtp down")
    monkeypatch.setattr(nm, "send_via_gmail", boom)
    h.run("10:37", [_item("a"), _item("b")])
    assert "mail_chance_date" not in h.state()
    monkeypatch.setattr(nm, "send_via_gmail", lambda *a, **k: h.calls.append(a))
    mails = h.run("14:37", [_item("a"), _item("b")])
    assert [m[3] for m in mails] == [ALL] and "제목 b" in mails[0][1]


@pytest.mark.parametrize("event", ["schedule", "push"])
def test_ops_alert_still_admin_only(h, monkeypatch, event):
    _event(monkeypatch, event)
    mails = h.run("10:37", [_item("a")], failed=_FSS_FAIL)
    assert [m[3] for m in mails] == [ADMIN] and mails[0][0].startswith(nm.OPS_SUBJECT_PREFIX)


def test_new_year_weekend_held_then_monday_mails_all(h, monkeypatch):
    """2027-01-02(토)·03(일)은 예약 실행도 보류만, 01-04(월) 첫 예약 실행이 모아서 보낸다."""
    monkeypatch.setattr(nm, "MAIL_HOLD_DATES", REAL_HOLD_DATES)
    h.day = datetime(2027, 1, 2, tzinfo=nm._KST)
    news = _item("n", source={"type": "news"}, published_at="2027-01-01", urls={"news": "https://n.example/n"})
    assert h.run("14:37", [_item("a"), _item("b"), news]) == []
    assert h.run("10:37", [_item("a"), _item("b"), news, _item("c")], day_offset=1) == []
    assert set(h.state()["mail_pending"]) == {"b", "n", "c"} and h.sent_log() == {}
    _event(monkeypatch, "push")  # 이 이틀에도 확인용은 관리자에게 간다
    assert [m[3] for m in h.run("15:00", [_item("a"), _item("d")], day_offset=1)] == [ADMIN]
    _event(monkeypatch, "schedule")
    assert h.run("06:37", [_item("a")], day_offset=2) == []
    mails = h.run("10:37", [_item("a")], day_offset=2)
    assert [m[3] for m in mails] == [ALL]
    assert all(f"제목 {i}" in mails[0][1] for i in "bncd")


def test_hold_dates_are_only_those_two_days(monkeypatch):
    assert REAL_HOLD_DATES == {"2027-01-02", "2027-01-03"}
    monkeypatch.setattr(nm, "MAIL_HOLD_DATES", REAL_HOLD_DATES)
    for day in (9, 10):  # 다음 주말은 평소대로
        assert nm.mail_hold_reason(datetime(2027, 1, day, 10, tzinfo=nm._KST), {}, {}) is None
