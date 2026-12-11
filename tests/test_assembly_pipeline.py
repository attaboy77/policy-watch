# -*- coding: utf-8 -*-
"""국회 관심 의안 2단계(2026-12-11): 수집 파이프라인 연결 — 카드·단계·닫기·접속 경로·목록 낡음 알림.

네트워크는 전부 모킹한다(실제 요청 없음)."""
import copy
import json
from datetime import date, datetime, timedelta, timezone

import pytest
import requests
import yaml

from sources import assembly as asm
from sources import notify_mail as nm
from sources._source_health import PartialFetch

FAKE_KEY = "TESTKEY-should-never-appear"
KST = timezone(timedelta(hours=9))
NOW = datetime(2026, 12, 11, 15, 0, tzinfo=KST)

BASE_ROW = {
    "BILL_NM": "법인세법 일부개정법률안(대안)", "PPSR_NM": "재정경제기획위원장",
    "PPSL_DT": "2026-12-01", "JRCMIT_NM": "재정경제기획위원회", "JRCMIT_PROC_DT": "2026-11-30",
    "JRCMIT_PROC_RSLT": "대안가결", "LAW_PROC_DT": None, "LAW_PROC_RSLT": None,
    "RGS_RSLN_DT": "2026-12-02", "RGS_CONF_RSLT": "원안가결", "GVRN_TRSF_DT": None,
    "PROM_LAW_NM": None, "PROM_DT": None, "PROM_NO": None, "LINK_URL": "https://likms.example/b",
}
PROGRESS_ROW = {**BASE_ROW, "BILL_NM": "자본시장과 금융투자업에 관한 법률 일부개정법률안",
                "PPSR_NM": "박상혁의원 등 19인", "PPSL_DT": "2026-03-30", "JRCMIT_PROC_DT": None,
                "JRCMIT_PROC_RSLT": None, "RGS_RSLN_DT": None, "RGS_CONF_RSLT": None}
PROMULGATED_ROW = {**BASE_ROW, "GVRN_TRSF_DT": "2026-12-12", "PROM_LAW_NM": "법인세법",
                   "PROM_DT": "2026-12-23", "PROM_NO": "21999"}


class _Resp:
    def __init__(self, payload):
        self._payload = payload

    def json(self):
        if isinstance(self._payload, Exception):
            raise self._payload
        return self._payload


def _allbill(row):
    return {"ALLBILL": [{"head": [{"list_total_count": 1}]}, {"row": [row]}]}


def _no_network(*a, **kw):
    raise AssertionError("실제 네트워크 요청 금지")


@pytest.fixture(autouse=True)
def _isolate(monkeypatch):
    monkeypatch.setattr(asm, "_last_request_at", None)
    monkeypatch.setattr(asm.time, "sleep", lambda s: None)
    monkeypatch.setattr(asm._http, "get", _no_network)
    monkeypatch.setattr(asm._http, "get_govt", _no_network)
    monkeypatch.delenv("PROXY_BASE", raising=False)
    monkeypatch.setenv(asm.KEY_ENV, FAKE_KEY)
    asm.reset_route()


WATCH_TEXT = '''# 머리 주석 — 지켜져야 한다
bills:
  # ── 묶음 주석 ──
  - bill_no: "2217852"
    bill_name: 자본시장과 금융투자업에 관한 법률 일부개정법률안
    proposer: 박상혁의원 등 19인
    category: esg
    why: 원안

  # ── 세법 ──
  - bill_no: "2223415"
    bill_name: 법인세법 일부개정법률안(대안)
    category: tax
    why: 공포 확인
# 꼬리 주석
'''


@pytest.fixture
def watch(tmp_path):
    p = tmp_path / "bills_watch.yml"
    p.write_text(WATCH_TEXT, encoding="utf-8")
    return str(p)


@pytest.fixture
def data_json(tmp_path):
    p = tmp_path / "data.json"
    p.write_text(json.dumps({"items": [
        {"law_meta": {"law_name": "법인세법", "promulgation_date": "2026-12-23"}}]}, ensure_ascii=False),
        encoding="utf-8")
    return str(p)


def _serve(monkeypatch, rows: dict, *, route="direct", seen=None):
    """bill_no → row(또는 예외). route 쪽 함수만 응답하고 다른 쪽은 네트워크 금지 그대로."""
    def fake(url, *, params=None, **kw):
        if seen is not None:
            seen.append((route, dict(params or {})))
        r = rows[params["BILL_NO"]]
        if isinstance(r, Exception):
            raise r
        return _Resp(_allbill({**r, "BILL_NO": params["BILL_NO"]}))
    monkeypatch.setattr(asm._http, "get" if route == "direct" else "get_govt", fake)


# ── 카드 id·단계 ───────────────────────────────────────────────────────

def _card(row, watch=None, **kw):
    w = watch or {"bill_no": "2223415", "category": "tax"}
    return asm.build_card(w, asm.parse_row({**row, "BILL_NO": w["bill_no"]}), {}, now=NOW, **kw)


def test_card_id_is_bill_no_plus_milestone():
    assert _card(PROGRESS_ROW)["id"] == "bill-2223415-progress"
    assert _card(BASE_ROW)["id"] == "bill-2223415-plenary"
    assert _card(PROMULGATED_ROW)["id"] == "bill-2223415-promulgated"


def test_quiet_stages_keep_the_same_id():
    """소관위 → 법사위는 progress, 본회의 → 정부이송은 plenary — id 그대로, 제목만 바뀐다."""
    committee = _card({**PROGRESS_ROW, "JRCMIT_PROC_DT": "2026-11-30", "JRCMIT_PROC_RSLT": "대안가결"})
    judiciary = _card({**PROGRESS_ROW, "JRCMIT_PROC_DT": "2026-11-30", "LAW_PROC_DT": "2026-12-01",
                       "LAW_PROC_RSLT": "수정가결"})
    assert committee["id"] == judiciary["id"] == "bill-2223415-progress"
    assert committee["title"] != judiciary["title"]
    plenary = _card(BASE_ROW)
    transferred = _card({**BASE_ROW, "GVRN_TRSF_DT": "2026-12-12"})
    assert plenary["id"] == transferred["id"]
    assert "정부이송" in transferred["title"] and "정부이송" not in plenary["title"]


def test_card_shape():
    c = _card(BASE_ROW)
    assert c["doc_type"] == "의안" and c["category"] == "tax" and c["layer"] == "L1"
    assert c["law_meta"] is None  # 현행 기준 탭(세법 법령 목록)에 안 들어가게
    assert c["source"] == {"name": "국회 의안정보시스템", "domain": "likms.assembly.go.kr",
                           "tier": 1, "type": "official"}
    assert c["published_at"] == "2026-12-02" and c["urls"]["official"] == "https://likms.example/b"
    assert c["bill"] == {"bill_no": "2223415", "milestone": "plenary", "stage": "본회의 의결(원안가결)",
                         "last_change": "2026-12-02", "closed": False, "mail": True}
    assert c["summary"][0].startswith("진행: 제안 2026-12-01")
    assert _card(PROGRESS_ROW)["bill"]["mail"] is False


def test_category_comes_from_watchlist():
    c = _card(PROGRESS_ROW, watch={"bill_no": "2217852", "category": "esg"})
    assert c["category"] == "esg"


def test_alternative_of_is_shown_not_inferred():
    w = {"bill_no": "2229999", "category": "esg", "alternative_of": ["2217852", "2218192"]}
    assert any("2217852·2218192" in s for s in _card(BASE_ROW, watch=w)["summary"])
    assert not any("원안(사람이 연결)" in s for s in _card(BASE_ROW)["summary"])


def test_promulgated_card_says_handed_to_moleg(data_json):
    rec = asm.parse_row(PROMULGATED_ROW)
    c = asm.build_card({"bill_no": "2223415", "category": "tax"}, rec, asm.law_api_index(data_json), now=NOW)
    assert "법제처로 넘어감" in c["summary"][1] and "겹침" in c["summary"][1]
    assert c["title"].endswith("공포(법률 제21999호)")


# ── 접속 경로: 직접 먼저, 실패하면 프록시 ─────────────────────────────

def test_direct_first_no_proxy_when_direct_works(monkeypatch, capsys):
    monkeypatch.setenv("PROXY_BASE", "https://proxy.example")
    seen = []
    _serve(monkeypatch, {"1": BASE_ROW, "2": BASE_ROW}, seen=seen)
    assert asm.fetch_bill("1", FAKE_KEY)["ok"] and asm.fetch_bill("2", FAKE_KEY)["ok"]
    assert [r for r, _ in seen] == ["direct", "direct"]
    assert asm.route_summary() == "직접 접속 2건"


def test_falls_back_to_proxy_and_stays_there(monkeypatch, capsys):
    monkeypatch.setenv("PROXY_BASE", "https://proxy.example")
    direct_calls = []

    def direct_fails(url, *, params=None, **kw):
        direct_calls.append(1)
        raise requests.ConnectTimeout(f"timeout {url}?KEY={params['KEY']}")
    monkeypatch.setattr(asm._http, "get", direct_fails)
    seen = []
    _serve(monkeypatch, {"1": BASE_ROW, "2": BASE_ROW}, route="proxy", seen=seen)
    assert asm.fetch_bill("1", FAKE_KEY)["ok"] and asm.fetch_bill("2", FAKE_KEY)["ok"]
    assert len(direct_calls) == 1 and len(seen) == 2  # 두 번째부터는 직접 접속을 다시 시도하지 않는다
    assert asm.route_summary() == "프록시 경유 2건(직접 접속 실패: ConnectTimeout)"
    out = capsys.readouterr().out
    assert "프록시 경유로 전환" in out and FAKE_KEY not in out


def test_non_json_direct_response_counts_as_failure(monkeypatch):
    monkeypatch.setenv("PROXY_BASE", "https://proxy.example")
    monkeypatch.setattr(asm._http, "get", lambda url, **kw: _Resp(ValueError("html 차단 페이지")))
    _serve(monkeypatch, {"1": BASE_ROW}, route="proxy")
    assert asm.fetch_bill("1", FAKE_KEY)["ok"]
    assert asm.route_summary().startswith("프록시 경유 1건(직접 접속 실패: ValueError)")


def test_no_proxy_configured_reports_direct_error(monkeypatch):
    def direct_fails(url, *, params=None, **kw):
        raise requests.ConnectionError(f"x {params['KEY']}")
    monkeypatch.setattr(asm._http, "get", direct_fails)
    r = asm.fetch_bill("1", FAKE_KEY)
    assert r["error"] == "ConnectionError" and FAKE_KEY not in json.dumps(r)


# ── fetch() ────────────────────────────────────────────────────────────

def test_fetch_builds_cards(monkeypatch, watch, data_json, capsys):
    _serve(monkeypatch, {"2217852": PROGRESS_ROW, "2223415": BASE_ROW})
    items = asm.fetch(watch_path=watch, data_path=data_json, now=NOW)
    assert [it["id"] for it in items] == ["bill-2217852-progress", "bill-2223415-plenary"]
    assert [it["category"] for it in items] == ["esg", "tax"]
    out = capsys.readouterr().out
    assert "접속 경로: 직접 접속 2건" in out and FAKE_KEY not in out


def test_fetch_without_key_raises_when_bills_are_open(monkeypatch, watch, data_json):
    monkeypatch.delenv(asm.KEY_ENV)
    with pytest.raises(asm.AssemblyKeyMissing):
        asm.fetch(watch_path=watch, data_path=data_json, now=NOW)


def test_fetch_partial_failure(monkeypatch, watch, data_json):
    _serve(monkeypatch, {"2217852": requests.ConnectionError("x"), "2223415": BASE_ROW})
    with pytest.raises(PartialFetch) as ei:
        asm.fetch(watch_path=watch, data_path=data_json, now=NOW)
    pf = ei.value
    assert [it["id"] for it in pf.items] == ["bill-2223415-plenary"]
    assert set(pf.failed) == {"bills"} and "2217852 ConnectionError" in pf.failed["bills"]
    assert pf.part_of({"bill": {"bill_no": "2217852"}}) == "bills"
    assert pf.part_of({"bill": {"bill_no": "2223415"}}) is None


def test_fetch_all_failed_raises(monkeypatch, watch, data_json):
    _serve(monkeypatch, {"2217852": requests.ConnectionError("x"), "2223415": requests.ConnectionError("x")})
    with pytest.raises(RuntimeError, match="전부 조회 실패"):
        asm.fetch(watch_path=watch, data_path=data_json, now=NOW)


def test_promulgation_closes_bill_and_stops_querying(monkeypatch, watch, data_json):
    _serve(monkeypatch, {"2217852": PROGRESS_ROW, "2223415": PROMULGATED_ROW})
    first = asm.fetch(watch_path=watch, data_path=data_json, now=NOW)
    assert "bill-2223415-promulgated" in [it["id"] for it in first]

    text = open(watch, encoding="utf-8").read()
    assert text.startswith("# 머리 주석 — 지켜져야 한다") and "# 꼬리 주석" in text and "# ── 세법 ──" in text
    entry = {b["bill_no"]: b for b in asm.load_watchlist(watch)}["2223415"]
    assert entry["status"] == "closed" and entry["closed_on"] == "2026-12-11"
    assert entry["record"]["promulgation_date"] == "2026-12-23" and entry["record"]["promulgation_no"] == "21999"
    assert entry["why"] == "공포 확인"  # 기존 필드 그대로

    # 다음 실행: 닫힌 의안은 조회하지 않고(요청하면 _serve의 KeyError), 같은 id의 카드를 record로 만든다.
    asm.reset_route()
    seen = []
    _serve(monkeypatch, {"2217852": PROGRESS_ROW}, seen=seen)
    second = asm.fetch(watch_path=watch, data_path=data_json, now=NOW)
    assert [p["BILL_NO"] for _, p in seen] == ["2217852"]
    closed = [it for it in second if it["bill"]["closed"]]
    assert [it["id"] for it in closed] == ["bill-2223415-promulgated"]
    assert closed[0]["title"] == [it for it in first if it["id"] == "bill-2223415-promulgated"][0]["title"]
    assert asm.close_in_watchlist(watch, "2223415", {}, "2026-12-12") is False  # 두 번 닫지 않는다


def test_all_closed_or_empty_needs_no_key_and_no_request(monkeypatch, tmp_path, data_json):
    monkeypatch.delenv(asm.KEY_ENV)
    p = tmp_path / "w.yml"
    p.write_text("bills: []\n", encoding="utf-8")
    assert asm.fetch(watch_path=str(p), data_path=data_json, now=NOW) == []
    p.write_text('bills:\n  - bill_no: "1"\n    category: esg\n    status: closed\n', encoding="utf-8")
    assert asm.fetch(watch_path=str(p), data_path=data_json, now=NOW) == []  # 사람이 닫은 건 카드 없음


def test_close_handles_last_entry_without_trailing_newline(tmp_path):
    p = tmp_path / "w.yml"
    p.write_text('bills:\n  - bill_no: "9"\n    category: tax', encoding="utf-8")
    assert asm.close_in_watchlist(str(p), "9", {"promulgation_date": "2026-12-23"}, "2026-12-24")
    b = yaml.safe_load(p.read_text(encoding="utf-8"))["bills"][0]
    assert b["category"] == "tax" and b["status"] == "closed" and b["record"]["promulgation_date"] == "2026-12-23"


def test_closed_bills_are_skipped_in_lookup(monkeypatch, tmp_path, data_json):
    """닫힌 의안(공포로 자동 닫힘·사람이 닫음)은 조회하지 않는다. 공포로 닫힌 것은 기록으로 카드를
    계속 만들고, 사람이 닫은 것(기록 없음)은 카드도 없다. 열린 의안만 조회한다."""
    rec = asm.parse_row({**PROMULGATED_ROW, "BILL_NO": "2223415"})
    p = tmp_path / "w.yml"
    p.write_text(
        "bills:\n"
        '  - bill_no: "2217852"\n    category: esg\n    why: 원안\n    status: closed\n'
        '  - bill_no: "2223415"\n    category: tax\n    why: 대안\n    status: closed\n'
        f'    closed_on: "2026-12-24"\n    record: {json.dumps(rec, ensure_ascii=False)}\n'
        '  - bill_no: "2223411"\n    category: tax\n    why: 대안\n',
        encoding="utf-8")
    seen = []
    _serve(monkeypatch, {"2223411": BASE_ROW}, seen=seen)   # 다른 번호를 조회하면 KeyError
    items = asm.fetch(watch_path=str(p), data_path=data_json, now=NOW)
    assert [q["BILL_NO"] for _, q in seen] == ["2223411"]
    assert sorted(it["id"] for it in items) == ["bill-2223411-plenary", "bill-2223415-promulgated"]
    closed = next(it for it in items if it["id"] == "bill-2223415-promulgated")
    assert closed["bill"]["closed"] is True and "법제처로 넘어감" in closed["summary"][1]


# ── 목록 낡음 [점검] 한 줄 ─────────────────────────────────────────────

TODAY = date(2026, 12, 11)


def _status_card(no, last):
    return {"bill": {"bill_no": no, "last_change": last}}


def test_status_empty_list_is_distinguished_from_all_promulgated():
    empty = asm.watch_status_lines([], [], TODAY)
    assert empty == ["국회 관심 의안 목록을 갱신할 때입니다 (추적 중 0건 — bills_watch.yml에 등록된 의안이 없음)"]
    closed = [{"bill_no": "1", "status": "closed", "record": {"promulgation_date": "2026-12-23"}},
              {"bill_no": "2", "status": "closed", "record": {"promulgation_date": "2026-12-30"}},
              {"bill_no": "3", "status": "closed"}]
    line = asm.watch_status_lines(closed, [], TODAY)[0]
    assert line == ("국회 관심 의안 목록을 갱신할 때입니다 (추적 중 0건 — 등록 3건 모두 닫힘: 공포 2건, "
                    "사람이 닫음 1건, 마지막 공포 2026-12-30)")


def test_status_stale_after_90_days():
    watch = [{"bill_no": "1"}, {"bill_no": "2"}, {"bill_no": "3", "status": "closed"}]
    cards = [_status_card("1", "2026-09-01"), _status_card("2", "2026-09-11"), _status_card("3", "2026-12-01")]
    # 마지막 변화 09-11 → 12-11은 91일: 알림. 닫힌 의안(12-01)은 보지 않는다.
    assert asm.watch_status_lines(watch, cards, TODAY) == [
        "국회 관심 의안 목록을 갱신할 때입니다 (추적 중 2건, 마지막 단계 변화 2026-09-11)"]
    assert asm.watch_status_lines(watch, cards, date(2026, 12, 10)) == []  # 90일째는 아직


def test_status_without_cards_does_not_guess():
    assert asm.watch_status_lines([{"bill_no": "1"}], [], TODAY) == []


def test_status_recent_change_no_alert():
    """열린 의안 중 하나라도 최근(90일 안)에 움직였으면 알리지 않는다. 닫힌 의안이 섞여 있어도 같다."""
    watch = [{"bill_no": "1"}, {"bill_no": "2"},
             {"bill_no": "3", "status": "closed", "record": {"promulgation_date": "2026-12-23"}}]
    cards = [_status_card("1", "2026-03-30"), _status_card("2", "2026-12-02")]
    assert asm.watch_status_lines(watch, cards, TODAY) == []


# ── notify_mail ────────────────────────────────────────────────────────

def test_mail_drops_progress_cards_only():
    items = [{"id": "a", "bill": {"mail": False}}, {"id": "b", "bill": {"mail": True}}, {"id": "c"}]
    kept, n = nm.exclude_bill_progress(items)
    assert [it["id"] for it in kept] == ["b", "c"] and n == 1


def test_watch_alert_once_per_state(tmp_path):
    p = tmp_path / "w.yml"
    p.write_text("bills: []\n", encoding="utf-8")
    ops = {}
    lines = nm.bills_watch_alert_lines([], ops, TODAY, watch_path=str(p))
    assert len(lines) == 1
    nm.mark_bills_watch_alert_sent(["다른 경고"] + lines, ops)
    assert ops["bills_watch_alert_for"] == lines[0]
    assert nm.bills_watch_alert_lines([], ops, TODAY + timedelta(days=1), watch_path=str(p)) == []
    # 같은 날 반복은 기존 ops_alert_sent 키로도 걸린다(문구 그대로가 키).
    assert nm._ops_alert_key(lines[0]) == lines[0]
    # 목록을 채우면 기록이 지워지고, 다시 비면 또 알린다.
    p.write_text('bills:\n  - bill_no: "1"\n    category: esg\n', encoding="utf-8")
    assert nm.bills_watch_alert_lines([], ops, TODAY, watch_path=str(p)) == []
    assert "bills_watch_alert_for" not in ops
    p.write_text("bills: []\n", encoding="utf-8")
    assert nm.bills_watch_alert_lines([], ops, TODAY, watch_path=str(p)) == lines


def test_watch_alert_unreadable_file(tmp_path):
    assert "읽지 못했습니다" in nm.bills_watch_alert_lines([], {}, TODAY, watch_path=str(tmp_path / "x.yml"))[0]


def test_sent_log_key_is_bill_no_plus_stage():
    """같은 의안의 같은 단계는 한 번만: 발송 이력에 있는 id는 다시 신규가 아니다."""
    plenary = _card(BASE_ROW)
    assert nm.find_new_items([], [plenary], sent_ids={"bill-2223415-plenary"}) == []
    promulgated = _card(PROMULGATED_ROW)
    assert [it["id"] for it in nm.find_new_items([plenary], [promulgated],
                                                  sent_ids={"bill-2223415-plenary"})] == ["bill-2223415-promulgated"]


# ── main.build_data_json: 기존 항목 처리 결과는 그대로 ───────────────────

def test_bill_cards_do_not_change_existing_items(monkeypatch):
    from sources import _excluded_log, google_news, main
    cache = json.load(open("data/source_cache.json", encoding="utf-8"))
    raw = [it for name, its in cache.items() if name != "assembly" for it in its]
    monkeypatch.setattr(google_news, "resolve_finalized_urls", lambda finalized, prior=None: [])
    _excluded_log.clear()
    before = main.build_data_json(copy.deepcopy(raw), {})
    ex_before = list(_excluded_log.excluded())
    # 관련 보도로 흡수될 만한 제목을 일부러 쓴다(ESG 공시 의무화 법안 기사가 캐시에 있다).
    bills = [_card(PROGRESS_ROW, watch={"bill_no": "2220426", "category": "esg"}),
             _card(BASE_ROW), _card(PROMULGATED_ROW, watch={"bill_no": "2223411", "category": "tax"})]
    _excluded_log.clear()
    after = main.build_data_json(copy.deepcopy(raw) + copy.deepcopy(bills), {})
    ex_after = list(_excluded_log.excluded())

    def strip(items):
        return [{k: v for k, v in it.items() if k != "collected_at"} for it in items]
    non_bill = [it for it in after["items"] if "bill" not in it]
    assert strip(non_bill) == strip(before["items"])
    assert [(e["title"], e["reason"]) for e in ex_after] == [(e["title"], e["reason"]) for e in ex_before]
    got = [it for it in after["items"] if "bill" in it]
    assert [it["id"] for it in got] == [b["id"] for b in bills]
    assert all(it["doc_type"] == "의안" and it["stage"] == "참고" and it["related_news"] == [] for it in got)
    assert after["schedules"] == before["schedules"]
    assert after["current_standards"] == before["current_standards"]


def test_bill_cards_pass_schema():
    from sources import _utils
    from sources._schema import _ITEM_SCHEMA
    from jsonschema import Draft202012Validator
    out = _utils.finalize_item(_card(BASE_ROW))
    out["bill"] = _card(BASE_ROW)["bill"]
    out["first_seen_at"] = None
    assert list(Draft202012Validator(_ITEM_SCHEMA).iter_errors(out)) == []
