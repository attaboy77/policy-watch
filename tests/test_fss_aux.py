# -*- coding: utf-8 -*-
"""금감원 보도자료·주석공시 모범사례 보조 분류 (2026-12-29). 네트워크·실제 메일 없음.

제목은 따로 적은 것 말고는 EXCLUDED_LOG 이력의 금감원 `collect:no_category` 실제 제목이다.
"""
import json
from datetime import datetime, timedelta
from types import SimpleNamespace

import pytest

from sources import main, notify_mail as nm
from sources._utils import classify, make_id_exact
from sources.official import fss

KEEP = {
    "2026년 결산 및 외부감사 관련 유의사항 안내": "kifrs",
    "2027년 외부감사인 선임시 유의사항 안내": "icfr",
    "2027 사업연도 주기적 지정 등 감사인 지정결과 사전통지 실시": "icfr",
    "감사인 지정제도 온라인 설명회 실시": "icfr",
    "2024 회계연도 감사전 재무제표 점검결과 및 유의사항 안내": "kifrs",
    "2026년 상반기 회계심사, 감리 주요 지적사례(11건)를 공개합니다": "kifrs",
    "기업의 가치를 보다 정확히 보여주기 위해 기업의 토지 공시지가가 주석에 공시됩니다": "kifrs",
    "반복되는 매출 부풀리기, 주의가 필요합니다": "kifrs",
}
NOTES = [
    "가상자산 관련 주석공시 모범사례", "개발비 관련 주석공시 모범사례",
    "건설회사의 건설계약 관련 우발부채 주석공시 모범사례", "공정가치 측정 관련 주석공시 모범사례",
    "금융상품(제1109호), 수익(제1115호) 관련 주석공시 모범사례", "금융자산 양도 관련 주석공시 모범사례",
    "온실가스 배출권과 배출부채 관련 주석공시 모범사례", "전기오류수정 관련 주석공시 모범사례",
    "타 기업에 대한 지분의 공시 관련 주석공시 모범사례", "특수관계자거래 주석공시 모범사례",
]
DROP = [
    "사업보고서 등에 대한 조사, 감리결과 조치",
    "사업보고서 등에 대한 조사,감리결과 조치 - 제20차 금융위원회('26.11.23.) 조치 의결 -",
    "2025사업연도 회계법인 사업보고서 분석 결과",
    "계리감리 상시감시 운영체계를 본격 가동하여 보험사 가정관리의 적정성을 촘촘히 감독하겠습니다",
    "이찬진 금융감독원장, 회계법인CEO 및 전문가 간담회 개최",
    "보증금 기반 비대면 신용카드 발급 서비스 등 혁신금융서비스 4건 신규 지정 의결",
    "26년 3분기 혁신금융서비스 지정 정기신청 개시",
    "메리츠증권(주)에 대한 종합금융투자사업자 지정 및 단기금융업 인가",
    "충실한 증권신고서는 신속하게, 부실한 신고서는 엄정하게 심사하겠습니다.",
    "「증권의 발행 및 공시 등에 관한 규정」 개정안 규정변경예고",  # 지어낸 제목
    "상장회사 2곳에 대한 감사인 지정 등 조치",  # 지어낸 제목(제외어 확인용)
    "가상자산사업자 변경신고 심사결과 및 유의사항 안내",
    "주가수익스왑(PRS) 회계처리 논의 진행경과를 알려드립니다",
]


# ── 분류 ────────────────────────────────────────────────────────────────────

@pytest.mark.parametrize("title,category", [*KEEP.items(), *((t, "kifrs") for t in NOTES)])
def test_keep_titles(title, category):
    assert classify(title) is None  # classify()는 그대로 — 언론 판정도 그대로
    assert fss.aux_category(title) == category


@pytest.mark.parametrize("title", DROP)
def test_drop_titles(title):
    assert fss.aux_category(title) is None


def test_already_classified_title_is_not_aux():
    assert fss.aux_category("K-IFRS 제1116호 '리스' 관련 주석공시 모범사례") is None


def _today():
    return datetime.now(fss._KST).date()


def _board(monkeypatch, rows, fetch):
    """rows: [(nttId, 제목, 등록일)]"""
    html = "".join(f'<tr><td>1</td><td class="title"><a href="./view.do?nttId={n}&menuNo=1&pageIndex=1">{t}</a></td>'
                   f'<td>부서</td><td>{d}</td></tr>' for n, t, d in rows)
    monkeypatch.setattr(fss._http, "get",
                        lambda *a, **kw: SimpleNamespace(text=f"<table><tbody>{html}</tbody></table>"))
    logged = []
    monkeypatch.setattr(fss._excluded_log, "skip", lambda **kw: logged.append((kw["reason"], kw["title"])))
    items, reasons = fetch()
    assert reasons == []
    return items, logged


def test_press_board_keeps_and_drops(monkeypatch):
    d = _today().isoformat()
    titles = [*KEEP, *DROP]
    items, logged = _board(monkeypatch, [(i, t, d) for i, t in enumerate(titles, 1)], fss.fetch_press)
    assert {it["title"]: it["category"] for it in items} == KEEP
    assert not any(it["is_static"] for it in items)
    assert set(t for _, t in logged) == set(DROP)
    assert all(fss.is_aux_item(it) for it in items)


def test_old_notes_are_static_new_note_is_not(monkeypatch):
    old, new = "2018-02-02", _today().isoformat()
    items, _ = _board(monkeypatch, [(1, NOTES[1], old), (2, "리스 변경 관련 주석공시 모범사례", new)],
                      fss.fetch_disclosure_notes)
    assert [it["is_static"] for it in items] == [True, False]


def test_first_seen_starts_from_published_date(tmp_path):
    path = tmp_path / "first_seen.json"
    path.write_text(json.dumps({"x": {"first": "2026-01-01", "last": "2026-12-28"}}))
    aux = _item(1, "2027 사업연도 주기적 지정 등 감사인 지정결과 사전통지 실시", "2026-10-19")
    other = _item(2, "K-IFRS 제1118호 안내", "2026-10-19")
    main.stamp_first_seen([aux, other], "2026-12-30", path=str(path))
    assert (aux["first_seen_at"], other["first_seen_at"]) == ("2026-10-19", "2026-12-30")


# ── 메일: 첫 실행 0건, 그 뒤 새 자료는 발송 ─────────────────────────────────

def _item(ntt, title, published):
    url = f"{fss.FSS_BASE}/fss/bbs/B0000188/view.do?nttId={ntt}&menuNo=200218"
    return {"id": make_id_exact(url), "category": "kifrs", "title": title, "summary": [], "impact": None,
            "published_at": published, "source": {"name": "금융감독원", "type": "official"},
            "urls": {"news": None, "official": url}}


OK = {"sources_ok": ["fss"], "sources_failed": []}


@pytest.fixture
def run(monkeypatch, tmp_path):
    calls = []
    monkeypatch.setattr(nm, "send_via_gmail", lambda *a, **k: calls.append(a))
    (tmp_path / "bills.yml").write_text("bills: []\n")
    for k, v in {"GMAIL_USER": "u@gmail.com", "GMAIL_APP_PASSWORD": "pw", "MAIL_TO": "a@x.com",
                 "SENT_LOG_PATH": str(tmp_path / "sent_log.json"), "OPS_STATE_PATH": str(tmp_path / "ops.json"),
                 "SOURCE_HEALTH_PATH": str(tmp_path / "health.json"), "CURRENT_DATA_JSON": str(tmp_path / "cur.json"),
                 "PREV_DATA_JSON": str(tmp_path / "prev.json"), "BILLS_WATCH_PATH": str(tmp_path / "bills.yml")}.items():
        monkeypatch.setenv(k, v)
    monkeypatch.delenv("MAIL_TO_ADMIN", raising=False)
    monkeypatch.delenv("FORCE_MAIL", raising=False)
    base = nm._now_kst()
    state = {"prev": []}

    def _go(day, items, meta=OK, hour=10):
        now = (base + timedelta(days=day)).replace(hour=hour)
        monkeypatch.setattr(nm, "_now_kst", lambda: now)
        (tmp_path / "prev.json").write_text(json.dumps({"items": state["prev"], "meta": {}}))
        (tmp_path / "cur.json").write_text(json.dumps({"items": items, "meta": {**meta, "generated_at": now.isoformat()}}))
        state["prev"] = items
        before = len(calls)
        nm._run()
        return [c for c in calls[before:] if not c[0].startswith(nm.OPS_SUBJECT_PREFIX)]
    _go.tmp = tmp_path
    return _go


OLD = [_item(i, t, "2026-12-10") for i, t in enumerate(KEEP, 1)]
NEW = _item(99, "2027년 결산 및 외부감사 관련 유의사항 안내", "2026-12-30")


def test_first_run_no_mail_then_new_item_is_mailed(run):
    assert run(0, OLD) == []
    assert not json.loads((run.tmp / "sent_log.json").read_text())  # 보낸 적 없으니 발송 이력엔 안 남긴다
    mails = run(1, OLD + [NEW])
    assert len(mails) == 1 and "신규 1건" in mails[0][0] and NEW["title"] in mails[0][1]
    assert run(2, OLD + [NEW]) == []


def test_silent_item_that_disappears_and_returns_is_not_mailed(run):
    run(0, OLD)
    assert run(1, OLD[1:]) == [] and run(2, OLD) == []


def test_first_run_before_8_does_not_hold_old_items(run):
    assert run(0, OLD, hour=6) == []
    assert run(0, OLD, hour=10) == []


def test_other_new_items_are_still_mailed_on_first_run(run):
    other = _item(50, "K-IFRS 제1118호 시행 안내", "2026-12-30")
    mails = run(0, OLD + [other])
    assert len(mails) == 1 and "신규 1건" in mails[0][0] and not any(t in mails[0][1] for t in KEEP)


@pytest.mark.parametrize("failed_meta", [
    {"sources_ok": ["fss"], "sources_failed": [{"name": "fss_press"}]},
    {"sources_ok": [], "sources_failed": [{"name": "fss"}]},
])
def test_press_failure_on_first_run_postpones_seed(run, failed_meta):
    assert run(0, [], meta=failed_meta) == []
    assert run(1, OLD) == []
    assert len(run(2, OLD + [NEW])) == 1
