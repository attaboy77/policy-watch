# -*- coding: utf-8 -*-
"""소스 실패 경고 "(연속 N일째)"를 날짜로 센다 (2026-12-03 사용자 지시).

consecutive_failures는 실패한 "실행 횟수"라 하루 3회 실행에서 하루 만에 "3일째"가 됐다.
source_health에 failing_since(실패 시작 KST 날짜)를 두고 N = 오늘 - failing_since + 1.
"""
from datetime import date

from sources import _source_health as sh
from sources import notify_mail as nm


def _fail(health, name, when):
    return sh.record_failure(health, name, "타임아웃", when)


class TestRecordFailingSince:
    def test_first_failure_sets_date_and_same_day_repeats_keep_it(self):
        h = {}
        for t in ("06:37", "10:37", "14:37"):
            _fail(h, "fss", f"2026-12-02T{t}:00+09:00")
        assert h["fss"]["failing_since"] == "2026-12-02"
        assert h["fss"]["consecutive_failures"] == 3  # 횟수 계산은 그대로

    def test_next_day_keeps_start_date(self):
        h = {}
        _fail(h, "fss", "2026-12-02T17:02:15+09:00")
        _fail(h, "fss", "2026-12-03T02:03:00+09:00")
        assert h["fss"]["failing_since"] == "2026-12-02"

    def test_success_clears_then_new_streak_restarts(self):
        h = {}
        _fail(h, "fss", "2026-12-02T17:02:15+09:00")
        sh.record_success(h, "fss", "2026-12-03T02:03:00+09:00")
        assert "failing_since" not in h["fss"] and h["fss"]["consecutive_failures"] == 0
        _fail(h, "fss", "2026-12-05T10:37:00+09:00")
        assert h["fss"]["failing_since"] == "2026-12-05"

    def test_entry_from_old_file_without_failures_starts_fresh(self):
        # 지금 data/source_health.json 모양(실패 중 아님, 새 필드 없음)
        h = {"fss": {"consecutive_failures": 0, "last_success_at": "2026-12-03T14:34:33+09:00",
                     "last_failure_at": "2026-12-02T17:02:15+09:00", "last_failure_reason": None}}
        _fail(h, "fss", "2026-12-04T10:37:00+09:00")
        assert h["fss"]["failing_since"] == "2026-12-04"

    def test_streak_older_than_field_is_unknown_not_estimated(self):
        # 필드 도입 전부터 실패 중(consecutive_failures=5) — 횟수로 날짜를 추정하지 않는다.
        h = {"nts": {"consecutive_failures": 5, "last_success_at": None,
                     "last_failure_at": "2026-12-03T02:03:00+09:00"}}
        _fail(h, "nts", "2026-12-03T10:37:00+09:00")
        assert h["nts"]["failing_since"] is None
        assert h["nts"]["consecutive_failures"] == 6
        _fail(h, "nts", "2026-12-04T10:37:00+09:00")  # 성공 전까지 계속 모름
        assert h["nts"]["failing_since"] is None


class TestNoticeDays:
    def test_failing_days(self):
        assert nm.failing_days("2026-12-02", date(2026, 12, 2)) == 1
        assert nm.failing_days("2026-12-02", date(2026, 12, 3)) == 2
        assert nm.failing_days(None, date(2026, 12, 3)) is None
        assert nm.failing_days("깨진값", date(2026, 12, 3)) is None

    def test_missing_field_shows_unknown_not_run_count(self):
        # 필드 도입 전 data.json meta(12-02 실제 모양): consecutive_failures만 있다.
        meta = {"sources_failed": [{"name": "fss", "used_fallback": True, "consecutive_failures": 3}]}
        assert nm.fallback_notice_lines(meta, today=date(2026, 12, 2)) == [
            f"{nm.SOURCE_LABELS['fss']} 수집 실패로 전일 데이터 사용 (연속 실패 — 시작일 기록 없음)"]

    def test_null_field_shows_unknown(self):
        meta = {"sources_failed": [{"name": "fss", "used_fallback": True, "consecutive_failures": 6,
                                    "failing_since": None}]}
        assert nm.fallback_notice_lines(meta, today=date(2026, 12, 3))[0].endswith("(연속 실패 — 시작일 기록 없음)")

    def test_unknown_suffix_still_dedupes_with_dated_suffix(self):
        a = "금융감독원 수집 실패로 전일 데이터 사용 (연속 실패 — 시작일 기록 없음)"
        b = "금융감독원 수집 실패로 전일 데이터 사용 (연속 2일째)"
        assert nm._ops_alert_key(a) == nm._ops_alert_key(b)


def test_reproduce_12_02_fss_case():
    """12-02 17:02 fss 실패(12-01 19:09 성공 뒤 첫 실패) → 12-03 02:03 성공.
    가정: 같은 날 06:37·10:37·14:37에도 실패했다면 예전 문구는 3일째, 새 문구는 1일째."""
    h = {"fss": {"consecutive_failures": 0, "last_success_at": "2026-12-01T19:09:48+09:00"}}
    n = _fail(h, "fss", "2026-12-02T17:02:15+09:00")
    meta = {"sources_failed": [{"name": "fss", "used_fallback": True, "consecutive_failures": n,
                                "failing_since": h["fss"]["failing_since"]}]}
    assert nm.fallback_notice_lines(meta, today=date(2026, 12, 2)) == [
        f"{nm.SOURCE_LABELS['fss']} 수집 실패로 전일 데이터 사용 (연속 1일째)"]

    h2 = {"fss": {"consecutive_failures": 0}}
    for t in ("06:37", "10:37", "14:37"):
        n = _fail(h2, "fss", f"2026-12-02T{t}:00+09:00")
    meta = {"sources_failed": [{"name": "fss", "used_fallback": True, "consecutive_failures": n,
                                "failing_since": h2["fss"]["failing_since"]}]}
    assert n == 3  # 예전 문구라면 "(연속 3일째)"
    assert nm.fallback_notice_lines(meta, today=date(2026, 12, 2))[0].endswith("(연속 1일째)")
    n = _fail(h2, "fss", "2026-12-03T02:03:00+09:00")
    meta["sources_failed"][0]["consecutive_failures"] = n
    assert n == 4  # 예전 문구라면 "(연속 4일째)"
    assert nm.fallback_notice_lines(meta, today=date(2026, 12, 3))[0].endswith("(연속 2일째)")
