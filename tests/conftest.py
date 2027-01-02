# -*- coding: utf-8 -*-
"""공통 테스트 설정.

2026-12-03: notify_mail은 08:00(KST) 전 실행이면 신규 항목 메일을 보류한다(하루 한 통 규칙).
테스트를 새벽에 돌려도 결과가 같도록, 기본적으로 "오늘 10:37 KST"로 시각을 고정한다.
시각을 따로 정하고 싶은 테스트는 `nm._now_kst`를 다시 monkeypatch하면 된다.
"""
from datetime import datetime

import pytest

from sources import notify_mail as nm


@pytest.fixture(autouse=True)
def _fixed_kst_clock(monkeypatch):
    fixed = datetime.now(nm._KST).replace(hour=10, minute=37, second=0, microsecond=0)
    monkeypatch.setattr(nm, "_now_kst", lambda: fixed)
    return fixed


@pytest.fixture(autouse=True)
def _scheduled_run(monkeypatch):
    """2027-01-02: 전원 메일은 예약 실행만 보낸다. 메일 테스트 대부분이 그 경로라 기본을 예약 실행으로 둔다
    (CI에서는 이 값이 push라 지정하지 않으면 결과가 달라진다). 실제 오늘 날짜로 도는 테스트가 그 이틀에만
    깨지지 않게 보류 날짜도 비운다 — 그 규칙은 test_mail_schedule_only.py가 실제 값으로 확인한다."""
    monkeypatch.setenv("GITHUB_EVENT_NAME", "schedule")
    monkeypatch.setattr(nm, "MAIL_HOLD_DATES", frozenset())
