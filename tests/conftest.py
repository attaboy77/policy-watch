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
