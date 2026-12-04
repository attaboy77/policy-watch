# -*- coding: utf-8 -*-
"""법제처(law_api) 항목의 규칙 기반 요약 — 개정이유(revision_reason)에서 뽑는다.

2026-12-04 사용자 지시. 요약 칸이 "시행일 YYYY.MM.DD" 한 줄뿐이라 내용을 알려면
개정이유 전문(1,800자 안팎)을 직접 읽어야 했다. 규칙 기반이고 원문 문장을
그대로 옮긴다 — 지어내지 않는다. 문장 중간에서 끊지 않고, 줄(항목·문단) 단위로만
넣거나 뺀다. 근거 수치는 docs/REPORT.md(2026-12-04) 참고.

개정이유 텍스트 모양(이력 26건 전수 확인):
    [일부개정]                ← 첫 줄 태그 ([제정] 1건)
    ◇ 개정이유               ← 15건: 개정이유 / 주요내용 두 절
    ...                         10건: "◇ 개정이유 및 주요내용" 한 절(가./나. 항목 없음)
    ◇ 주요내용                  1건: 제정이유 / 주요내용
    가. ...                  ← 항목 제목 줄(짧은 제목 또는 완결된 한 문장)
    ...
    <법제처 제공>            ← 꼬리표(<재정경제부 제공> 도 있음, 없는 것도 1건)

**타법개정**(law_meta.revision_type == "타법개정")은 법제처가 개정을 일으킨
*원 법령*의 개정이유를 그대로 보여준다 — 12-03 법인세법 시행령의 주요내용은
"포상금 지급 기준(제17조의2)" 등 지방자치분권 특별법 시행령의 조문이다. 그걸
법인세법 시행령 카드에 요약으로 붙이면 법인세법 시행령이 그렇게 바뀐 것처럼
읽힌다. 그래서 타법개정은 주요내용 대신 "어느 법령 개정의 후속인지"만 적는다.

모양이 예상과 다르거나(◇ 절 없음, HTML 조각, 깨진 글자) 넣을 줄이 없으면
None을 돌려준다 — 호출부(_summarize._build_summary)가 기존 규칙(시행일 줄만)으로
폴백한다. 지금보다 나빠지는 경우가 없게 하는 장치다.
"""
from __future__ import annotations

import re

# 주요내용 항목 제목은 앞에서부터 최대 3개. 이력의 항목 수는 3~11개(중앙값 5) —
# 3개면 절반 이상 건에서 과반을 보여주고 나머지는 "외 N개 항목"으로 알린다.
MAX_ITEMS = 3
# 항목 제목 글자수 합의 상한. 제목은 10~170자(중앙값 47) — 짧은 제목은 3개가
# 다 들어가고(≈140자), 완결 문장형 제목(130~170자)은 2개에서 멈춘다.
# 첫 항목은 길어도 넣는다(최대 170자 — 자르지 않음).
ITEM_CHAR_BUDGET = 300
# "개정이유 및 주요내용" 한 절짜리는 대개 한 문장이라 항목 경계가 없다. 절 전체가
# 이 길이 이하일 때만 통째로 넣고, 넘으면 넣지 않는다(이력 241~632자 → 10건 전부 들어감).
COMBINED_MAX_CHARS = 700

_ITEM_HEAD_RE = re.compile(r"^[가-하]\.\s")
_FOOTER_RE = re.compile(r"^<[^<>]{1,20}제공>$")
_BROKEN_RE = re.compile(r"�|<\s*/?\s*[a-zA-Z][^>]*>|&(?:[a-zA-Z]+|#\d+);")
# 「X」이 개정(법률 제NNNNN호, ...)됨에 따라 — 타법개정의 원인 법령
_TRIGGER_RE = re.compile(r"「([^」]+)」[이가]\s*(?:일부\s*|전부\s*)?(?:개정|제정)\s*\([^)]*\)\s*됨에\s*따라")


def _lines(text: str) -> list[str]:
    return [ln.strip() for ln in text.splitlines() if ln.strip()]


def parse_sections(text: str) -> list[tuple[str, list[str]]]:
    """◇ 머리줄 단위로 나눈 [(머리줄 텍스트, 본문 줄들)]. 꼬리표(<… 제공>)는 버린다.
    ◇ 머리줄이 하나도 없으면 빈 리스트."""
    sections: list[tuple[str, list[str]]] = []
    for ln in _lines(text):
        if _FOOTER_RE.match(ln):
            continue
        if ln.startswith("◇"):
            sections.append((ln.lstrip("◇").strip(), []))
        elif sections:
            sections[-1][1].append(ln)
    return sections


def _main_content_lines(sections: list[tuple[str, list[str]]]) -> list[str] | None:
    """주요내용 절에서 요약 줄을 뽑는다. 못 뽑으면 None."""
    main = [(head, body) for head, body in sections if "주요내용" in head]
    if not main:
        return None
    head, body = main[0]
    if not body:
        return None
    headings = [ln for ln in body if _ITEM_HEAD_RE.match(ln)]
    if headings:
        picked: list[str] = []
        used = 0
        for h in headings[:MAX_ITEMS]:
            if h.endswith(","):  # 원문이 문장 중간에서 줄을 바꾼 경우 — 거기서 멈춘다
                break
            if picked and used + len(h) > ITEM_CHAR_BUDGET:
                break
            picked.append(h)
            used += len(h)
        if not picked:
            return None
        rest = len(headings) - len(picked)
        if rest:
            picked.append(f"외 {rest}개 항목(개정이유 전문 참고)")
        return picked
    # 항목 없는 한 절짜리("개정이유 및 주요내용") — 절 전체를 통째로만 넣는다.
    whole = " ".join(body)
    if len(whole) > COMBINED_MAX_CHARS:
        return None
    if not re.search(r"[.。]$", whole):  # 문장으로 끝나지 않으면 넣지 않는다
        return None
    return [whole]


def _other_law_lines(text: str) -> list[str]:
    m = _TRIGGER_RE.search(" ".join(_lines(text)))
    first = (f"타법개정 — 「{m.group(1)}」 개정에 따른 후속 개정" if m
             else "타법개정 — 다른 법령 개정에 따른 후속 개정")
    return [first, "개정이유 전문은 개정을 일으킨 원 법령 기준"]


def summary_lines(item: dict) -> list[str] | None:
    """법제처 항목이면 개정이유에서 뽑은 요약 줄(시행일 줄 제외), 아니면 None.
    None이면 호출부가 기존 규칙으로 폴백한다."""
    if not item.get("law_meta"):
        return None
    text = item.get("revision_reason") or ""
    if not text.strip() or _BROKEN_RE.search(text):
        return None
    if (item["law_meta"].get("revision_type") or "") == "타법개정":
        return _other_law_lines(text)
    sections = parse_sections(text)
    if not sections:
        return None
    return _main_content_lines(sections)
