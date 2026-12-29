# -*- coding: utf-8 -*-
"""정책브리핑 주소·id를 newsId로 고정 + 옛 id 잇기 + 한 통 안 공식 자료 중복 방지 (2026-12-29).

실측: newsId=156795569가 pageIndex·조회일이 달라 id 3개가 됐고 메일에 3번 실렸다.
메일은 보내지 않는다(send_via_gmail을 가짜로 바꾼다).
"""
import json
from datetime import date, datetime
from types import SimpleNamespace

import pytest

from sources import _source_health, main, notify_mail as nm, policy_briefing as pb
from sources._utils import make_id_exact

BASE = "https://www.korea.kr/briefing/pressReleaseView.do"
TITLE = "외국인 근로자 연말정산, 미리 알고 제대로 준비하세요!"
NEW_URL = f"{BASE}?newsId=156795569"
NEW_ID = make_id_exact(NEW_URL)


def old_url(news_id="156795569", page=6, end="2026-12-29"):
    start = f"{int(end[:4]) - 1}{end[4:]}"
    return (f"{BASE}?newsId={news_id}&pageIndex={page}&repCodeType=&repCode=&startDate={start}"
            f"&endDate={end}&srchWord=&period=")


def official(url, title=TITLE, published="2026-12-28", source="국세청", **kw):
    return {"id": make_id_exact(url), "category": "tax", "title": title, "summary": [], "impact": None,
            "published_at": published, "source": {"name": source, "type": "official"},
            "urls": {"news": None, "official": url}, **kw}


# ── 1. 주소·id ──────────────────────────────────────────────────────────────

def _fetch_ids(monkeypatch, hrefs):
    rows = "".join(
        f'<li><a href="{h}"><strong>{TITLE}</strong><span class="lead">본문</span></a>'
        f'<span class="source"><span>2026.12.28</span><span>국세청</span></span></li>'.replace("&", "&amp;")
        for h in hrefs)
    monkeypatch.setattr(pb._http, "get_govt", lambda *a, **kw: SimpleNamespace(text=f"<ul>{rows}</ul>"))
    return pb.fetch_page(1)


def test_page_index_only_difference_gives_same_id(monkeypatch):
    items = _fetch_ids(monkeypatch, [old_url(page=p).replace("https://www.korea.kr", "") for p in (2, 3, 6)])
    assert [it["id"] for it in items] == [NEW_ID] * 3
    assert {it["urls"]["official"] for it in items} == {NEW_URL}


def test_different_news_id_gives_different_id(monkeypatch):
    a, b = _fetch_ids(monkeypatch, [old_url("156795569"), old_url("156795570")])
    assert a["id"] != b["id"]


def test_url_without_news_id_is_kept_as_is(monkeypatch):
    url = f"{BASE}?pageIndex=3&startDate=2025-12-29"
    (it,) = _fetch_ids(monkeypatch, [url])
    assert it["urls"]["official"] == url and it["id"] == make_id_exact(url)
    assert pb.canonical_url(f"{BASE}?newsId=&pageIndex=3") == f"{BASE}?newsId=&pageIndex=3"


# ── 2. 옛 id 잇기 ───────────────────────────────────────────────────────────

def test_legacy_ids_reproduce_real_old_ids():
    """git 이력에 실제로 남은 옛 id(발송분)가 계산으로 다시 나온다."""
    real = {("156795569", "2026-12-28"): {"ca3aa8e47623fb41", "5dbc1372f08d68c8", "3baec89837a7cf21"},
            ("156794043", "2026-12-16"): {"09b8874426364773", "8e8df5f0a1e7f118", "39df5d54a2704b0c",
                                          "10d97adf4beb2846", "1160a889316a225e"},
            ("156794937", "2026-12-22"): {"abda4bf6f69f3d91", "975da35062a3db83", "f414764c17713327"},
            ("156790884", "2026-11-26"): {"6e4ddec7cb2016a8"}}
    for (news_id, published), ids in real.items():
        it = official(f"{BASE}?newsId={news_id}", published=published)
        assert ids <= pb.legacy_ids(it, date(2026, 12, 29))
    other = official(f"{BASE}?newsId=1", published="2026-12-28")
    assert not real[("156795569", "2026-12-28")] & pb.legacy_ids(other, date(2026, 12, 29))


def test_other_sources_are_untouched():
    moef = official("https://www.moef.go.kr/x.do?newsId=1&pageIndex=2")
    assert pb.relink_item(moef) is moef and pb.legacy_ids(moef, date(2026, 12, 29)) == set()


def test_first_seen_continues_from_earliest_old_id(tmp_path):
    path = tmp_path / "first_seen.json"
    path.write_text(json.dumps({"ca3aa8e47623fb41": {"first": "2026-12-28", "last": "2026-12-28"},
                                "3baec89837a7cf21": {"first": "2026-12-29", "last": "2026-12-29"}}))
    items = [official(NEW_URL)]
    main.stamp_first_seen(items, "2026-12-30", path=str(path))
    assert items[0]["first_seen_at"] == "2026-12-28"
    assert json.loads(path.read_text())[NEW_ID] == {"first": "2026-12-28", "last": "2026-12-30"}


def test_source_cache_fallback_uses_new_id(monkeypatch, tmp_path):
    monkeypatch.setattr(_source_health, "CACHE_PATH", str(tmp_path / "source_cache.json"))
    monkeypatch.setattr(_source_health, "HEALTH_PATH", str(tmp_path / "source_health.json"))
    _source_health.save_cache({"policy_briefing": [official(old_url())]})

    def fail():
        raise RuntimeError("차단")
    monkeypatch.setattr(main, "OFFICIAL_SOURCES", [("policy_briefing", fail)])
    monkeypatch.setattr(main, "NEWS_SOURCES", [])
    monkeypatch.setattr(main, "DISABLED_SOURCES", {})
    items, _, failed = main.collect_all()
    assert failed[0]["used_fallback"] and [it["id"] for it in items] == [NEW_ID]
    assert _source_health.load_cache()["policy_briefing"][0]["id"] == NEW_ID


class Mail:
    """notify_mail._run()을 12-30 10:37 KST로 돌린다. 발송은 가짜."""

    def __init__(self, mp, tmp):
        self.tmp, self.calls = tmp, []
        mp.setattr(nm, "send_via_gmail", lambda *a, **k: self.calls.append(a))
        mp.setattr(nm, "_now_kst", lambda: datetime(2026, 12, 30, 10, 37, tzinfo=nm._KST))
        mp.setattr(nm._sent_log, "prune", lambda sent, *a, **k: dict(sent))  # 실제 오늘 날짜와 무관하게
        mp.setenv("GMAIL_USER", "u@gmail.com")
        mp.setenv("GMAIL_APP_PASSWORD", "pw")
        mp.setenv("MAIL_TO", "a@x.com")
        mp.delenv("MAIL_TO_ADMIN", raising=False)
        mp.delenv("FORCE_MAIL", raising=False)
        bills = tmp / "bills_watch.yml"
        bills.write_text("bills: []\n")
        for k, v in {"SENT_LOG_PATH": "sent_log.json", "OPS_STATE_PATH": "ops_state.json",
                     "SOURCE_HEALTH_PATH": "health.json", "CURRENT_DATA_JSON": "cur.json",
                     "PREV_DATA_JSON": "prev.json", "BILLS_WATCH_PATH": "bills_watch.yml"}.items():
            mp.setenv(k, str(tmp / v))

    def run(self, prev, cur, sent=None, pending=None):
        def put(name, obj):
            (self.tmp / name).write_text(json.dumps(obj), encoding="utf-8")
        put("prev.json", {"items": prev, "meta": {}})
        put("cur.json", {"items": cur, "meta": {"generated_at": "2026-12-30T10:30:00+09:00"}})
        put("sent_log.json", sent or {})
        put("ops_state.json", {"mail_pending": pending or {}})
        nm._run()
        return [c for c in self.calls if not c[0].startswith(nm.OPS_SUBJECT_PREFIX)]

    def read(self, name):
        return json.loads((self.tmp / name).read_text(encoding="utf-8"))


@pytest.fixture
def mail(monkeypatch, tmp_path):
    return Mail(monkeypatch, tmp_path)


SENT = {"ca3aa8e47623fb41": "2026-12-28", "5dbc1372f08d68c8": "2026-12-29", "3baec89837a7cf21": "2026-12-29"}


def test_first_run_after_change_has_no_new(mail):
    assert mail.run([official(old_url())], [official(NEW_URL)], sent=SENT) == []
    assert mail.read("sent_log.json")[NEW_ID] == "2026-12-29"  # 옛 발송일 그대로 이어짐


def test_sent_item_missing_from_prev_is_not_resent(mail):
    """직전 data.json에 없어 sent_log(id만 있음)로만 알 수 있는 경우."""
    assert mail.run([], [official(NEW_URL)], sent=SENT) == []


def test_prev_only_item_is_not_new(mail):
    """메일엔 안 실렸지만(상한 등) 직전 data.json에 있던 자료 — 지금처럼 신규가 아니다."""
    assert mail.run([official(old_url())], [official(NEW_URL)]) == []


def test_pending_old_ids_collapse_to_one_and_are_sent_once(mail):
    a, b = official(old_url(page=3, end="2026-12-28")), official(old_url(page=6))
    pending = {b["id"]: {"held_on": "2026-12-29", "item": b}, a["id"]: {"held_on": "2026-12-28", "item": a}}
    calls = mail.run([b], [official(NEW_URL)], pending=pending)
    assert len(calls) == 1 and "신규 1건" in calls[0][0] and calls[0][1].count(TITLE) == 1
    assert NEW_ID in mail.read("sent_log.json") and mail.read("ops_state.json")["mail_pending"] == {}


def test_pending_already_sent_under_other_old_id_is_dropped(mail):
    b = official(old_url(page=3, end="2026-12-28"))
    assert mail.run([b], [official(NEW_URL)], sent={"ca3aa8e47623fb41": "2026-12-28"},
                    pending={b["id"]: {"held_on": "2026-12-28", "item": b}}) == []


def test_new_briefing_item_is_still_mailed(mail):
    new = official(f"{BASE}?newsId=156799999", title="법인세 신고 안내", published="2026-12-30")
    calls = mail.run([official(old_url())], [official(NEW_URL), new], sent=SENT)
    assert len(calls) == 1 and "신규 1건" in calls[0][0] and TITLE not in calls[0][1]


# ── 3. 한 통 안 같은 공식 자료 ──────────────────────────────────────────────

def _law(seq, published, source="재정경제부"):
    return official(f"https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq={seq}", title="소득세법 시행령",
                    published=published, source=source)


def test_same_title_different_date_both_sent(mail):
    calls = mail.run([], [_law(1, "2026-12-01"), _law(2, "2026-12-29")])
    assert "신규 2건" in calls[0][0] and calls[0][1].count("소득세법 시행령") == 2


def test_same_source_title_date_sent_once_and_both_recorded(mail):
    a, b = _law(1, "2026-12-29"), _law(2, "2026-12-29")
    calls = mail.run([], [a, b])
    assert "신규 1건" in calls[0][0] and calls[0][1].count("소득세법 시행령") == 1
    assert {a["id"], b["id"]} <= set(mail.read("sent_log.json"))


def test_different_source_or_missing_date_not_merged():
    items = [_law(1, "2026-12-29"), _law(2, "2026-12-29", source="행정안전부"), _law(3, None), _law(4, None)]
    assert nm.drop_same_official(items) == (items, [])


def test_duplicate_of_capped_item_is_not_recorded(mail, monkeypatch):
    monkeypatch.setattr(nm, "cap_mail_items", lambda o, n: (o[:1], n, len(o) - 1))
    a, b, c = _law(1, "2026-12-30"), _law(2, "2026-12-29"), _law(3, "2026-12-29")
    mail.run([], [a, b, c])
    assert set(mail.read("sent_log.json")) == {a["id"]}
