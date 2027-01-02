# -*- coding: utf-8 -*-
"""sources/_law_summary.py — 법제처 항목 요약을 개정이유에서 뽑는 규칙 (2026-12-04)."""
import copy

import pytest

from sources import _law_summary
from sources._schema import validate
from sources._summarize import summarize
from test_schema import _VALID_DATA

SEPARATE = """[일부개정]
◇ 개정이유
법인세 부담을 정상화하려는 것임.
◇ 주요내용
가. 사회적기업의 기부금 세제지원 확대(제24조제3항)
사회적기업에 대한 기부금을 확대함.
나. 투자목적회사 소득공제 신설(제51조의2)
1) 세부 내용임.
다. 법인세 세율 조정(제55조제1항)
과세표준 구간별 세율을 1퍼센트포인트 인상함.
라. 그 밖의 정비
마. 또 다른 정비
<법제처 제공>"""

COMBINED = """[일부개정]


◇ 개정이유 및 주요내용


  퇴직소득 정산 방법을 합리화하는 등의 내용으로 「소득세법 시행령」이 개정(대통령령 제36343호, 2026. 5. 22. 공포ㆍ시행)됨에 따라,
  퇴직소득원천징수영수증 등을 발급하도록 정비하려는 것임.


<재정경제부 제공>"""

OTHER_LAW = """[일부개정]
◇ 개정이유
「외국환거래법」이 개정(법률 제21714호, 2026. 6. 2. 공포, 12. 3. 시행)됨에 따라, 세부 사항을 정하려는 것임.
◇ 주요내용
가. 가상자산이전업무의 세부 범위(제9조의3 신설)
<법제처 제공>"""


def _law_item(reason, revision_type="일부개정", effective="2026-07-01"):
    # id 없음 — 실제 summary_cache.json과 무관하게 규칙 기반 경로만 탄다.
    return {
        "category": "tax", "doc_type": "제·개정", "title": "법인세법",
        "effective_date": effective, "attachments": None,
        "source": {"name": "재정경제부", "domain": "law.go.kr", "tier": 1, "type": "official"},
        "revision_reason": reason,
        "law_meta": {"law_name": "법인세법", "revision_type": revision_type},
    }


def test_separate_sections_take_first_three_headings_then_count_and_date():
    s = summarize(_law_item(SEPARATE))["summary"]
    assert s == [
        "가. 사회적기업의 기부금 세제지원 확대(제24조제3항)",
        "나. 투자목적회사 소득공제 신설(제51조의2)",
        "다. 법인세 세율 조정(제55조제1항)",
        "외 2개 항목(개정이유 전문 참고)",
        "시행일 2026.07.01",
    ]


def test_heading_budget_stops_at_item_boundary():
    long_a = "가. " + "가" * 160 + "함."
    long_b = "나. " + "나" * 160 + "함."
    text = f"[일부개정]\n◇ 개정이유\n이유.\n◇ 주요내용\n{long_a}\n{long_b}\n<법제처 제공>"
    s = summarize(_law_item(text))["summary"]
    assert s == [long_a, "외 1개 항목(개정이유 전문 참고)", "시행일 2026.07.01"]


def test_combined_section_kept_whole_with_whitespace_normalized():
    s = summarize(_law_item(COMBINED))["summary"]
    assert len(s) == 2
    assert s[0].startswith("퇴직소득 정산 방법을") and s[0].endswith("정비하려는 것임.")
    assert "\n" not in s[0] and "  " not in s[0]
    assert s[1] == "시행일 2026.07.01"


def test_combined_section_too_long_falls_back_to_date_only():
    text = "[일부개정]\n◇ 개정이유 및 주요내용\n" + "가" * 800 + "임.\n<법제처 제공>"
    assert summarize(_law_item(text))["summary"] == ["시행일 2026.07.01"]


def test_other_law_revision_names_trigger_law_not_its_main_content():
    s = summarize(_law_item(OTHER_LAW, revision_type="타법개정"))["summary"]
    assert s == [
        "타법개정 — 「외국환거래법」 개정에 따른 후속 개정",
        "개정이유 전문은 개정을 일으킨 원 법령 기준",
        "시행일 2026.07.01",
    ]


def test_other_law_revision_without_trigger_phrase():
    s = summarize(_law_item(SEPARATE, revision_type="타법개정"))["summary"]
    assert s[0] == "타법개정 — 다른 법령 개정에 따른 후속 개정"


def test_no_reason_keeps_old_behaviour():
    assert summarize(_law_item(None))["summary"] == ["시행일 2026.07.01"]


def test_unexpected_shapes_fall_back():
    for text in ("◇ 개정이유\n<p>본문</p>", "머리줄 없는 텍스트", "깨진�글자\n◇ 주요내용\n가. 항목"):
        assert summarize(_law_item(text))["summary"] == ["시행일 2026.07.01"]


def test_non_law_item_untouched():
    assert _law_summary.summary_lines({"revision_reason": SEPARATE}) is None


TABEOP_IMPACT = "2026.07.01부터 적용. 원 법령 개정에 따른 후속 개정 — 세법 내용 변경 여부 확인 필요"


def test_other_law_revision_impact_states_fact_only():
    assert summarize(_law_item(OTHER_LAW, revision_type="타법개정"))["impact"] == TABEOP_IMPACT
    # 개정이유가 없어도 타법개정이면 같은 문구
    assert summarize(_law_item(None, revision_type="타법개정"))["impact"] == TABEOP_IMPACT
    assert "조치 불필요" not in TABEOP_IMPACT


def test_partial_revision_impact_unchanged():
    assert summarize(_law_item(SEPARATE))["impact"] == "2026.07.01부터 적용. 세무팀 사전 검토 필요."


def test_other_law_revision_cached_none_impact_stays_empty():
    item = dict(_law_item(OTHER_LAW, revision_type="타법개정"), id="x2")
    r = summarize(item, cache={"x2": {"summary": ["요약"], "impact": None}})
    assert r["impact"] is None


def test_other_law_revision_hand_written_impact_wins():
    item = dict(_law_item(OTHER_LAW, revision_type="타법개정"), id="x3")
    r = summarize(item, cache={"x3": {"summary": ["요약"], "impact": "손으로 쓴 영향"}})
    assert r["impact"] == "손으로 쓴 영향"


def test_cached_summary_wins():
    item = dict(_law_item(SEPARATE), id="x1")
    r = summarize(item, cache={"x1": {"summary": ["손으로 쓴 요약"], "impact": "영향"}})
    assert r == {"summary": ["손으로 쓴 요약"], "impact": "영향", "ai_generated": True}


@pytest.mark.parametrize("attachments, n_lines", [(None, 5), ([{"name": "개정문.hwpx", "url": "https://law.go.kr/f"}], 6)])
def test_partial_revision_with_many_headings_passes_schema(attachments, n_lines):
    """2027-01-01: 항목 5개 이상인 일부개정이 요약 5줄이 돼 스키마(당시 최대 3줄)에 걸려 수집이 멈췄다.
    첨부까지 있으면 이 규칙이 낼 수 있는 최대인 6줄이다."""
    item = dict(_law_item(SEPARATE), attachments=attachments)
    result = summarize(item)
    assert len(result["summary"]) == n_lines
    data = copy.deepcopy(_VALID_DATA)
    data["items"][0].update(result, attachments=attachments)
    assert validate(data) == []
