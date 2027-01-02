# -*- coding: utf-8 -*-
"""오케스트레이터 (entry point).

각 소스 수집기를 독립적으로 실행하고(한 소스 실패가 전체를 죽이지 않도록),
정제 파이프라인(중복 제거 → 계층별 상한/정렬 → 요약 → 스키마 확정)을 거쳐
site/data.json을 생성한다.

실행: python -m sources.main
"""
from __future__ import annotations

import concurrent.futures
import json
import os
import sys
from datetime import datetime, timezone, timedelta

from . import _excluded_log, _first_seen, _gap_log, _source_health
from ._config import CATEGORIES, COLLECT_WINDOW_DAYS, DISABLED_SOURCES, SOURCE_LABELS
from ._schema import blank_invalid_text, validate as validate_schema
from ._summarize import summarize
from .current_standards import build_current_standards
from ._utils import (apply_applicability_gate, apply_blog_community_filter,
                     apply_category_caps_with_excluded,
                     apply_company_event_filter_with_excluded, apply_company_self_activity_filter,
                     apply_corporate_pr_filter, apply_excluded_ids_filter, apply_org_staffing_filter,
                     apply_internal_activity_filter,
                     apply_foreign_news_filter, apply_foreign_tax_filter, apply_other_industry_tax_filter, apply_industry_tax_program_filter, apply_local_gov_petition_filter, apply_news_age_limit,
                     apply_non_target_tax_subject_filter, apply_opinion_piece_filter, apply_reader_content_filter,
                     apply_regulatory_gate, apply_standard_setter_governance_filter,
                     attach_related_news_with_excluded, dedupe,
                     dedupe_doc_variants, dedupe_similar_news_with_excluded, finalize_item,
                     mark_standing_documents, normalize_news_item)
from .schedules import build_schedules

from . import google_news, naver_news
from .official import kasb, fss, moef, nts, fsc, lawmaking
from . import policy_briefing, law_api, assembly

_KST = timezone(timedelta(hours=9))
DATA_JSON_PATH = "site/data.json"
SCHEMA_VERSION = "1.0"

# 2026-09-08: GitHub Actions에서 kasb.or.kr(국내 전용 사이트로 추정)가 응답을
# 안 줘서 크롤링 전체가 12분+ 멈춘 사고 발생 후 도입 — 소스 하나(fetch 함수
# 전체)가 이 시간(초) 안에 안 끝나면 실패로 간주하고 전일 캐시로 넘어간다.
# _http.py가 개별 HTTP 요청엔 이미 15초 타임아웃+재시도 3회를 걸어두지만
# (요청 1건당 최대 ~46.5초), 소스 하나가 그런 요청을 여러 번 순차로 하면
# (예: kasb.fetch()는 5개 하위 fetch를 차례로 호출) 합산 시간엔 상한이
# 없었다 — 이 상수가 그 상한 역할을 한다.
SOURCE_TIMEOUT_SECONDS = 60

# 2026-09-09: law_api만 이틀 연속(현재 3일째) 60초를 넘겨 실패 — 로컬 실측은
# 13.5초인데 Actions는 60초 초과라 격차 원인(프록시 왕복 지연/law_api만 유독
# 느림/재시도+백오프 중첩)이 아직 안 밝혀졌다. 원인을 Actions 로그로 확인할
# 때까지 임시로 law_api만 상한을 올려 데이터부터 살린다(사용자 지시 — "상한
# 올리기보다 요청을 줄이는 쪽"이 원칙이었지만 이번엔 원인 파악 전 응급 조치).
# 다른 소스는 기존 60초 그대로 — law_api.py의 요청당 로그(`_timed_get_govt`)로
# 실측 데이터가 모이면 원인 확인 후 이 예외를 다시 없애거나 구조적으로 고칠 것.
SOURCE_TIMEOUT_OVERRIDES = {"law_api": 120,
                            # 2026-12-11: 국회 의안 — 의안당 2초 간격 + 직접 접속 실패 시 프록시 전환(최대 ~20초)
                            "assembly": 120}

# 2026-10-01: 관련 항목이 없는 날 0건이 정상인 소스. 이 소스들은 목록 전체를 받아
# 우리 카테고리·세목에 걸리는 것만 남기므로(moef/fsc/policy_briefing) 또는 검색 결과가
# 원래 드물어서(lawmaking) 0건이 흔하다 — 9/9엔 이 0건을 "프록시 경유 시 0건"으로
# 오진해 moef/fsc/policy_briefing을 꺼뒀었다. 대신 각 어댑터가 "목록 행을 하나도 못
# 읽음/전 페이지 실패"를 스스로 예외로 올려 진짜 실패와 구분한다.
ALLOW_EMPTY_SOURCES = {"moef", "fsc", "policy_briefing", "lawmaking",
                       # 2026-12-11: 관심 의안이 전부 닫혔거나 목록이 비면 0건이 정상 — 낡은 목록은
                       # notify_mail이 [점검]으로 따로 알린다(assembly.watch_status_lines).
                       "assembly"}

# 2026-10-14: 하위 수집을 여러 개 가진 소스의 부분 키. 어댑터가 `PartialFetch`로
# 일부 실패를 알리면 실패한 부분만 전일 캐시로 채우고, 연속 실패 횟수는
# "{소스}_{부분}" 키로 따로 센다(라벨은 `SOURCE_LABELS`).
SUB_SOURCES = {"fss": ("b2", "b3", "press", "notes", "cases"),  # fss press·notes, fsc notice: 11/14
               "kasb": ("notices", "qna", "schedule"),  # kasb·fsc list: 11/13
               "fsc": ("list", "notice"),
               "assembly": ("bills",),  # 2026-12-11: 관심 의안 일부 조회 실패(어느 의안인지는 사유에)
               # 2026-12-12(위험 3번): 법령(검색 루트)별 — 키가 법령명이라 [점검]에 어느 법령인지 바로 보인다.
               "law_api": tuple(law_api.search_roots())}


def _fetch_with_timeout(fetch_fn, *, timeout: float):
    """`fetch_fn()`을 별도 스레드에서 실행하고 `timeout`초 안에 못 끝내면
    `concurrent.futures.TimeoutError`를 올린다.

    파이썬은 실행 중인 스레드를 강제 종료할 수 없다 — 시간을 초과한 스레드는
    백그라운드에서 계속 돌다가 결국(각 HTTP 요청 자체의 타임아웃 덕에) 스스로
    끝난다. 다만 호출부(collect_all)는 이 함수가 예외를 던지는 즉시 그 결과를
    기다리지 않고 다음 소스로 넘어간다 — "소스 하나의 응답 지연이 전체
    크롤링을 막지 않는다"가 목적이라 완전한 강제 종료까지는 필요 없다.

    2026-09-09: 소스마다 다른 상한을 줄 수 있도록 `timeout`을 호출부(collect_all)가
    `SOURCE_TIMEOUT_OVERRIDES`를 참고해 명시적으로 넘기게 바꿨다(기본값 없음 —
    호출부가 매번 어떤 상한을 쓰는지 스스로 결정하게 강제).
    """
    executor = concurrent.futures.ThreadPoolExecutor(max_workers=1)
    future = executor.submit(fetch_fn)
    try:
        return future.result(timeout=timeout)
    finally:
        executor.shutdown(wait=False, cancel_futures=True)

# (소스명, fetch 함수) — 이미 최종 스키마에 가까운 모양을 반환하는 어댑터들.
OFFICIAL_SOURCES = [
    ("kasb", kasb.fetch),
    ("fss", fss.fetch),
    ("moef", moef.fetch),
    ("nts", nts.fetch),
    ("fsc", fsc.fetch),
    ("policy_briefing", policy_briefing.fetch),
    ("law_api", law_api.fetch),
    ("lawmaking", lawmaking.fetch),
    ("assembly", assembly.fetch),  # 2026-12-11: 국회 관심 의안(data/bills_watch.yml)
]
# (소스명, fetch_all 함수) — 카테고리별 raw item을 돌려주는 뉴스 어댑터. normalize 필요.
NEWS_SOURCES = [
    ("google_news", google_news.fetch_all, "news"),
    ("naver_news", naver_news.fetch_all, "news"),
]


def _now_kst_iso() -> str:
    return datetime.now(_KST).isoformat(timespec="seconds")


def _use_fallback(name: str, reason: str, cache: dict, health: dict, now_iso: str,
                   items: list[dict], sources_failed: list[dict],
                   fallback_items: list[dict] | None = None) -> None:
    """소스 실패 공통 처리(2026-09-07): 연속 실패 횟수 갱신 + 캐시에 어제 성공분이
    있으면 그대로 이번 실행 items에 합쳐 "그 소스만 0건"이 되는 걸 막는다.
    캐시가 없으면(이 소스가 아직 한 번도 성공한 적 없음) 어쩔 수 없이 0건 그대로.
    2026-10-14: 하위 수집 부분 실패는 `fallback_items`로 그 부분의 캐시만 넘긴다."""
    consecutive = _source_health.record_failure(health, name, reason, now_iso)
    label = SOURCE_LABELS.get(name, name)
    if fallback_items is None:
        fallback_items = cache.get(name) or []
    # 2026-12-03: 경고 문구의 일수는 failing_since(실패 시작 날짜)로 센다 — consecutive_failures는 실행 횟수.
    entry = {"name": name, "reason": reason, "consecutive_failures": consecutive,
             "failing_since": health[name].get("failing_since")}
    if fallback_items:
        items.extend(fallback_items)
        entry["used_fallback"] = True
        entry["fallback_count"] = len(fallback_items)
        print(f"[main] {label}({name}) 수집 실패({reason}) → 전일 캐시 {len(fallback_items)}건으로 대체 "
              f"(연속 {consecutive}회째 실패)")
    else:
        entry["used_fallback"] = False
        print(f"[main] {label}({name}) 수집 실패({reason}) → 캐시된 이전 데이터 없음, 0건 "
              f"(연속 {consecutive}회째 실패)")
    sources_failed.append(entry)


def collect_all() -> tuple[list[dict], list[str], list[dict]]:
    """모든 소스를 독립적으로 수집한다. 하나가 죽어도 나머지는 계속 진행(SPEC §9-4).

    2026-09-07: 소스가 실패하면 예전처럼 0건으로 두지 않고, 마지막으로 성공했을
    때 캐시해둔 결과(`data/source_cache.json`)를 그대로 쓴다 — id가 유지되므로
    다음 실행에서 그 소스가 다시 살아나도 notify_mail이 "신규"로 오판하지 않는다.

    2026-09-08: 소스마다 시작 직전에 "수집 시도: {라벨}" 로그를 남기고,
    `_fetch_with_timeout()`으로 감싸 `SOURCE_TIMEOUT_SECONDS`(60초) 안에
    못 끝내면 실패로 간주해 전일 캐시로 넘어간다 — GitHub Actions에서 국내
    전용 사이트(kasb.or.kr로 추정)가 응답을 안 줘서 크롤링 전체가 12분+
    멈춘 사고 대응.

    2026-09-09: OFFICIAL_SOURCES도 NEWS_SOURCES처럼 "예외 없이 반환했지만
    빈 리스트"도 실패로 본다(전에는 성공으로 처리돼 캐시가 빈 값으로
    덮어써졌다 — 다음에 그 소스가 진짜 성공하면 과거분 전체가 "신규"로
    오판되는 사고로 이어짐, nts 9/4·9/9 재발 실측으로 확인).

    2026-09-09: `DISABLED_SOURCES`(`data/source_toggles.yml`)에 있는 소스는
    아예 시도하지 않고 건너뛴다 — moef/fsc/policy_briefing이 프록시 경유 시
    0건을 반환하는데 캐시도 없어 폴백할 데가 없어서, 매 실행 로그와 메일에
    실패 경고만 계속 쌓이는 걸 막기 위함(사용자 지시). 시도 자체를 안 하므로
    `sources_ok`/`sources_failed` 어디에도 안 잡히고, `record_failure`도
    호출되지 않아 연속 실패 카운트도 안 늘어난다 — 다시 켤 때 그 카운트가
    남아있던 이전 값 그대로부터 이어지지 않고 조용히 사라져 있다는 뜻.
    """
    items: list[dict] = []
    sources_ok: list[str] = []
    sources_failed: list[dict] = []
    cache = _source_health.load_cache()
    # 2026-12-29: 정책브리핑이 실패해 옛 캐시를 쓰더라도 새 id로 나가게 한다.
    if cache.get("policy_briefing"):
        cache["policy_briefing"] = [policy_briefing.relink_item(it) for it in cache["policy_briefing"]]
    health = _source_health.load_health()
    now_iso = _now_kst_iso()

    for name, fetch_fn in OFFICIAL_SOURCES:
        if name in DISABLED_SOURCES:
            continue
        label = SOURCE_LABELS.get(name, name)
        timeout = SOURCE_TIMEOUT_OVERRIDES.get(name, SOURCE_TIMEOUT_SECONDS)
        print(f"[main] 수집 시도: {label}({name})")
        try:
            got = _fetch_with_timeout(fetch_fn, timeout=timeout)
            if got or name in ALLOW_EMPTY_SOURCES:
                items.extend(got)
                sources_ok.append(name)
                cache[name] = got
                _source_health.record_success(health, name, now_iso)
                for part in SUB_SOURCES.get(name, ()):
                    if f"{name}_{part}" in DISABLED_SOURCES:  # 11/14: 하위 수집만 끈 경우 기록 안 함
                        continue
                    _source_health.record_success(health, f"{name}_{part}", now_iso)
            else:
                # 2026-09-09: 예외 없이 빈 리스트가 와도 실패로 본다 — 그대로
                # "성공"으로 두면 cache[name]이 빈 값으로 덮어써져서, 다음에
                # 이 소스가 진짜로 성공할 때 과거분 전체가 "신규"로 오판된다
                # (nts 9/4·9/9 재발 사고, docs/NEXT.md 참고). NEWS_SOURCES는
                # 이미 이 가드가 있었는데 OFFICIAL_SOURCES엔 빠져 있었다.
                _use_fallback(name, "결과 0건(응답 없음 또는 파싱 실패)",
                              cache, health, now_iso, items, sources_failed)
        except _source_health.PartialFetch as pf:
            # 2026-10-14: 성공한 부분은 그대로, 실패한 부분만 전일 캐시에서 골라 채운다.
            # 소스 자체는 성공으로 보고, 캐시는 "이번 성공분 + 채운 전일분"으로 갱신해
            # 실패가 며칠 이어져도 그 부분 항목이 캐시에서 사라지지 않게 한다.
            prior = cache.get(name) or []
            merged = list(pf.items)
            for part, reason in pf.failed.items():
                # 2026-11-13: 행 일부만 해석 실패한 부분은 이번 수집분이 있으므로, 전일 캐시에서는
                # 이번에 없는 id(=건너뛴 행의 어제 모습)만 채운다 — 중복 방지 + 하루 빠졌다 신규로 재발송 방지.
                have = {it.get("id") for it in merged}
                part_cached = [it for it in prior if pf.part_of(it) == part and it.get("id") not in have]
                _use_fallback(f"{name}_{part}", reason, cache, health, now_iso,
                              merged, sources_failed, fallback_items=part_cached)
            for part in SUB_SOURCES.get(name, ()):
                if part not in pf.failed and f"{name}_{part}" not in DISABLED_SOURCES:
                    _source_health.record_success(health, f"{name}_{part}", now_iso)
            items.extend(merged)
            sources_ok.append(name)
            cache[name] = merged
            _source_health.record_success(health, name, now_iso)
        except concurrent.futures.TimeoutError:
            _use_fallback(name, f"{timeout}초 초과(응답 없음)",
                          cache, health, now_iso, items, sources_failed)
        except Exception as exc:  # noqa: BLE001 - 소스 단위 격리
            _use_fallback(name, str(exc), cache, health, now_iso, items, sources_failed)

    for name, fetch_all_fn, source_type in NEWS_SOURCES:
        if name in DISABLED_SOURCES:
            continue
        label = SOURCE_LABELS.get(name, name)
        timeout = SOURCE_TIMEOUT_OVERRIDES.get(name, SOURCE_TIMEOUT_SECONDS)
        print(f"[main] 수집 시도: {label}({name})")
        try:
            by_category = _fetch_with_timeout(fetch_all_fn, timeout=timeout)
            normalized = [
                normalize_news_item(raw, source_type=source_type)
                for raw_items in by_category.values()
                for raw in raw_items
            ]
            if normalized:
                items.extend(normalized)
                sources_ok.append(name)
                cache[name] = normalized
                _source_health.record_success(health, name, now_iso)
            else:
                # 전부 빈 결과 — naver_news는 자격증명 없으면 조용히 빈 dict를 준다(graceful degradation).
                _use_fallback(name, "결과 0건(자격증명 미설정 또는 응답 없음)",
                              cache, health, now_iso, items, sources_failed)
        except concurrent.futures.TimeoutError:
            _use_fallback(name, f"{timeout}초 초과(응답 없음)",
                          cache, health, now_iso, items, sources_failed)
        except Exception as exc:  # noqa: BLE001
            _use_fallback(name, str(exc), cache, health, now_iso, items, sources_failed)

    _source_health.save_cache(cache)
    _source_health.save_health(health)
    return items, sources_ok, sources_failed


def _log_stage(stage: str, items: list[dict], before: int | None = None) -> None:
    """ADDENDUM-5 §7: 단계별 카테고리별 건수 로그(과다 필터링 확인용).
    2026-10-08: `before`(직전 단계 건수)를 주면 이 단계에서 빠진 건수도 찍는다."""
    counts: dict[str, int] = {}
    for it in items:
        counts[it["category"]] = counts.get(it["category"], 0) + 1
    parts = ", ".join(f"{k} {v}" for k, v in counts.items())
    dropped = f", -{before - len(items)}건" if before is not None else ""
    print(f"  [필터] {stage}: 합계 {len(items)}건 ({parts}{dropped})")


def _record_excluded(excluded: list[dict]) -> None:
    """excluded_reason이 채워진 항목들을 _excluded_log에 기록(과다 필터링 검토용).
    apply_applicability_gate()와 2026-09-02 신규 필터 3종이 공유하는 헬퍼."""
    for it in excluded:
        _excluded_log.record(
            category=it.get("category", ""), title=it.get("title", ""),
            url=(it.get("urls") or {}).get("official") or (it.get("urls") or {}).get("news"),
            source=(it.get("source") or {}).get("name"),
            reason=it["excluded_reason"],
            note=(it.get("excluded_note")
                  or (f"→ 대표: {it['merged_into']}" if it.get("merged_into") else None)),
        )


def build_data_json(items: list[dict], prior_news_urls: dict[str, str] | None = None) -> dict:
    """수집된 raw item 리스트 → site/data.json 전체 구조(메타 제외 조립은 main()에서).

    필터 순서: ADDENDUM-6 §1(적용 대상 게이트, 전 계층) → 2026-09-10 비대상
    세목 제외 → 2026-10-01 기준 제정 절차·조직 자료 제외(전 계층) → dedupe(정확일치) → ADDENDUM-5 §5(유사기사 병합) → §1(규제성
    게이트) → ADDENDUM-7 §1(개별 기업 소식 제외) → 2026-09-15 논평성 기사
    제외 → 2026-09-02 지자체 건의·민원 제외 → 해외 전용 뉴스 제외 → ADDENDUM-5
    §3(홍보성 제외, ESG 개별기업 홍보 문구 포함) → 상한 적용.
    §1(적용 대상)을 맨 앞에 두는 건 §1-1 설계 그대로("카테고리 분류 직후,
    다른 모든 필터 이전")다. 2026-09-10 비대상 세목 제외도 같은 성격(카테고리
    분류 직후, 다른 필터 이전)이라 바로 다음 자리에 끼워 넣는다. ADDENDUM-5
    §1/§3을 §5 뒤로 옮긴 것은 2026-08-31 사용자 지시(SPEC-ADDENDUM-5.md §7
    원안은 §1→§3→...→§5 순서였음) — 그래야 §1/§3에 걸려 사라질 기사도 §5
    중복 병합의 후보에 먼저 포함된다. ADDENDUM-7 §1(개별 기업 소식)은 그 원안
    §5 처리순서(규제성 게이트 다음, 홍보성 제외 이전)대로 §1과 §3 사이에
    끼워 넣는다. 2026-09-02 신규 필터 2종(지자체 건의·해외 뉴스)과 2026-09-15
    논평성 기사 제외도 같은 자리(§1 이후, §3 이전)에 끼워 넣는다 — 개별 기업
    소식 제외와 같은 성격("규제 자체가 아니라 프레이밍 문제")이라 같은 처리
    단계가 맞다. 논평성 기사 제외는 개별 기업 소식 제외 바로 다음에 둔다 —
    이번에 놓친 사례("[시선] ... 빗썸, K-IFRS 전환·내부통제 정비")가 바로
    개별 기업 필터를 통과한 건이라, 그 필터의 사각지대를 곧바로 메우는
    안전망 자리가 맞다.

    2026-10-29: 블로그·커뮤니티 도메인 제외(언론 1년 상한 다음)와 자기 조직 내부 활동
    제외(자사 활동 다음)를 추가했다. 2026-10-30: 개별 제외 목록(`data/excluded_ids.yml`)을 맨 앞에. 개별 기업 소식·카테고리 상한·관련 보도 흡수까지
    모든 단계의 제외분을 EXCLUDED_LOG에 남긴다 — 이 함수에 들어온 항목은 최종 items
    아니면 로그 둘 중 하나에 반드시 있다(수집 단계 제외는 각 어댑터가 `collect:…`로 기록).
    """
    # 2026-10-30: 개별 제외 목록(data/excluded_ids.yml) — 규칙이 아니라 지정한 건이라 맨 앞.
    n = len(items)
    items, excluded = apply_excluded_ids_filter(items)
    _record_excluded(excluded)
    _log_stage("개별 제외 목록(id) 후", items, n)
    # 2026-12-11: 국회 관심 의안 카드는 아래 필터 체인을 타지 않는다 — 사람이 고른 의안이고,
    # 섞어 넣으면 관련 보도 흡수 등으로 기존 소스의 처리 결과가 바뀐다. 끝에서 그대로 붙인다.
    bill_items = [it for it in items if it.get("bill")]
    if bill_items:
        items = [it for it in items if not it.get("bill")]
        print(f"  [필터] 국회 관심 의안 {len(bill_items)}건은 필터 체인 밖에서 처리")
    n = len(items)
    items, excluded = apply_applicability_gate(items)  # ADDENDUM-6 §1, 전 계층
    _record_excluded(excluded)
    _log_stage("ADDENDUM-6 §1(적용 대상) 게이트 후", items, n)
    n = len(items)
    items, excluded = apply_non_target_tax_subject_filter(items)  # 2026-09-10
    _record_excluded(excluded)
    _log_stage("비대상 세목 제외 후", items, n)
    # 2026-11-20: 외국 세제 기사(베트남 부가세·UAE 법인세 등) — 비대상 세목과 같은 성격이라 바로 다음.
    n = len(items)
    items, excluded = apply_foreign_tax_filter(items)
    _record_excluded(excluded)
    _log_stage("외국 세제 기사 제외 후", items, n)
    # 2026-11-27: 당사 업종과 무관한 산업 전용 세제(전기차 생산세액공제 등) — 같은 성격이라 바로 다음.
    n = len(items)
    items, excluded = apply_other_industry_tax_filter(items)
    _record_excluded(excluded)
    _log_stage("타 산업 전용 세제 기사 제외 후", items, n)
    # 2026-12-04: 같은 성격을 제도명으로(국내생산세액공제 등) — 업종 규칙 바로 다음.
    n = len(items)
    items, excluded = apply_industry_tax_program_filter(items)
    _record_excluded(excluded)
    _log_stage("산업 전용 세제(제도명) 기사 제외 후", items, n)
    # 2026-10-01: 기준 제정 절차·조직(IFRS 재단 정관·Due Process·Trustees·의제 협의)은
    # 공식 L1 포함 전 계층에서 제외 — 적용 대상 게이트와 같은 성격이라 바로 다음 자리.
    n = len(items)
    items, excluded = apply_standard_setter_governance_filter(items)
    _record_excluded(excluded)
    _log_stage("기준 제정 절차·조직 자료 제외 후", items, n)
    # 2026-10-14: 언론(L3) 발행일 1년 상한 — §5 병합 전에 빼서 옛 기사가 대표로 뽑히지도 않게.
    n = len(items)
    items, excluded = apply_news_age_limit(items)
    _record_excluded(excluded)
    _log_stage("언론 발행일 1년 상한 후", items, n)
    # 2026-10-29: 블로그·커뮤니티 글 — 중복 병합 전에 빼서 대표로 뽑히지도 않게.
    n = len(items)
    items, excluded = apply_blog_community_filter(items)
    _record_excluded(excluded)
    _log_stage("블로그·커뮤니티 도메인 제외 후", items, n)
    # 2026-10-08: §5·§1에서 빠진 항목도 EXCLUDED_LOG에 남긴다 — 로그가 없어서 10/1~10/8
    # 뉴스 54건이 §5→§1 사이에서 전부 빠지는 동안 8일간 몰랐다.
    n = len(items)
    deduped = dedupe(items)
    kept_ids = {id(it) for it in deduped}
    _record_excluded([dict(it, excluded_reason="excluded:duplicate_exact")
                      for it in items if id(it) not in kept_ids])
    _log_stage("§5 정확 일치 중복 제거 후", deduped, n)
    # 2026-10-14: 공식 문서의 변형본(Clean 버전·전문·요약본)은 같은 문서명+같은 개정일이면 하나만.
    n = len(deduped)
    deduped, excluded = dedupe_doc_variants(deduped)
    _record_excluded(excluded)
    _log_stage("같은 문서 변형본(Clean·전문·요약본) 병합 후", deduped, n)
    n = len(deduped)
    deduped, excluded = dedupe_similar_news_with_excluded(deduped)  # ADDENDUM-5 §5: L3 유사 기사 병합
    _record_excluded(excluded)
    _log_stage("§5 유사 기사 병합 후", deduped, n)
    n = len(deduped)
    deduped, excluded = apply_regulatory_gate(deduped)  # ADDENDUM-5 §1
    _record_excluded(excluded)
    _log_stage("§1 규제성 게이트 후", deduped, n)
    n = len(deduped)
    deduped, excluded = apply_company_event_filter_with_excluded(deduped)  # ADDENDUM-7 §1
    _record_excluded(excluded)
    _log_stage("ADDENDUM-7 §1(개별 기업 소식) 제외 후", deduped, n)
    # 2026-10-14: 기업이 주체인 자사 활동 소식("한난, 경영진 내부회계 교육 시행" 등).
    n = len(deduped)
    deduped, excluded = apply_company_self_activity_filter(deduped)
    _record_excluded(excluded)
    _log_stage("기업 주체 자사 활동 소식 제외 후", deduped, n)
    # 2026-10-29: 주체와 무관하게 자기 조직 내부 교육·연수("장수군 회계교육에 직원 100여 명 참여").
    n = len(deduped)
    deduped, excluded = apply_internal_activity_filter(deduped)
    _record_excluded(excluded)
    _log_stage("자기 조직 내부 활동 제외 후", deduped, n)
    n = len(deduped)
    deduped, excluded = apply_opinion_piece_filter(deduped)  # 2026-09-15
    _record_excluded(excluded)
    _log_stage("논평성 기사([시선]/[칼럼]/[기고]/[사설]) 제외 후", deduped, n)
    # 2026-11-05: 독자 대상 도서·교육 상품·행사 안내 — 논평 말머리와 같은 "기사 성격" 판정이라 바로 다음.
    n = len(deduped)
    deduped, excluded = apply_reader_content_filter(deduped)
    _record_excluded(excluded)
    _log_stage("독자 대상 도서·교육·행사 안내 제외 후", deduped, n)
    n = len(deduped)
    deduped, excluded = apply_local_gov_petition_filter(deduped)  # 2026-09-02
    _record_excluded(excluded)
    _log_stage("지자체 주체 뉴스 제외 후", deduped, n)
    n = len(deduped)
    deduped, excluded = apply_foreign_news_filter(deduped)  # 2026-09-02
    _record_excluded(excluded)
    _log_stage("해외 전용 뉴스 제외 후", deduped, n)
    n = len(deduped)
    deduped, excluded = apply_corporate_pr_filter(deduped)  # ADDENDUM-5 §3
    _record_excluded(excluded)
    _log_stage("§3 홍보성 제외 후", deduped, n)
    # 2026-12-21: 기관 내부 조직·인력 소식(정원 증원·위원회 확대·N국 체제) — #16 바로 뒤.
    n = len(deduped)
    deduped, excluded = apply_org_staffing_filter(deduped)
    _record_excluded(excluded)
    _log_stage("기관 조직·인력 소식 제외 후", deduped, n)
    n = len(deduped)
    capped, excluded = apply_category_caps_with_excluded(deduped)
    _record_excluded(excluded)
    _log_stage("카테고리 상한 적용 후", capped, n)
    # ADDENDUM-4 §4: 공식(L1/L2) 항목에 관련 L3 기사를 연결하고, 그렇게 붙은 L3는
    # 피드 중복 노출을 막기 위해 여기서 제외한다(layer 필드가 남아있는 동안 처리 —
    # finalize_item()이 layer를 지우므로 그 전에 해야 함).
    n = len(capped)
    capped, excluded = attach_related_news_with_excluded(capped)
    _record_excluded(excluded)
    _log_stage("공식 항목 관련 보도로 흡수 후", capped, n)
    # 2026-10-14: 상설 기준 문서(오래된 모범규준·적용지침·FAQ·가이드라인)는 is_static —
    # 메일 신규·"최근 정책동향"에서 빠진다. 새로 게시된 개정은 일정 기간 신규로 둔다.
    mark_standing_documents(capped)

    finalized = []
    for it in capped:
        s = summarize(it)  # `_body`가 있으면 여기서 활용(finalize_item이 지우기 전에 먼저 호출)
        it["summary"], it["impact"] = s["summary"], s["impact"]
        it["ai_generated"] = s["ai_generated"]  # ADDENDUM-8 §5-1: 카드에 "(AI 생성)" 라벨 표시용
        finalized.append(finalize_item(it))
    # 2026-12-11: 국회 의안 카드 — 요약은 어댑터가 만든 진행 경과 그대로(요약 캐시·규칙 요약을 거치지 않음).
    for it in bill_items:
        out = finalize_item(it)
        out["ai_generated"] = False
        out["bill"] = it["bill"]   # ITEM_FIELDS 밖 — 의안 카드에만 붙는다(기존 항목 모양은 그대로)
        finalized.append(out)

    # 2026-09-08: 위 필터를 전부 통과해 실제로 살아남은 항목만 대상으로 구글
    # 뉴스 리다이렉트 링크(news.google.com/rss/articles/...)를 실제 원문 URL로
    # 디코딩한다(파이프라인 초입에서 하면 나중에 걸러질 항목까지 구글에
    # 요청을 보내게 됨). 2026-11-05: 실패하면 전날 data.json의 원문 URL(`prior_news_urls`)을
    # 재사용하고, 그것도 없으면 뺀다 — 구글 링크는 누르면 차단 페이지가 뜬다(11/3 10건).
    unresolved = google_news.resolve_finalized_urls(finalized, prior_news_urls)
    if unresolved:
        drop = {id(it) for it in unresolved}
        _record_excluded([dict(it, excluded_reason="excluded:google_url_unresolved")
                          for it in unresolved])
        n = len(finalized)
        finalized = [it for it in finalized if id(it) not in drop]
        _log_stage("구글 원문 URL 복원 실패 제외 후", finalized, n)

    # 2027-01-02: 요약·영향 칸만 스키마에 어긋난 항목은 그 칸만 비운다(한 건 때문에 전체가 멈추지 않게).
    # 일정 설명이 impact를 가져다 쓰므로 build_schedules()보다 먼저 한다.
    blanked = blank_invalid_text(finalized)
    for b in blanked:
        print(f"  ⚠ 스키마에 안 맞아 {b['field']} 칸을 비움: {b['title']!r} (id {b['id']}) — {b['reason']}")

    schedules = build_schedules(finalized)

    counts_by_category = {c: 0 for c in CATEGORIES}
    for it in finalized:
        counts_by_category[it["category"]] = counts_by_category.get(it["category"], 0) + 1

    categories = [
        {"key": key, "label": c["label"], "color": c["color"], "team": c["team"]}
        for key, c in CATEGORIES.items()
    ]

    # 2026-09-02: "현행 기준" 탭용 — 새로 크롤링하지 않고 위 finalized(최종
    # 확정 아이템)에서 바로 뽑는다(sources/current_standards.py 참고).
    current_standards = build_current_standards(finalized)

    return {
        "categories": categories,
        "items": finalized,
        "schedules": schedules,
        "current_standards": current_standards,
        "_counts_by_category": counts_by_category,  # main()에서 meta 조립용, 최종 출력엔 안 들어감
        "_blanked_fields": blanked,  # 위와 같음 — meta.blanked_fields로 옮긴다
    }


def _load_previous_data(path: str = DATA_JSON_PATH) -> dict | None:
    """2026-11-05: 덮어쓰기 전의 site/data.json(전날 결과). 없거나 깨졌으면 None."""
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def stamp_first_seen(items: list[dict], today: str, path: str = _first_seen.PATH) -> None:
    """2026-10-29: 최종 items의 처음 수집일을 `data/first_seen.json`에 반영하고 각 항목에
    `first_seen_at`을 채운다(최근 정책동향이 공식 자료를 max(발행일, 처음 수집일)로 고름).
    소스 실패로 전일 캐시를 쓴 항목도 id가 같아 처음 수집일이 유지된다."""
    store = _first_seen.load(path)
    today_date = datetime.strptime(today, "%Y-%m-%d").date()
    policy_briefing.link_first_seen(store, items, today_date)  # 2026-12-29: 옛 id의 처음 수집일을 잇는다
    if not store:
        # 파일이 없거나 깨졌으면 전부 "오늘 처음 본 것"이 돼 최근 정책동향이 옛 자료로 찬다 —
        # 처음 수집일을 모르는 걸로 보고 발행일로 시작한다(초기값 채울 때와 같은 원칙).
        print(f"  ⚠ {path} 없음/읽기 실패 — 처음 수집일을 발행일로 초기화")
        for it in items:
            store[it["id"]] = {"first": (it.get("published_at") or today)[:10], "last": today}
    # 2026-12-29: 금감원 보조 분류로 살린 자료는 게시일을 처음 수집일로 둔다 — 안 그러면 몇 달 전 자료가
    # 규칙을 넣은 날 "오늘 처음 본 것"으로 최근 정책동향에 올라온다.
    for it in items:
        if it["id"] not in store and fss.is_aux_item(it):
            store[it["id"]] = {"first": (it.get("published_at") or today)[:10], "last": today}
    _first_seen.update(store, [it["id"] for it in items], today)
    for it in items:
        it["first_seen_at"] = _first_seen.first_of(store, it["id"])
    _first_seen.save(_first_seen.prune(store, today_date), path)


def main() -> None:
    # 2026-09-02: Windows 콘솔(cp949 등)에서 "✓"/"—" 같은 유니코드 기호를
    # print()하면 UnicodeEncodeError로 죽는 문제 방지(실측 확인 — 로컬에서
    # 이 필터 작업을 검증하려고 직접 돌리다 발견). GitHub Actions(Ubuntu,
    # UTF-8 기본)엔 영향 없음 — reconfigure는 이미 UTF-8이면 사실상 no-op.
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:  # noqa: BLE001 - 콘솔 재설정 실패해도 수집 자체는 계속
        pass
    print("=== Policy Watch 수집 시작 ===")
    _gap_log.clear()  # 이 프로세스 실행 동안 모인 gap만 반영(재실행 시 누적 방지)
    _excluded_log.clear()  # ADDENDUM-6 §1: 이번 실행에서 제외된 항목만 반영
    raw_items, sources_ok, sources_failed = collect_all()
    print(f"  원본 수집: {len(raw_items)}건 (성공 소스 {len(sources_ok)}개, 실패 {len(sources_failed)}개)")

    built = build_data_json(raw_items, google_news.prior_news_urls(_load_previous_data()))  # 내부에서 google_news.resolve_finalized_urls() 호출
    counts_by_category = built.pop("_counts_by_category")
    blanked_fields = built.pop("_blanked_fields")
    stamp_first_seen(built["items"], _now_kst_iso()[:10])
    # 2026-09-08: build_data_json()이 방금 채운 모듈 전역 통계를 읽어온다 —
    # collect_all()처럼 반환값 시그니처를 바꾸면 기존 테스트가 깨지므로 피한다.
    google_decode_stats = google_news.get_decode_stats()

    data = {
        "meta": {
            "schema_version": SCHEMA_VERSION,
            "generated_at": _now_kst_iso(),
            "window_days": COLLECT_WINDOW_DAYS,
            "total_items": len(built["items"]),
            "counts_by_category": counts_by_category,
            "sources_ok": sources_ok,
            "sources_failed": sources_failed,
            "google_decode_stats": google_decode_stats,
            "blanked_fields": blanked_fields,
        },
        **built,
    }

    errors = validate_schema(data)
    if errors:
        print(f"  ⚠ 스키마 검증 실패 {len(errors)}건:")
        for e in errors[:20]:
            print(f"    - {e}")
    else:
        print("  ✓ 스키마 검증 통과")

    os.makedirs(os.path.dirname(DATA_JSON_PATH) or ".", exist_ok=True)
    with open(DATA_JSON_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print(f"  총 {len(built['items'])}건 → {DATA_JSON_PATH} 저장 완료")
    print(f"  카테고리별: {counts_by_category}")
    print(f"  일정: {len(built['schedules'])}건")

    _gap_log.flush()
    gap_count = len(_gap_log.gaps())
    if gap_count:
        print(f"  ⚠ 시행일 수동 검토 필요: {gap_count}건 → docs/EFFECTIVE_DATE_GAPS.md")

    _excluded_log.flush()
    excluded_count = len(_excluded_log.excluded())
    if excluded_count:
        print(f"  ⚠ 필터 제외: {excluded_count}건 → docs/EXCLUDED_LOG.md (과다 필터링 여부 검토 필요)")

    if errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
