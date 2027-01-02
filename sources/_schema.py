# -*- coding: utf-8 -*-
"""site/data.json JSON Schema (SPEC.md §4 + SPEC-ADDENDUM-2.md stage/doc_type
+ SPEC-ADDENDUM.md §4-3 attachments).

`python -m sources._schema site/data.json`로 단독 실행해 기존 파일을 검증할
수도 있다(SPEC.md §8 Phase 4 완료조건: "JSON Schema 검증 스크립트 포함").
"""
from __future__ import annotations

import json
import sys

from jsonschema import Draft202012Validator

# SPEC-ADDENDUM-2.md §2-1 doc_type 14종 열거값 + "논의자료"(2026-08-28 사용자
# 피드백 — TF·실무그룹 중간 산출물, `_utils.is_discussion_material()` 참고) +
# "해외기준"(SPEC-ADDENDUM-7.md §3 안 A — IASB/ISSB, `_utils.is_foreign_standard()`) +
# "자발적용"(2026-09-02 사용자 지시 — KASB sstnb_stndrList.do "자발적용가능" 탭.
# KSSB 공시기준서는 제정·공표는 됐지만 시행일이 아직 없어 강제 적용 대상이
# 아니다. 의무 적용 확정물인 "제·개정"과 구분하려고 별도 타입으로 뺐다 —
# stage는 compute_stage()의 기본값("참고")으로 자동 처리된다.)
DOC_TYPES = [
    "제·개정", "공개초안", "검토의견", "적용지침", "모범규준", "질의회신", "FAQ",
    "예시서식", "감사·검토기준", "해설·교육자료", "로드맵·일정", "보도자료",
    "결정례·판례", "기사", "논의자료", "해외기준", "자발적용",
    # 2026-12-11: 국회 관심 의안 카드(sources/assembly.py). 법령 제·개정(확정)과 구분한다 —
    # 본회의 통과·공포 전후의 국회 단계라 stage는 compute_stage() 기본값("참고").
    "의안",
]
# SPEC-ADDENDUM-2.md §2-2 stage. data.json에는 "확정"까지만 저장(시행예정/시행중은 프론트 계산)
STAGES = ["의견수렴", "확정", "참고"]
CATEGORY_KEYS = ["kifrs", "tax", "icfr", "esg"]

_SOURCE_SCHEMA = {
    "type": "object",
    "required": ["name", "domain", "tier", "type"],
    "properties": {
        "name": {"type": "string"},
        "domain": {"type": ["string", "null"]},
        "tier": {"type": "integer", "minimum": 1, "maximum": 5},
        "type": {"type": "string"},
    },
}

_URLS_SCHEMA = {
    "type": "object",
    "required": ["news", "official"],
    "properties": {
        "news": {"type": ["string", "null"]},
        "official": {"type": ["string", "null"]},
    },
}

_RELATED_NEWS_ITEM_SCHEMA = {
    "type": "object",
    "required": ["title", "source", "url", "published_at"],
    "properties": {
        "title": {"type": "string"},
        "source": {"type": "string"},
        "url": {"type": ["string", "null"]},
        "published_at": {"type": ["string", "null"]},
    },
}

_ITEM_SCHEMA = {
    "type": "object",
    "required": [
        "id", "category", "doc_type", "stage", "title", "summary", "impact",
        "published_at", "collected_at", "effective_date", "source",
        "trust_score", "keyword_score", "final_score", "matched_keywords",
        "urls", "law_meta",
        "is_static", "date_estimated", "duplicate_count", "duplicate_sources", "related_news",
        "is_meeting_schedule", "ai_generated", "revision_reason", "is_roadmap_estimate",
        "effective_date_note",
    ],
    "properties": {
        "id": {"type": "string"},
        "category": {"enum": CATEGORY_KEYS},
        "doc_type": {"enum": DOC_TYPES},
        "stage": {"enum": STAGES},
        "title": {"type": "string", "minLength": 1},
        # minItems 0: 본문도 없고 카드에 없는 추가 사실(첨부파일·시행일)도 없으면
        # 제목·출처 반복을 피하려고 빈 요약을 그대로 둔다(2026-08-28 피드백 반영,
        # 프론트는 빈 배열이면 요약 영역 자체를 렌더링하지 않는다).
        # maxItems 6(2027-01-02): 법제처 항목은 주요내용 3줄(_law_summary.MAX_ITEMS) + "외 N개 항목" 1줄 +
        # 사실 줄 최대 2줄(_summarize._fact_lines: 첨부파일·시행일). 3이던 동안 1/1~1/2 수집이 4회 연속 실패했다.
        "summary": {"type": "array", "items": {"type": "string"}, "minItems": 0, "maxItems": 6},
        "impact": {"type": ["string", "null"]},
        "published_at": {"type": "string", "pattern": r"^\d{4}-\d{2}-\d{2}$"},
        "collected_at": {"type": "string"},
        "effective_date": {"type": ["string", "null"], "pattern": r"^\d{4}-\d{2}-\d{2}$|^$"},
        "source": _SOURCE_SCHEMA,
        "trust_score": {"type": "number"},
        "keyword_score": {"type": "number"},
        "final_score": {"type": "number"},
        "matched_keywords": {"type": "array", "items": {"type": "string"}},
        "urls": _URLS_SCHEMA,
        "law_meta": {"type": ["object", "null"]},
        "attachments": {"type": ["array", "null"]},
        # SPEC-ADDENDUM-4.md §2: 상시 비치 자료(게시판 자체가 상설 참고자료) 플래그.
        "is_static": {"type": "boolean"},
        # published_at을 제목에서 못 뽑아 collected_at으로 대체했으면 true.
        "date_estimated": {"type": "boolean"},
        # §3: 유사 기사 병합 결과. 0/[]이면 중복 없음.
        "duplicate_count": {"type": "integer", "minimum": 0},
        "duplicate_sources": {"type": "array", "items": {"type": "string"}},
        # §4: 공식 항목에 연결된 관련 L3 기사(최대 3건). 비어있으면 렌더 생략.
        "related_news": {"type": "array", "items": _RELATED_NEWS_ITEM_SCHEMA, "maxItems": 3},
        # effective_date가 "시행일"이 아니라 위원회 "회의 진행일자"면 true
        # (kasb.py fetch_schedule(), 2026-08-31 사용자 지시).
        "is_meeting_schedule": {"type": "boolean"},
        # ADDENDUM-8 §4/§5-1: summary/impact가 규칙 기반이 아니라
        # data/summary_cache.json(Claude Code가 직접 작성)에서 왔으면 true —
        # 프론트가 "(AI 생성)" 라벨을 붙인다.
        "ai_generated": {"type": "boolean"},
        # 2026-09-02: law_api.py가 lawService.do의 <제개정이유내용>을 그대로
        # 담는 필드(law.go.kr 항목만 채워짐, 그 외 소스는 null). 원문을 그대로
        # 카드에 노출하지 않는다 — "타법개정"이면 개정 대상 법과 전혀 무관한
        # 내용(예: 정부조직법 개편)이 들어올 수 있어(실측 확인: 부가가치세법
        # 사례) 기계적으로 자르지 않고, 요약 캐시 파이프라인(summary/impact)이
        # 이 필드를 원문 삼아 건별로 판단한 결과만 카드에 보인다.
        "revision_reason": {"type": ["string", "null"]},
        # 2026-09-02: KSSB 자발적용 기준서처럼 data/esg_roadmap.yml의 예정
        # 마일스톤 날짜로 effective_date를 채운 항목이면 true — K-IFRS 등
        # 확정 시행일과 캘린더에서 섞이면 안 되므로(사용자 지시) 프론트가
        # "로드맵 예정" 뱃지로 구분한다(finalize_item() 참고).
        "is_roadmap_estimate": {"type": "boolean"},
        # 2026-09-02: 첨부파일에만 있는 "OO.1.1일 이후 개시 사업연도부터 적용"류
        # 정보를 수동 확인해 effective_date를 채웠을 때, 그 원문 표현을 그대로
        # 담는다(_utils._FISCAL_YEAR_EFFECTIVE_DATES 참고) — 특정 날짜의 확정
        # 시행일이 아니라 회계연도 기준 근사치라는 걸 캘린더 카드에서 알 수
        # 있게(schedules.py의 _description_of()가 description에 병기한다).
        "effective_date_note": {"type": ["string", "null"]},
        # 2026-10-01: KASB 질의회신 전용 원래 날짜(그 외 소스는 null). published_at은
        # 공개일(수집일보다 미래면 수집일)이고, 회신일·공개일 원값은 여기 남긴다
        # (kasb._qna_published_at() 참고).
        "replied_at": {"type": ["string", "null"]},
        "disclosed_at": {"type": ["string", "null"]},
        # 2026-10-20: KASB 질의회신 첨부 hwpx의 요약 입력용 발췌(그 외는 null,
        # kasb._qna_excerpt() 참고). 화면에는 쓰지 않는다.
        "attachment_text": {"type": ["string", "null"]},
        # 2026-10-20: 메일 신규·화면 기본 조회 공통 제외 사유(_utils.feed_hidden_reason()).
        "hidden_reason": {"enum": ["static", "foreign", "meeting", None]},
        # 2026-10-29: 처음 수집일(data/first_seen.json). 최근 정책동향이 공식 자료에 쓴다.
        "first_seen_at": {"type": ["string", "null"]},
        # 2026-12-11: 국회 관심 의안 카드에만 있다(sources/assembly.build_card). 다른 항목엔 키 자체가 없다.
        "bill": {
            "type": "object",
            "required": ["bill_no", "milestone", "stage", "closed", "mail"],
            "properties": {
                "bill_no": {"type": "string"},
                "milestone": {"enum": ["progress", "plenary", "promulgated"]},
                "stage": {"type": "string"},
                "last_change": {"type": ["string", "null"]},
                "closed": {"type": "boolean"},
                "mail": {"type": "boolean"},
            },
        },
    },
}

_SCHEDULE_SCHEMA = {
    "type": "object",
    "required": ["id", "category", "title", "effective_date", "status",
                 "importance", "description", "source", "urls", "is_meeting",
                 "is_roadmap_estimate"],
    "properties": {
        "id": {"type": "string"},
        "category": {"enum": CATEGORY_KEYS},
        "title": {"type": "string"},
        "effective_date": {"type": "string", "pattern": r"^\d{4}-\d{2}-\d{2}$"},
        "status": {"type": "string"},
        "importance": {"enum": ["high", "medium", "low"]},
        "description": {"type": "string"},
        "source": _SOURCE_SCHEMA,
        "urls": _URLS_SCHEMA,
        # 법제처 시행일 등 실제 "시행일정"이면 false, 위원회 "회의 일정"이면
        # true(2026-08-31 사용자 지시 — 캘린더에서 둘을 구분 표시).
        "is_meeting": {"type": "boolean"},
        # item의 is_roadmap_estimate를 그대로 옮겨온다(schedules.py 참고) —
        # 로드맵 예정 날짜면 true, K-IFRS 등 확정 시행일이면 false.
        "is_roadmap_estimate": {"type": "boolean"},
    },
}

# 2026-09-02: "현행 기준" 탭(sources/current_standards.py) — 4개 분야별로
# 형태가 다르다(K-IFRS/ESG는 목록 링크+최근 개정 몇 건, 세법은 법령 목록,
# 내부회계는 3분류 버킷)는 사용자 확정 화면구성 그대로 반영.
_CURRENT_STANDARDS_SCHEMA = {
    "type": "object",
    "required": ["kifrs", "esg", "tax", "icfr"],
    "properties": {
        "kifrs": {
            "type": "object",
            "required": ["catalog_url", "recent"],
            "properties": {
                "catalog_url": {"type": "string"},
                "recent": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "required": ["standard_no", "title", "latest_revision_date", "effective_date", "url"],
                        "properties": {
                            "standard_no": {"type": "string"},
                            "title": {"type": "string"},
                            "latest_revision_date": {"type": ["string", "null"]},
                            "effective_date": {"type": ["string", "null"]},
                            "url": {"type": ["string", "null"]},
                        },
                    },
                },
            },
        },
        "esg": {
            "type": "object",
            "required": ["catalog_url", "recent"],
            "properties": {
                "catalog_url": {"type": "string"},
                "recent": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "required": ["title", "issued_date", "effective_date", "effective_date_scope_note", "is_roadmap_estimate", "url"],
                        "properties": {
                            "title": {"type": "string"},
                            "issued_date": {"type": ["string", "null"]},
                            "effective_date": {"type": ["string", "null"]},
                            # 2026-09-02: 로드맵 추정 시행일의 대상 범위 설명(예: "연결자산
                            # 10조원 이상 코스피부터") — 확정 시행일이면 null.
                            "effective_date_scope_note": {"type": ["string", "null"]},
                            "is_roadmap_estimate": {"type": "boolean"},
                            "url": {"type": ["string", "null"]},
                        },
                    },
                },
            },
        },
        "tax": {
            "type": "object",
            "required": ["laws"],
            "properties": {
                "laws": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "required": ["law_name", "promulgation_date", "enforcement_date", "url"],
                        "properties": {
                            "law_name": {"type": "string"},
                            "promulgation_date": {"type": "string"},  # 없으면 "" — 사용자 지시("빈칸으로")
                            "enforcement_date": {"type": "string"},
                            "url": {"type": ["string", "null"]},
                        },
                    },
                },
            },
        },
        "icfr": {
            "type": "object",
            "required": ["catalog_url", "buckets"],
            "properties": {
                "catalog_url": {"type": "string"},
                "buckets": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "required": ["label", "documents"],
                        "properties": {
                            "label": {"type": "string"},
                            "documents": {
                                "type": "array",
                                "items": {
                                    "type": "object",
                                    "required": ["title", "revision_date", "url"],
                                    "properties": {
                                        "title": {"type": "string"},
                                        "revision_date": {"type": ["string", "null"]},
                                        "url": {"type": ["string", "null"]},
                                    },
                                },
                            },
                        },
                    },
                },
            },
        },
    },
}

DATA_SCHEMA = {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "required": ["meta", "categories", "items", "schedules", "current_standards"],
    "properties": {
        "meta": {
            "type": "object",
            "required": ["schema_version", "generated_at", "window_days", "total_items",
                         "counts_by_category", "sources_ok", "sources_failed"],
            "properties": {
                "schema_version": {"type": "string"},
                "generated_at": {"type": "string"},
                "window_days": {"type": "integer"},
                "total_items": {"type": "integer"},
                "counts_by_category": {"type": "object"},
                "sources_ok": {"type": "array", "items": {"type": "string"}},
                "sources_failed": {"type": "array", "items": {"type": "object"}},
                # 2026-09-08: 구글 뉴스 리다이렉트 URL → 원문 URL 디코딩 성공/시도
                # 건수(옵션 필드 — google_news에서 시도한 게 있을 때만 채워짐).
                # 2027-01-02: 스키마에 안 맞아 비운 요약·영향 칸(blank_invalid_text()). [점검] 메일이 읽는다.
                "blanked_fields": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "required": ["id", "title", "field", "reason"],
                        "properties": {
                            "id": {"type": "string"},
                            "title": {"type": "string"},
                            "field": {"enum": ["summary", "impact"]},
                            "reason": {"type": "string"},
                        },
                    },
                },
                "google_decode_stats": {
                    "type": "object",
                    "properties": {
                        "attempted": {"type": "integer"},
                        "success": {"type": "integer"},
                        # 2026-11-05: 복원 실패 → 전날 원문 URL 재사용 / 그것도 없어 제외
                        "reused": {"type": "integer"},
                        "unresolved": {"type": "integer"},
                    },
                },
            },
        },
        "categories": {
            "type": "array",
            "items": {
                "type": "object",
                "required": ["key", "label", "color", "team"],
                "properties": {
                    "key": {"enum": CATEGORY_KEYS},
                    "label": {"type": "string"},
                    "color": {"type": "string"},
                    "team": {"type": "string"},
                },
            },
        },
        "items": {"type": "array", "items": _ITEM_SCHEMA},
        "schedules": {"type": "array", "items": _SCHEDULE_SCHEMA},
        "current_standards": _CURRENT_STANDARDS_SCHEMA,
    },
}


# 항목의 부가 설명 칸과 비웠을 때의 값 — 이 칸이 어긋나면 칸만 비우고 수집을 계속한다.
_BLANKABLE = {"summary": list, "impact": lambda: None}


def _short_reason(error) -> str:
    """jsonschema 메시지는 값 전체를 담아 길다 — 로그·메일용으로 짧게."""
    if error.validator == "maxItems":
        return f"{len(error.instance)}줄(최대 {error.validator_value}줄)"
    if error.validator == "type":
        where = f"{error.path[-1] + 1}번째 줄 " if isinstance(error.path[-1], int) else ""
        return f"{where}형식 오류({type(error.instance).__name__})"
    return f"{error.validator} 규칙 위반"


def blank_invalid_text(items: list[dict]) -> list[dict]:
    """2027-01-02 사용자 지시: summary·impact가 스키마에 어긋난 항목은 그 칸만 비운다(items를 직접 고침).
    비운 칸을 [{id, title, field, reason}]로 돌려준다. 다른 칸의 오류나 칸 자체가 없는 것은 건드리지
    않는다 — 그건 validate()가 잡아 지금처럼 실패로 끝난다."""
    blanked = []
    for item in items:
        for field, empty in _BLANKABLE.items():
            if field not in item:
                continue
            validator = Draft202012Validator(_ITEM_SCHEMA["properties"][field])
            reasons = []
            for e in validator.iter_errors(item[field]):
                e.path.appendleft(field)
                reasons.append(_short_reason(e))
            if not reasons:
                continue
            item[field] = empty()
            # 둘 다 비면 화면이 AI 항목에 "AI 검토 결과 당사 해당사항 없음"을 띄운다(site/app.js) — 사실이 아니다.
            if item.get("ai_generated") and not item.get("summary") and not item.get("impact"):
                item["ai_generated"] = False
            blanked.append({"id": str(item.get("id")), "title": str(item.get("title")),
                            "field": field, "reason": reasons[0]})
    return blanked


def validate(data: dict) -> list[str]:
    """오류 메시지 리스트를 반환한다(비어있으면 스키마 100% 일치)."""
    validator = Draft202012Validator(DATA_SCHEMA)
    errors = sorted(validator.iter_errors(data), key=lambda e: list(e.path))
    return [f"{'/'.join(str(p) for p in e.path) or '(root)'}: {e.message}" for e in errors]


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "site/data.json"
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    errors = validate(data)
    if not errors:
        print(f"OK: {path}는 스키마와 100% 일치합니다.")
        sys.exit(0)
    print(f"FAIL: {path}에서 {len(errors)}건의 스키마 위반 발견:")
    for e in errors[:50]:
        print(f"  - {e}")
    sys.exit(1)
