# -*- coding: utf-8 -*-
"""sources/assembly.py 단위 테스트 (네트워크 모킹, 실제 요청 없음)."""
import json

import pytest
import requests
import yaml

from sources import assembly as asm

FAKE_KEY = "TESTKEY-should-never-appear"


class _FakeResp:
    def __init__(self, payload):
        self._payload = payload

    def json(self):
        return self._payload


def _allbill(row: dict) -> dict:
    return {"ALLBILL": [{"head": [{"list_total_count": 1},
                                  {"RESULT": {"CODE": "INFO-000", "MESSAGE": "정상 처리되었습니다."}}]},
                        {"row": [row]}]}


ROW_PASSED = {
    "BILL_NO": "2223415", "BILL_NM": "법인세법 일부개정법률안(대안)", "PPSR_NM": "재정경제기획위원장",
    "PPSL_DT": "2026-12-01", "JRCMIT_NM": "재정경제기획위원회", "JRCMIT_PROC_DT": "2026-11-30",
    "JRCMIT_PROC_RSLT": "대안가결", "LAW_PROC_DT": None, "LAW_PROC_RSLT": None,
    "RGS_RSLN_DT": "2026-12-02", "RGS_CONF_RSLT": "원안가결", "GVRN_TRSF_DT": None,
    "PROM_LAW_NM": None, "PROM_DT": None, "PROM_NO": None, "RGS_CONF_NM": " ", "LINK_URL": "https://x",
}


@pytest.fixture(autouse=True)
def _no_wait(monkeypatch):
    monkeypatch.setattr(asm, "_last_request_at", None)
    monkeypatch.setattr(asm.time, "sleep", lambda s: None)
    monkeypatch.delenv("PROXY_BASE", raising=False)
    asm.reset_route()


def _no_network(*a, **kw):
    raise AssertionError("실제 네트워크 요청 금지")


@pytest.fixture(autouse=True)
def _block_network(monkeypatch):
    """직접 접속(_http.get)·프록시(_http.get_govt) 둘 다 막아 둔다 — 테스트가 필요한 쪽만 덮어쓴다."""
    monkeypatch.setattr(asm._http, "get", _no_network)
    monkeypatch.setattr(asm._http, "get_govt", _no_network)


def _set_direct(monkeypatch, fn):
    monkeypatch.setattr(asm._http, "get", fn)


@pytest.fixture
def calls(monkeypatch):
    seen = []

    def fake_get(url, *, params=None, **kw):
        seen.append(dict(params or {}))
        return _FakeResp(_allbill({**ROW_PASSED, "BILL_NO": params["BILL_NO"]}))
    _set_direct(monkeypatch, fake_get)
    return seen


@pytest.fixture
def watch(tmp_path):
    p = tmp_path / "w.yml"
    p.write_text(yaml.safe_dump({"bills": [{"bill_no": "2223415", "category": "tax"},
                                           {"bill_no": 2223411, "category": "tax"}]}, allow_unicode=True),
                 encoding="utf-8")
    return str(p)


@pytest.fixture
def data_json(tmp_path):
    p = tmp_path / "data.json"
    p.write_text(json.dumps({"items": [
        {"law_meta": {"law_name": "법인세법", "promulgation_date": "2025-12-23"}},
        {"law_meta": None},
    ]}, ensure_ascii=False), encoding="utf-8")
    return str(p)


# ── 키 처리 ────────────────────────────────────────────────────────────

def test_skips_without_key(monkeypatch, calls, watch, capsys):
    monkeypatch.delenv(asm.KEY_ENV, raising=False)
    out = asm.run(watch_path=watch)
    assert out["mode"] == "skipped" and out["results"] == []
    assert calls == []
    assert "건너뜀" in capsys.readouterr().out


def test_sample_mode_sends_no_key(monkeypatch, calls, watch, data_json):
    monkeypatch.delenv(asm.KEY_ENV, raising=False)
    out = asm.run(allow_sample=True, watch_path=watch, data_path=data_json)
    assert len(out["results"]) == 2
    assert all("KEY" not in c for c in calls)


def test_key_is_sent_but_never_printed(monkeypatch, calls, watch, data_json, capsys):
    monkeypatch.setenv(asm.KEY_ENV, FAKE_KEY)
    out = asm.run(watch_path=watch, data_path=data_json)
    assert all(c["KEY"] == FAKE_KEY for c in calls)
    assert [c["BILL_NO"] for c in calls] == ["2223415", "2223411"]  # 숫자로 적어도 문자열로
    md = asm.render_markdown(out)
    printed = capsys.readouterr().out
    assert FAKE_KEY not in printed and FAKE_KEY not in md


def test_http_error_message_does_not_leak_key(monkeypatch, capsys):
    def boom(url, *, params=None, **kw):
        resp = requests.Response()
        resp.status_code = 500
        raise requests.HTTPError(f"500 Server Error for url: {url}?KEY={params['KEY']}", response=resp)
    _set_direct(monkeypatch, boom)
    r = asm.fetch_bill("2223415", FAKE_KEY)
    assert r == {"ok": False, "record": None, "total": None, "error": "HTTP 500"}
    assert FAKE_KEY not in capsys.readouterr().out


def test_connection_error_reports_type_only(monkeypatch):
    def boom(url, *, params=None, **kw):
        raise requests.ConnectionError(f"failed {url}?KEY={params['KEY']}")
    _set_direct(monkeypatch, boom)
    assert asm.fetch_bill("1", FAKE_KEY)["error"] == "ConnectionError"


# ── 응답 해석 ──────────────────────────────────────────────────────────

def test_api_error_body(monkeypatch):
    _set_direct(monkeypatch, lambda url, **kw: _FakeResp(
        {"RESULT": {"CODE": "ERROR-290", "MESSAGE": "인증키가 유효하지 않습니다."}}))
    r = asm.fetch_bill("2223415", FAKE_KEY)
    assert not r["ok"] and r["error"].startswith("ERROR-290")


def test_row_for_other_bill_is_not_used(monkeypatch):
    _set_direct(monkeypatch, lambda url, **kw: _FakeResp(_allbill(ROW_PASSED)))
    r = asm.fetch_bill("9999999", None)
    assert not r["ok"] and r["error"] == "해당 의안번호 행 없음"


def test_blank_values_stay_blank():
    rec = asm.parse_row({"BILL_NM": "x", "RGS_CONF_NM": " ", "PROM_DT": "", "PROM_NO": None})
    assert rec["promulgation_date"] is None and rec["promulgation_no"] is None
    assert "RGS_CONF_NM" not in rec and set(rec) == set(asm.FIELDS.values())


@pytest.mark.parametrize("rec,stage", [
    ({"promulgation_date": "2026-12-20", "plenary_date": "2026-12-02"}, "공포"),
    ({"gov_transfer_date": "2026-12-10", "plenary_date": "2026-12-02"}, "정부이송"),
    ({"plenary_date": "2026-12-02", "plenary_result": "원안가결"}, "본회의 의결(원안가결)"),
    ({"judiciary_proc_date": "2026-12-08", "judiciary_proc_result": None}, "법사위 처리(결과 빈값)"),
    ({"committee_proc_date": "2026-11-30", "committee_proc_result": "대안가결"}, "소관위 처리(대안가결)"),
    ({"proposed_at": "2026-03-30"}, "소관위 단계(처리일 없음)"),
    ({}, "알 수 없음"),
])
def test_current_stage(rec, stage):
    assert asm.current_stage(rec) == stage


# ── law_api 대조 ───────────────────────────────────────────────────────

def test_law_api_overlap(data_json):
    idx = asm.law_api_index(data_json)
    assert idx == {"법인세법": ["2025-12-23"]}
    base = {"bill_name": "법인세법 일부개정법률안(대안)"}
    assert asm.law_api_overlap(base, idx) == "공포 전. law_api는 법인세법 이전 판만 보유(공포일 2025-12-23)"
    same = {**base, "promulgated_law_name": "법인세법", "promulgation_date": "2025-12-23"}
    assert asm.law_api_overlap(same, idx).startswith("겹침")
    newer = {**base, "promulgated_law_name": "법인세법", "promulgation_date": "2026-12-23"}
    assert "공포분 없음" in asm.law_api_overlap(newer, idx)
    other = {"bill_name": "자본시장과 금융투자업에 관한 법률 일부개정법률안"}
    assert asm.law_api_overlap(other, idx) == "law_api 항목 없음(자본시장과 금융투자업에 관한 법률)"


def test_law_api_index_missing_file(tmp_path):
    assert asm.law_api_index(str(tmp_path / "none.json")) == {}


# ── 간격 ───────────────────────────────────────────────────────────────

def test_throttle_waits_at_least_min_interval(monkeypatch):
    waits = []
    t = iter([100.0, 100.5, 100.5, 103.0, 103.0])
    monkeypatch.setattr(asm.time, "monotonic", lambda: next(t))
    monkeypatch.setattr(asm.time, "sleep", waits.append)
    asm._throttle()           # 첫 요청: 기다리지 않음
    asm._throttle()           # 0.5초 뒤: 1.5초 더 기다림
    asm._throttle()           # 2.5초 뒤: 기다리지 않음
    assert waits == [pytest.approx(1.5)]


# ── 실제 관심 의안 파일 ────────────────────────────────────────────────

def test_real_watchlist_file_format():
    """실제 data/bills_watch.yml은 형식·필수 항목만 본다(2026-12-11) — 의안번호·상태는 업무에 따라
    바뀐다(대안 추가, 공포로 닫힘). 개별 번호에 묶으면 정상 업무 사건에 테스트가 깨진다."""
    import yaml
    with open(asm.WATCH_PATH, encoding="utf-8") as f:
        raw = yaml.safe_load(f)
    assert isinstance(raw, dict) and isinstance(raw.get("bills"), list)
    nos = []
    for b in raw["bills"]:
        assert isinstance(b, dict)
        no = b.get("bill_no")
        assert isinstance(no, str) and no.isdigit(), f"의안번호는 숫자 문자열: {no!r}"
        nos.append(no)
        assert b.get("category") in {"kifrs", "tax", "esg", "icfr"}, b
        assert b.get("why"), f"{no}: why 없음"
        if "alternative_of" in b:
            alt = b["alternative_of"]
            assert all(str(x).isdigit() for x in (alt if isinstance(alt, list) else [alt])), b
        if "status" in b:
            assert asm.is_closed(b), f"{no}: status는 closed만 쓴다"
        if "record" in b:  # 자동 기록(공포로 닫힘) — 닫힌 의안에만, 카드를 만들 수 있는 모양
            assert asm.is_closed(b) and isinstance(b["record"], dict), b
            assert set(b["record"]) <= set(asm.FIELDS.values()), b
    assert len(nos) == len(set(nos)), "의안번호 중복"
    assert len(asm.load_watchlist()) == len(nos)  # 로더가 빠뜨리는 항목 없음


def test_pipeline_registers_assembly():
    """2단계(2026-12-11): 수집 파이프라인의 공식 소스 하나다."""
    from sources import main
    assert ("assembly", asm.fetch) in main.OFFICIAL_SOURCES
    assert "assembly" in main.ALLOW_EMPTY_SOURCES and main.SUB_SOURCES["assembly"] == (asm.PART,)
