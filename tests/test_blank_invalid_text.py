# -*- coding: utf-8 -*-
"""요약·영향 칸만 스키마에 어긋난 항목은 그 칸만 비우고 수집을 계속한다 (2027-01-02)."""
import copy
import json

import pytest

from sources import main as m
from sources import notify_mail as nm
from sources._schema import blank_invalid_text, validate
from test_schema import _VALID_DATA, _VALID_ITEM


def _item(**over):
    return dict(copy.deepcopy(_VALID_ITEM), **over)


def test_valid_items_are_untouched():
    items = [_item(), _item(summary=[], impact=None)]
    before = copy.deepcopy(items)
    assert blank_invalid_text(items) == []
    assert items == before


@pytest.mark.parametrize("field, bad, empty, reason", [
    ("summary", ["줄"] * 7, [], "7줄(최대 6줄)"),
    ("summary", "문자열", [], "형식 오류(str)"),
    ("summary", None, [], "형식 오류(NoneType)"),
    ("summary", ["줄", 3], [], "2번째 줄 형식 오류(int)"),
    ("impact", ["목록"], None, "형식 오류(list)"),
])
def test_only_the_bad_field_is_blanked(field, bad, empty, reason):
    good, item = _item(id="ok"), _item(**{field: bad})
    expected = dict(copy.deepcopy(item), **{field: empty})
    assert blank_invalid_text([good, item]) == [
        {"id": "abc123", "title": "법인세법 시행령 일부개정", "field": field, "reason": reason}]
    assert item == expected
    assert good == _item(id="ok")
    data = dict(copy.deepcopy(_VALID_DATA), items=[good, item])
    assert validate(data) == []


def test_other_errors_still_fail():
    item = _item(summary=["줄"] * 7, published_at="2026/08/26")
    missing = _item()
    del missing["impact"]
    blank_invalid_text([item, missing])
    errors = validate(dict(copy.deepcopy(_VALID_DATA), items=[item, missing]))
    assert len(errors) == 2
    assert "published_at" in errors[0] and "impact" in errors[1]


def test_fully_blanked_ai_item_drops_ai_flag():
    """화면이 빈 AI 항목에 "당사 해당사항 없음"을 띄우지 않게."""
    emptied, half = _item(summary="x", impact=None, ai_generated=True), _item(summary="x", ai_generated=True)
    blank_invalid_text([emptied, half])
    assert emptied["ai_generated"] is False
    assert half["ai_generated"] is True


def _run_main(monkeypatch, tmp_path, summary, **over):
    """수집만 가짜로 바꾸고 main()을 끝까지 돌린다."""
    raw = {"id": "law1", "category": "tax", "doc_type": "제·개정", "title": "법인세법 시행령",
           "published_at": m._now_kst_iso()[:10], "effective_date": "2027-07-01", "layer": "L1",
           "source": {"name": "재정경제부", "domain": "law.go.kr", "tier": 1, "type": "official"},
           "urls": {"news": None, "official": "https://law.go.kr/x"}, "matched_keywords": ["법인세법"],
           "stage": "확정", "collected_at": m._now_kst_iso(), "law_meta": {"law_name": "법인세법 시행령"},
           "trust_score": 100, "keyword_score": 30, "final_score": 64.0, **over}
    out = tmp_path / "data.json"
    monkeypatch.setattr(m, "DATA_JSON_PATH", str(out))
    monkeypatch.setattr(m, "collect_all", lambda: ([raw], ["law_api"], []))
    monkeypatch.setattr(m, "summarize", lambda it: {"summary": summary, "impact": ["잘못된 형식"],
                                                    "ai_generated": False})
    monkeypatch.setattr(m, "stamp_first_seen", lambda items, today: None)
    monkeypatch.setattr(m._gap_log, "flush", lambda: None)
    monkeypatch.setattr(m._excluded_log, "flush", lambda: None)
    try:
        m.main()
        code = 0
    except SystemExit as exc:
        code = exc.code
    return code, json.loads(out.read_text(encoding="utf-8"))


def test_main_continues_and_records_blanked(monkeypatch, tmp_path, capsys):
    code, data = _run_main(monkeypatch, tmp_path, ["줄"] * 7)
    assert code == 0
    assert [(it["id"], it["summary"], it["impact"]) for it in data["items"]] == [("law1", [], None)]
    assert [b["field"] for b in data["meta"]["blanked_fields"]] == ["summary", "impact"]
    assert "_blanked_fields" not in data
    assert all(isinstance(s["description"], str) for s in data["schedules"])
    log = capsys.readouterr().out
    assert "법인세법 시행령" in log and "7줄(최대 6줄)" in log


def test_main_still_fails_on_other_schema_error(monkeypatch, tmp_path):
    code, _ = _run_main(monkeypatch, tmp_path, ["줄"], revision_reason=123)
    assert code == 1


def test_ops_mail_lists_title_and_reason(monkeypatch, tmp_path):
    calls = []
    monkeypatch.setattr(nm, "send_via_gmail", lambda *a, **k: calls.append(a))
    for key, value in {"GMAIL_USER": "u@gmail.com", "GMAIL_APP_PASSWORD": "pw", "MAIL_TO": "all@x.com",
                       "MAIL_TO_ADMIN": "admin@x.com", "FORCE_MAIL": "",
                       "SENT_LOG_PATH": str(tmp_path / "sent_log.json"),
                       "OPS_STATE_PATH": str(tmp_path / "ops_state.json"),
                       "CURRENT_DATA_JSON": str(tmp_path / "cur.json"),
                       "PREV_DATA_JSON": str(tmp_path / "cur.json")}.items():
        monkeypatch.setenv(key, value)
    (tmp_path / "cur.json").write_text(json.dumps({"items": [_item()], "meta": {"blanked_fields": [
        {"id": "abc123", "title": "법인세법 시행령", "field": "summary", "reason": "7줄(최대 6줄)"}]}}),
        encoding="utf-8")
    nm._run()
    assert len(calls) == 1
    subject, text, _html, recipients = calls[0][:4]
    assert subject.startswith("[Policy Watch][점검]")
    assert "요약 칸을 비움 — 「법인세법 시행령」: 7줄(최대 6줄)" in text
    assert recipients == ["admin@x.com"]
