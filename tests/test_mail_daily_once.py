# -*- coding: utf-8 -*-
"""신규 항목 메일 하루 한 통 (2026-12-03 사용자 지시).

- 08:00(KST) 전 실행·그날 이미 보낸 뒤의 실행은 보내지 않고 ops_state["mail_pending"]에 쌓는다.
- 보류 실행은 sent_log를 쓰지 않는다. 다음 실행에서 직전 data.json에 이미 있어 "신규"로
  다시 안 잡혀도, 보류분으로 남아 있어 다음 발송에 실린다.
- [점검] 운영 경고는 같은 경고를 하루 한 번만.
"""
import json
from datetime import datetime, timedelta

import pytest

from sources import notify_mail as nm


def _fixed_date(day):
    """`date.today()`만 `day`를 돌려주는 date 대용(나머지 동작은 date 그대로)."""
    from datetime import date

    class _Fixed(date):
        @classmethod
        def today(cls):
            return day
    return _Fixed


def _item(i, **kw):
    base = {"id": i, "category": "kifrs", "title": f"제목 {i}", "summary": ["요약"], "impact": "영향",
            "published_at": "2026-11-01", "source": {"type": "official"},
            "urls": {"official": f"https://o.example/{i}"}}
    base.update(kw)
    return base


class Harness:
    def __init__(self, monkeypatch, tmp_path):
        self.mp, self.tmp = monkeypatch, tmp_path
        self.calls = []
        monkeypatch.setattr(nm, "send_via_gmail", lambda *a, **k: self.calls.append(a))
        for k, v in {"GMAIL_USER": "u@gmail.com", "GMAIL_APP_PASSWORD": "pw", "MAIL_TO": "a@x.com,b@x.com",
                     "SENT_LOG_PATH": "sent_log.json", "OPS_STATE_PATH": "ops_state.json",
                     "SOURCE_HEALTH_PATH": "source_health.json", "CURRENT_DATA_JSON": "cur.json",
                     "PREV_DATA_JSON": "prev.json"}.items():
            monkeypatch.setenv(k, v if "@" in v or k == "GMAIL_APP_PASSWORD" else str(tmp_path / v))
        monkeypatch.delenv("MAIL_TO_ADMIN", raising=False)
        monkeypatch.delenv("FORCE_MAIL", raising=False)
        self.day = datetime(2026, 12, 3, tzinfo=nm._KST)
        self.items = []  # 직전 실행의 data.json(=다음 실행의 PREV)

    def run(self, hhmm, items, day_offset=0, failed=None):
        h, m = map(int, hhmm.split(":"))
        now = (self.day + timedelta(days=day_offset)).replace(hour=h, minute=m)
        self.mp.setattr(nm, "_now_kst", lambda: now)
        # 2026-12-09: sent_log·sent_keys 90일 정리(_sent_log.prune)는 date.today()를 읽는다. 이 하네스는 12월 초
        # 날짜를 고정해 재현하므로 그 "오늘"도 같은 날로 맞춘다 — 안 그러면 실제 날짜가 90일 넘게 지난 뒤
        # 고정 발송일이 정리돼 테스트가 깨진다(시계를 앞으로 돌려 확인: +85일부터 실패).
        self.mp.setattr(nm._sent_log, "date", _fixed_date(now.date()))
        # 언론 발행일 필터는 실제 오늘 날짜를 쓰므로, 이 테스트에선 공식 항목만 쓴다.
        meta = {"generated_at": now.isoformat(), "sources_failed": failed or []}
        (self.tmp / "prev.json").write_text(json.dumps({"items": self.items, "meta": {}}), encoding="utf-8")
        (self.tmp / "cur.json").write_text(json.dumps({"items": items, "meta": meta}), encoding="utf-8")
        self.items = items
        before = len(self.calls)
        nm._run()
        return self.calls[before:]

    def sent_log(self):
        p = self.tmp / "sent_log.json"
        return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}

    def state(self):
        return json.loads((self.tmp / "ops_state.json").read_text(encoding="utf-8"))


@pytest.fixture
def h(monkeypatch, tmp_path):
    return Harness(monkeypatch, tmp_path)


def _main_mails(calls):
    return [c for c in calls if not c[0].startswith(nm.OPS_SUBJECT_PREFIX)]


def test_before_8_holds_without_sent_log_then_morning_mail_includes_it(h):
    h.items = [_item("a")]
    assert h.run("06:37", [_item("a"), _item("b")]) == []
    assert "b" not in h.sent_log()  # 보류 실행은 sent_log를 쓰지 않는다
    assert set(h.state()["mail_pending"]) == {"b"}
    # 10:37: b는 이미 직전 data.json에 있어 prev 비교로는 신규가 아니다 — 보류분으로 나간다.
    mails = h.run("10:37", [_item("a"), _item("b"), _item("c")])
    assert len(mails) == 1
    subject, text = mails[0][0], mails[0][1]
    assert "신규 2건" in subject and "제목 b" in text and "제목 c" in text
    assert {"b", "c"} <= set(h.sent_log())
    st = h.state()
    assert st["last_mail_date"] == "2026-12-03" and st["mail_pending"] == {}


def test_second_run_same_day_holds_and_next_day_mails(h):
    h.items = [_item("a")]
    assert len(h.run("10:37", [_item("a"), _item("b")])) == 1
    assert h.run("14:37", [_item("a"), _item("b"), _item("c")]) == []
    assert "c" not in h.sent_log() and set(h.state()["mail_pending"]) == {"c"}
    mails = h.run("10:37", [_item("a"), _item("b"), _item("c")], day_offset=1)
    assert len(mails) == 1 and "제목 c" in mails[0][1] and "신규 1건" in mails[0][0]
    assert h.sent_log()["c"] == "2026-12-04"


def test_three_runs_a_day_at_most_one_mail(h):
    h.items = []
    sent = 0
    for t, ids in [("06:37", "ab"), ("10:37", "abc"), ("14:37", "abcd")]:
        sent += len(h.run(t, [_item(i) for i in ids]))
    assert sent == 1  # 10:37에 a,b,c 한 통, d는 다음날로
    assert set(h.state()["mail_pending"]) == {"d"}


def test_first_post_8_run_empty_uses_the_day(h):
    # 2027-01-02 규칙 변경: 신규 0건이어도 그날 기회는 쓴 것 — 오후 신규는 다음 날 나간다.
    h.items = [_item("a")]
    assert h.run("10:37", [_item("a")]) == []
    assert h.state()["mail_chance_date"] == "2026-12-03" and "last_mail_date" not in h.state()
    assert h.run("14:37", [_item("a"), _item("b")]) == []
    assert set(h.state()["mail_pending"]) == {"b"}
    mails = h.run("10:37", [_item("a"), _item("b")], day_offset=1)
    assert len(mails) == 1 and "제목 b" in mails[0][1] and mails[0][3] == ["a@x.com", "b@x.com"]


def test_bootstrap_uses_sent_log_date_when_last_mail_date_missing(h):
    (h.tmp / "sent_log.json").write_text(json.dumps({"z": "2026-12-03"}), encoding="utf-8")
    h.items = [_item("a")]
    assert h.run("14:37", [_item("a"), _item("b")]) == []
    assert set(h.state()["mail_pending"]) == {"b"}


def test_pending_item_gone_from_current_still_mailed_from_snapshot(h):
    h.items = [_item("z")]
    h.run("06:37", [_item("z"), _item("a")])
    mails = h.run("10:37", [_item("z")])  # a는 다음 실행 결과에서 빠짐(뉴스 결과 변동 등)
    assert len(mails) == 1 and "제목 a" in mails[0][1]


def test_carried_news_judged_by_detection_day(h):
    # 12-03 14:37(오늘 메일 보낸 뒤)에 잡힌 12-02자 기사 → 12-04 메일. 메일 날 기준이면 2일 전이라 빠지지만
    # 잡힌 날 기준 어제 기사라 실려야 한다. 12-01자 기사는 잡힌 날 기준으로도 오래돼 빠진다.
    news = lambda i, d: _item(i, source={"type": "news"}, published_at=d,
                              urls={"official": None, "news": f"https://n.example/{i}"})
    h.items = [_item("a")]
    assert len(h.run("10:37", [_item("a"), _item("b")])) == 1
    cur = [_item("a"), _item("b"), news("n1", "2026-12-02"), news("n0", "2026-12-01")]
    assert h.run("14:37", cur) == []
    mails = h.run("10:37", cur, day_offset=1)
    assert len(mails) == 1 and "제목 n1" in mails[0][1] and "제목 n0" not in mails[0][1]


def test_pending_older_than_keep_days_dropped(h):
    (h.tmp / "ops_state.json").write_text(json.dumps({"runs": [], "mail_pending": {
        "old": {"held_on": "2026-11-20", "item": _item("old")}}}), encoding="utf-8")
    h.items = [_item("a")]
    assert h.run("10:37", [_item("a")]) == []
    assert h.state()["mail_pending"] == {}


def test_send_failure_keeps_pending(h, monkeypatch):
    def boom(*a, **k):
        raise RuntimeError("smtp down")
    monkeypatch.setattr(nm, "send_via_gmail", boom)
    h.items = []
    h.run("10:37", [_item("a")])
    assert h.sent_log() == {} and set(h.state()["mail_pending"]) == {"a"}
    assert "last_mail_date" not in h.state() and "mail_chance_date" not in h.state()


def test_force_mail_ignored_on_scheduled_run(h, monkeypatch):
    # 2027-01-02: 강제 발송은 관리자 [확인용] 전용 — 예약 실행의 하루 한 번 규칙을 깨지 않는다.
    monkeypatch.setenv("FORCE_MAIL", "true")
    h.items = [_item("a")]
    assert h.run("06:00", [_item("a"), _item("b")]) == []


def test_mail_hold_reason_unit():
    kst = nm._KST
    assert nm.mail_hold_reason(datetime(2026, 12, 3, 7, 59, tzinfo=kst), {}, {}) is not None
    assert nm.mail_hold_reason(datetime(2026, 12, 3, 8, 0, tzinfo=kst), {}, {}) is None
    assert nm.mail_hold_reason(datetime(2026, 12, 3, 9, 0, tzinfo=kst), {"last_mail_date": "2026-12-03"}, {})
    assert nm.mail_hold_reason(datetime(2026, 12, 3, 9, 0, tzinfo=kst), {"last_mail_date": "2026-12-02"}, {}) is None
    # UTC로 들어와도 KST로 판정(23:30 UTC = 08:30 KST 다음날)
    utc = datetime(2026, 12, 2, 23, 30, tzinfo=nm.timezone.utc)
    assert nm.mail_hold_reason(utc, {"last_mail_date": "2026-12-02"}, {}) is None


# ── [점검] 운영 경고: 같은 경고는 하루 한 번 ────────────────────────────────
_FSS_FAIL = [{"name": "fss", "used_fallback": True, "consecutive_failures": 1}]


def _ops(calls):
    return [c for c in calls if c[0].startswith(nm.OPS_SUBJECT_PREFIX)]


def test_same_source_failure_alerted_once_per_day(h):
    h.items = [_item("a")]
    sent = []
    for n, t in enumerate(["06:37", "10:37", "14:37"], 1):
        fail = [dict(_FSS_FAIL[0], consecutive_failures=n)]
        sent += _ops(h.run(t, [_item("a")], failed=fail))
    assert len(sent) == 1


def test_new_failure_same_day_sends_again_and_next_day_again(h):
    h.items = [_item("a")]
    assert len(_ops(h.run("06:37", [_item("a")], failed=_FSS_FAIL))) == 1
    both = _FSS_FAIL + [{"name": "nts", "used_fallback": True, "consecutive_failures": 1}]
    second = _ops(h.run("10:37", [_item("a")], failed=both))
    assert len(second) == 1 and "수집 경고 2건" in second[0][0]
    assert len(_ops(h.run("06:37", [_item("a")], failed=_FSS_FAIL, day_offset=1))) == 1


def test_first_seen_not_touched_by_notify_mail():
    import inspect
    assert "_first_seen" not in inspect.getsource(nm).split('"""', 2)[2]
