# -*- coding: utf-8 -*-
"""sources/_utils.py 단위 테스트 (SPEC.md §8 Phase 1 완료 조건)."""
from datetime import date

import pytest

from sources._utils import (
    build_google_query,
    google_news_rss_url,
    build_naver_queries,
    naver_news_api_url,
    match_loose,
    keyword_score,
    matched_keywords,
    classify,
    is_noise,
    is_admin_noise,
    is_noise_l3,
    trust_of,
    recency_score,
    final_score,
    make_id,
    make_id_exact,
    dedupe,
    compute_stage,
    normalize_news_item,
    finalize_item,
    ITEM_FIELDS,
    extract_title_revision_date,
    is_discussion_material,
    title_similarity,
    clean_title_for_compare,
    extract_subject,
    _core_keywords,
    dedupe_similar_news,
    dedupe_similar_news_with_excluded,
    apply_regulatory_gate,
    extract_core_phrase,
    attach_related_news,
    has_regulatory_signal,
    pass_tax_filter,
    is_org_staffing_news,
    apply_org_staffing_filter,
    is_corporate_pr,
    is_applicable,
    apply_applicability_gate,
    is_company_event,
    apply_company_event_filter,
    is_event_announcement,
    is_foreign_standard,
    is_local_gov_petition,
    local_gov_lead_subject,
    apply_local_gov_petition_filter,
    is_foreign_news_only,
    apply_foreign_news_filter,
    apply_corporate_pr_filter,
    is_non_target_tax_subject,
    apply_non_target_tax_subject_filter,
    is_opinion_piece,
    apply_opinion_piece_filter,
)
from sources._config import (CATEGORIES, NOISE_KEYWORDS, ADMIN_NOISE_KEYWORDS,
                             REGULATORY_SIGNALS, APPLICABILITY, COMPANY_EVENTS,
                             FOREIGN_STANDARD_BODIES, LOCAL_GOV_NAMES,
                             FOREIGN_NEWS_SIGNALS, NON_TARGET_TAX_SUBJECTS,
                             OPINION_PREFIX_KEYWORDS,
                             SIMILARITY_THRESHOLD)


# ── 쿼리 생성 ────────────────────────────────────────────────────────────
class TestBuildGoogleQuery:
    def test_contains_required_and_combine_groups(self):
        q = build_google_query("tax", days=30)
        assert q.startswith("(")
        assert " AND (" in q
        assert "세법" in q
        assert "개정안" in q

    def test_multiword_keywords_are_quoted(self):
        q = build_google_query("tax", days=30)
        assert '"시행령 개정"' in q

    def test_noise_keywords_excluded_with_minus(self):
        q = build_google_query("kifrs")
        for n in NOISE_KEYWORDS:
            token = f'"{n}"' if " " in n else n
            assert f"-{token}" in q

    def test_when_window_present(self):
        assert "when:7d" in build_google_query("esg", days=7)
        assert "when:30d" in build_google_query("esg", days=30)

    def test_all_categories_buildable(self):
        for cat in CATEGORIES:
            q = build_google_query(cat)
            assert q  # 빈 문자열 아님

    def test_google_news_rss_url_is_encoded(self):
        url = google_news_rss_url("tax", days=30)
        assert url.startswith("https://news.google.com/rss/search?q=")
        assert " " not in url  # quote_plus로 인코딩됨
        assert "hl=ko&gl=KR" in url


class TestBuildNaverQueries:
    def test_returns_simple_query_list_no_boolean_syntax(self):
        for cat in CATEGORIES:
            queries = build_naver_queries(cat)
            assert queries == CATEGORIES[cat]["naver_queries"]
            for q in queries:
                # 네이버 API는 AND/OR/괄호 불리언을 지원하지 않으므로 포함 금지
                assert "AND" not in q
                assert "OR" not in q
                assert "(" not in q

    def test_naver_news_api_url_shape(self):
        url = naver_news_api_url("법인세법 개정")
        assert url.startswith("https://openapi.naver.com/v1/search/news.json?")
        assert "query=" in url
        assert "sort=date" in url


# ── 분류 / 키워드 매칭 ──────────────────────────────────────────────────
class TestClassifyAndMatching:
    def test_match_loose_true_on_required_keyword(self):
        assert match_loose("법인세법 시행령 개정안 입법예고", "tax") is True

    def test_match_loose_false_without_required_keyword(self):
        assert match_loose("삼성전자 신제품 출시", "tax") is False

    def test_keyword_score_counts_required_and_combine(self):
        # required 1개(세법) + combine 1개(개정안) = 20 + 10 = 30
        score = keyword_score("세법 개정안 발표", "tax")
        assert score == 30

    def test_keyword_score_capped_at_100(self):
        text = " ".join(CATEGORIES["tax"]["required"] + CATEGORIES["tax"]["combine"])
        assert keyword_score(text, "tax") == 100

    def test_matched_keywords_lists_hits(self):
        # ADDENDUM-6 §2-3: tax의 required에서 "국세청"(기관명)을 뺐으므로
        # "유권해석"으로 교체(2026-08-31).
        hits = matched_keywords("세법 개정안 유권해석 발표", "tax")
        assert "세법" in hits
        assert "유권해석" in hits
        assert "개정안" in hits

    def test_classify_picks_highest_scoring_category(self):
        # ESG 관련 텍스트는 esg 카테고리로 분류돼야 함
        assert classify("ISSB 지속가능경영 공시기준 로드맵 발표") == "esg"

    def test_classify_returns_none_when_no_match(self):
        assert classify("오늘의 날씨는 맑음입니다") is None

    def test_classify_disambiguates_by_score(self):
        # tax 필수 2개("세법"·"세제개편")+combine 1개("법인세법")=50
        # vs kifrs 필수 1개("K-IFRS")=20. ADDENDUM-6 §2-3: tax의 required에서
        # "국세청"(기관명)을 뺐으므로 "세제개편"으로 교체(2026-08-31). "회계기준원"은
        # §2에서 kifrs required_weak에 추가된 "회계"/"회계기준"과 부분일치가 겹쳐
        # 점수가 예상보다 높아져("개정안"도 kifrs combine "개정"과 겹침) 겹치지 않는
        # "K-IFRS"·"법인세법"으로 교체했다.
        text = "세법 세제개편 법인세법 발표, K-IFRS 참고자료"
        assert classify(text) == "tax"


# ── 노이즈 필터 ──────────────────────────────────────────────────────────
class TestIsNoise:
    def test_noise_keyword_detected_for_default_tier(self):
        assert is_noise("이 종목 테마주 급등", tier=5) is True

    def test_clean_text_not_noise(self):
        assert is_noise("법인세법 시행령 개정안 입법예고", tier=5) is False

    def test_tier1_official_source_exempted_from_noise_filter(self):
        # tier 1(공식기관)은 "주가" 등이 들어가도 걸러지지 않아야 함
        assert is_noise("금융위원회 보도자료: 주가 관련 공시 의무화", tier=1) is False

    def test_all_noise_keywords_individually_detected(self):
        for kw in NOISE_KEYWORDS:
            assert is_noise(f"오늘 {kw} 소식", tier=5) is True


# ── 신뢰도 ───────────────────────────────────────────────────────────────
class TestTrustOf:
    def test_tier1_official_domain(self):
        tier, score, name = trust_of("https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=1")
        assert (tier, score, name) == (1, 100, "국가법령정보센터")

    def test_tier1_without_www(self):
        tier, score, name = trust_of("https://fsc.go.kr/no010101/12345")
        assert (tier, score, name) == (1, 100, "금융위원회")

    def test_tier2_media_domain(self):
        tier, score, name = trust_of("https://www.taxtimes.co.kr/news/article/1")
        assert (tier, score, name) == (2, 80, "한국세정신문")

    def test_tier3_big4_domain(self):
        tier, score, name = trust_of("https://home.kpmg.com/kr/ko/home.html")
        assert tier == 3 and score == 70

    def test_subdomain_matches_registered_domain(self):
        tier, score, name = trust_of("https://news.hankyung.com/article/2026")
        assert (tier, score, name) == (4, 50, "한국경제")

    def test_unknown_domain_falls_back_to_default_tier(self):
        tier, score, name = trust_of("https://random-blog.example.com/post/1")
        assert tier == 5 and score == 20

    def test_empty_url_returns_default(self):
        tier, score, name = trust_of("")
        assert tier == 5 and score == 20

    def test_scheme_less_bare_domain_is_parsed(self):
        # 구글 뉴스 RSS의 <source url="..."> 힌트가 스킴 없이 올 수 있음
        tier, score, name = trust_of("moef.go.kr")
        assert (tier, score, name) == (1, 100, "재정경제부")

    def test_exact_subdomain_override_beats_parent_suffix(self):
        # 2026-09-01 실측 버그: "news.kicpa.or.kr"(CPA뉴스 칼럼이 실리는 포털)이
        # tier1 "kicpa.or.kr"(한국공인회계사회 공식 사이트)의 suffix 규칙에 걸려
        # 공식 자료로 오분류됐다. TRUST_TIERS에 등록된 정확 일치(exact match)가
        # 상위 tier의 suffix 규칙보다 우선해야 한다.
        tier, score, name = trust_of("https://news.kicpa.or.kr/news/article/1")
        assert (tier, score, name) == (2, 80, "CPA뉴스")

    def test_parent_domain_still_tier1(self):
        # 위 오버라이드가 kicpa.or.kr 본 도메인 자체(공식 사이트)의 tier1
        # 분류에는 영향을 주지 않아야 한다.
        tier, score, name = trust_of("https://kicpa.or.kr/notice/1")
        assert (tier, score, name) == (1, 100, "한국공인회계사회")


# ── 최신성 / 최종 점수 ──────────────────────────────────────────────────
class TestScoring:
    def test_recency_score_today_is_100(self):
        today = date(2026, 8, 7)
        assert recency_score(today, today=today) == 100

    def test_recency_score_decays_6_per_day(self):
        today = date(2026, 8, 7)
        published = date(2026, 8, 6)
        assert recency_score(published, today=today) == 94

    def test_recency_score_floored_at_0(self):
        today = date(2026, 8, 7)
        published = date(2025, 1, 1)
        assert recency_score(published, today=today) == 0

    def test_final_score_formula(self):
        # trust*0.55 + kw*0.30 + rec*0.15
        assert final_score(100, 60, 100) == round(100 * 0.55 + 60 * 0.30 + 100 * 0.15, 2)
        assert final_score(100, 60, 100) == 88.0


# ── 중복 제거 ────────────────────────────────────────────────────────────
class TestDedupe:
    def test_make_id_strips_tracking_params_and_fragment(self):
        # 2026-11-20: 쿼리를 통째로 지우던 것을 추적 파라미터만 버리게 바꿨다
        # (tests/test_make_id.py 참고). 프래그먼트·추적 파라미터만 있으면 경로와 같은 id.
        a = make_id("https://law.go.kr/path?utm_source=naver&fbclid=x#frag")
        b = make_id("https://law.go.kr/path")
        assert a == b

    def test_make_id_is_case_insensitive_and_trims(self):
        a = make_id("  HTTPS://LAW.GO.KR/PATH  ")
        b = make_id("https://law.go.kr/path")
        assert a == b

    def test_make_id_exact_keeps_query_string(self):
        # law.go.kr?lsiSeq=처럼 쿼리 자체가 식별자인 URL은 make_id()로 뭉개진다 —
        # make_id_exact()는 그러지 않아야 한다(실측 버그: law_api.py 18건 → 1건으로 뭉개짐).
        a = make_id_exact("https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=1")
        b = make_id_exact("https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=2")
        assert a != b

    def test_make_id_exact_is_case_insensitive_and_trims(self):
        a = make_id_exact("  HTTPS://LAW.GO.KR/PATH?X=1  ")
        b = make_id_exact("https://law.go.kr/path?x=1")
        assert a == b

    def test_dedupe_removes_exact_id_duplicates_keeps_higher_score(self):
        items = [
            {"id": "dup1", "title": "법인세법 개정", "final_score": 50.0},
            {"id": "dup1", "title": "법인세법 개정(중복)", "final_score": 90.0},
        ]
        out = dedupe(items)
        assert len(out) == 1
        assert out[0]["final_score"] == 90.0

    def test_dedupe_removes_same_title_duplicates_across_sources(self):
        # 공백만 다르고 정규화하면 완전히 동일한 제목 → 중복 제거 대상
        items = [
            {"id": "a1", "title": "법인세법 시행령 일부개정령안 입법예고", "final_score": 70.0},
            {"id": "b2", "title": "법인세법  시행령 일부개정령안  입법예고", "final_score": 85.0},
        ]
        out = dedupe(items)
        assert len(out) == 1
        assert out[0]["id"] == "b2"

    def test_dedupe_keeps_titles_that_differ_even_slightly(self):
        # 제목 전체 비교이므로 뒷부분만 달라도 서로 다른 항목으로 유지
        items = [
            {"id": "a1", "title": "법인세법 시행령 일부개정령안 입법예고 상세내용", "final_score": 70.0},
            {"id": "b2", "title": "법인세법 시행령 일부개정령안 입법예고 다른출처", "final_score": 85.0},
        ]
        out = dedupe(items)
        assert len(out) == 2

    def test_dedupe_keeps_distinct_items_sorted_by_score_desc(self):
        items = [
            {"id": "low", "title": "ESG 공시기준 발표", "final_score": 40.0},
            {"id": "high", "title": "내부회계관리제도 개편", "final_score": 90.0},
        ]
        out = dedupe(items)
        assert [it["id"] for it in out] == ["high", "low"]

    def test_dedupe_empty_input(self):
        assert dedupe([]) == []


# ── stage 판정 (ADDENDUM-2 §2-2) ────────────────────────────────────────────
class TestComputeStage:
    @pytest.mark.parametrize("doc_type,expected", [
        ("공개초안", "의견수렴"),
        ("검토의견", "의견수렴"),
        ("제·개정", "확정"),
        ("적용지침", "확정"),
        ("모범규준", "확정"),
        ("감사·검토기준", "확정"),
        ("FAQ", "참고"),
        ("해설·교육자료", "참고"),
        ("기사", "참고"),
    ])
    def test_doc_type_maps_to_expected_stage(self, doc_type, expected):
        assert compute_stage(doc_type) == expected

    def test_never_returns_시행예정_or_시행중(self):
        # ADDENDUM-2 §2-2: data.json에는 "확정"까지만 저장, 나머지는 프론트가 계산
        for doc_type in ("제·개정", "적용지침", "공개초안", "FAQ", "기사"):
            assert compute_stage(doc_type) not in ("시행예정", "시행중")


# ── 뉴스(L3) raw item 정규화 ─────────────────────────────────────────────────
class TestNormalizeNewsItem:
    def _raw(self, **overrides):
        base = {
            "id": "newsid1",
            "category": "tax",
            "title": "법인세법 개정안 국회 통과",
            "url": "https://example.com/a",
            "published": date(2026, 8, 20),
            "source_name": "한국경제",
            "source_domain": "hankyung.com",
            "trust_tier": 4,
            "trust_score": 50,
            "keyword_score": 30,
            "matched_keywords": ["법인세법"],
            "is_noise": False,
        }
        base.update(overrides)
        return base

    def test_produces_nested_source_dict(self):
        out = normalize_news_item(self._raw())
        assert out["source"] == {"name": "한국경제", "domain": "hankyung.com", "tier": 4, "type": "news"}

    def test_urls_news_populated_official_null(self):
        out = normalize_news_item(self._raw())
        assert out["urls"] == {"news": "https://example.com/a", "official": None}

    def test_published_at_is_iso_string(self):
        out = normalize_news_item(self._raw())
        assert out["published_at"] == "2026-08-20"

    def test_published_none_when_missing(self):
        out = normalize_news_item(self._raw(published=None))
        assert out["published_at"] is None

    def test_effective_date_always_none(self):
        assert normalize_news_item(self._raw())["effective_date"] is None

    def test_layer_is_l3(self):
        assert normalize_news_item(self._raw())["layer"] == "L3"

    def test_final_score_is_computed(self):
        out = normalize_news_item(self._raw())
        assert isinstance(out["final_score"], float)
        assert out["final_score"] > 0

    def test_law_meta_and_attachments_null(self):
        out = normalize_news_item(self._raw())
        assert out["law_meta"] is None
        assert out["attachments"] is None


# ── 최종 스키마 필드 화이트리스트 ────────────────────────────────────────────
class TestFinalizeItem:
    def _item(self, **overrides):
        base = {
            "id": "x1", "category": "tax", "doc_type": "제·개정", "title": "제목",
            "summary": [], "impact": None, "published_at": "2026-08-20",
            "collected_at": "2026-08-26T10:00:00+09:00", "effective_date": None,
            "source": {"name": "국세청", "domain": "nts.go.kr", "tier": 1, "type": "official"},
            "trust_score": 100, "keyword_score": 0, "final_score": 55.0,
            "matched_keywords": [], "urls": {"news": None, "official": None},
            "law_meta": None, "attachments": None,
            "layer": "L1", "is_noise": False, "_body": "내부용 스크래치 필드",
        }
        base.update(overrides)
        return base

    def test_strips_internal_fields(self):
        out = finalize_item(self._item())
        assert "layer" not in out
        assert "is_noise" not in out
        assert "_body" not in out

    def test_keeps_only_whitelisted_fields(self):
        out = finalize_item(self._item())
        assert set(out.keys()) == set(ITEM_FIELDS)

    def test_computes_stage_field(self):
        out = finalize_item(self._item(doc_type="공개초안"))
        assert out["stage"] == "의견수렴"

    def test_hidden_reason(self):
        # 2026-10-20: 메일 신규·화면 기본 조회 공통 제외 사유. 논의자료는 사유가 아니다.
        assert finalize_item(self._item())["hidden_reason"] is None
        assert finalize_item(self._item(is_static=True))["hidden_reason"] == "static"
        assert finalize_item(self._item(title="IASB 공개초안 발표"))["hidden_reason"] == "foreign"
        assert finalize_item(self._item(is_meeting_schedule=True))["hidden_reason"] == "meeting"
        assert finalize_item(self._item(title="제1118호 정착지원 TF 논의 내용(6차)"))["hidden_reason"] is None

    def test_meeting_with_draft_standard_in_title_is_not_hidden(self):
        # 2026-11-13 사용자 지시: 제목에 제정안·개정안·공개초안이 있으면 회의 예정이어도 노출.
        for title in ("2026년 제11회 회계기준위원회(K-IFRS 제1119호 제정안 ‘공공에 대한 회계책임이 없는 종속기업: 공시’ 등)",
                      "2026년 제9회 회계기준위원회(K-IFRS 제1016호 개정안 ‘토지 공시지가 공시’ 등)",
                      "2026년 제9회 지속가능성기준위원회(IFRS 재단 정관 개정 공개초안에 대한 검토 등)"):
            assert finalize_item(self._item(title=title, is_meeting_schedule=True))["hidden_reason"] is None
        # 사용자가 보지 않기로 한 건 — 계속 숨김
        for title in ("2026년 제7회 지속가능성기준위원회(ISSB 7월 주요 논의내용 및 회의결과 보고 등)",
                      "2026년 제8회 지속가능성기준위원회(ISSB 9월 주요 논의내용 및 회의결과 보고 등)"):
            assert finalize_item(self._item(title=title, is_meeting_schedule=True))["hidden_reason"] == "meeting"

    def test_published_at_falls_back_to_collected_at_date(self):
        out = finalize_item(self._item(published_at=None))
        assert out["published_at"] == "2026-08-26"

    def test_published_at_kept_when_present(self):
        out = finalize_item(self._item(published_at="2025-01-01"))
        assert out["published_at"] == "2025-01-01"

    # ── KSSB 자발적용 → esg_roadmap.yml 시행일 채움 (2026-09-02 사용자 지시) ──
    # 실제 파일 내용에 값을 결합하지 않도록 로드맵을 직접 읽어 기대값을 만든다
    # (나중에 esg_roadmap.yml의 날짜가 바뀌어도 이 테스트는 안 깨진다).
    def test_kssb_voluntary_gets_roadmap_effective_date(self):
        from sources._esg_roadmap import load as load_roadmap
        expected_date = load_roadmap()["milestones"][0]["date"]
        out = finalize_item(self._item(doc_type="자발적용", effective_date=None))
        assert out["effective_date"] == expected_date
        assert out["is_roadmap_estimate"] is True

    def test_kssb_voluntary_does_not_override_existing_effective_date(self):
        # 이미 진짜 시행일이 있으면(향후 다른 소스가 채울 수도 있음) 로드맵으로
        # 덮어쓰지 않고, is_roadmap_estimate도 false로 둔다(그건 확정 시행일이므로).
        out = finalize_item(self._item(doc_type="자발적용", effective_date="2027-06-01"))
        assert out["effective_date"] == "2027-06-01"
        assert out["is_roadmap_estimate"] is False

    def test_non_voluntary_doc_type_unaffected_by_roadmap(self):
        out = finalize_item(self._item(doc_type="제·개정", effective_date=None))
        assert out["effective_date"] is None
        assert out["is_roadmap_estimate"] is False

    # ── 사업연도 기준 근사 시행일 (2026-09-02 사용자 지시) ────────────────────
    # _FISCAL_YEAR_EFFECTIVE_DATES는 특정 id를 직접 키로 쓰는 수동 매핑이라
    # 그 id 중 하나를 그대로 써서 검증한다.
    def test_fiscal_year_mapped_id_gets_effective_date_and_note(self):
        out = finalize_item(self._item(id="9204a2cb8d4f8a52", effective_date=None))
        assert out["effective_date"] == "2024-01-01"
        assert out["effective_date_note"] == "적용: 2024.1.1 이후 개시 사업연도부터"

    def test_fiscal_year_mapping_does_not_override_existing_effective_date(self):
        out = finalize_item(self._item(id="9204a2cb8d4f8a52", effective_date="2025-03-01"))
        assert out["effective_date"] == "2025-03-01"
        assert out["effective_date_note"] is None

    def test_unmapped_id_gets_no_note(self):
        out = finalize_item(self._item(id="some-other-id", effective_date=None))
        assert out["effective_date_note"] is None


# ── 조직 운영성 공지 제외 (ADDENDUM-4 §1) ────────────────────────────────────
class TestIsAdminNoise:
    def test_hr_notice_excluded(self):
        assert is_admin_noise("금융위원회 인사보도(과장급 전보)") is True

    def test_maintenance_notice_excluded(self):
        assert is_admin_noise("본인 인증 서비스 일시 점검 안내") is True

    def test_real_meeting_result_passes(self):
        assert is_admin_noise("회계기준위원회 제12차 회의 결과") is False

    def test_industry_forum_passes(self):
        assert is_admin_noise("ESG 공시 관련 업계 간담회 결과 발표") is False

    def test_all_keywords_individually_detected(self):
        for kw in ADMIN_NOISE_KEYWORDS:
            assert is_admin_noise(f"{kw} 관련 공지") is True

    def test_committee_appointment_excluded(self):
        # 2026-09-01 사용자 지시: 위촉 소식은 제도 변경이 아닌 인사 소식.
        assert is_admin_noise("회계기준원, 지속가능성기준 자문위원 10명 위촉") is True

    def test_noise_l3_applies_admin_noise_even_for_tier1(self):
        # tier==1(L1 공식기관)은 NOISE_KEYWORDS는 면제지만 admin noise는 아니다.
        assert is_noise_l3("금융위원회 인사보도(과장급 전보)", tier=1, category="kifrs") is True


# ── 제목에서 개정·제정일 추출 (ADDENDUM-4 §2-1) ──────────────────────────────
class TestExtractTitleRevisionDate:
    def test_4digit_year_with_periods(self):
        assert extract_title_revision_date("내부회계관리제도 모범규준 전문(2021.10.1. 개정)") == "2021-10-01"

    def test_2digit_year_with_quote(self):
        assert extract_title_revision_date("평가·보고 가이드라인('24.12.23 개정)") == "2024-12-23"

    def test_4digit_year_with_spaces(self):
        assert extract_title_revision_date("설계·운영 모범규준(2023. 6. 30. 제정)") == "2023-06-30"

    def test_clean_ver_without_keyword(self):
        assert extract_title_revision_date("Clean ver.('24.12.23)") == "2024-12-23"

    def test_year_month_without_day_defaults_to_1st(self):
        # 2026-08-28 실사용 확인: 일자 없는 "(2012.12)" 형태를 놓쳐 오늘 날짜로 새면서
        # 최근 90일 필터를 통과하는 버그가 있었다.
        assert extract_title_revision_date("내부회계관리제도 모범규준(2012.12)") == "2012-12-01"

    def test_year_month_single_digit_month(self):
        assert extract_title_revision_date("新내부회계관리제도 모범규준(2018.6)") == "2018-06-01"

    def test_no_date_returns_none(self):
        assert extract_title_revision_date("내부회계관리제도 평가 가이드라인") is None


# ── 유사 기사 중복 제거 (ADDENDUM-4 §3) ──────────────────────────────────────
class TestTitleSimilarity:
    def test_near_duplicate_headlines_are_similar(self):
        a = "남부발전, 내부통제 고도화 '앞장'…6대 중점관리 분야 분과위 가동"
        b = "남부발전, 내부통제 고도화 위한 '6대 중점관리 분야' 분과위 가동"
        assert title_similarity(a, b) >= 0.65

    def test_different_topics_not_similar(self):
        a = "법인세법 시행령 개정안 입법예고 — 접대비 한도"
        b = "법인세법 시행령 개정안 입법예고 — 감가상각 특례"
        assert title_similarity(a, b) < 0.65

    def test_empty_strings_zero_similarity(self):
        assert title_similarity("", "아무거나") == 0.0


class TestDedupeSimilarNews:
    def _news(self, id_, title, score, published_at="2026-08-20", category="icfr", trust_score=0):
        return {
            "id": id_, "category": category, "title": title, "final_score": score,
            "trust_score": trust_score,
            "published_at": published_at, "source": {"name": id_}, "layer": "L3",
        }

    def test_merges_near_duplicate_l3_within_category_and_window(self):
        items = [
            self._news("a", "남부발전, 내부통제 고도화 '앞장'…6대 중점관리 분야 분과위 가동", 80.0),
            self._news("b", "남부발전, 내부통제 고도화 위한 '6대 중점관리 분야' 분과위 가동", 60.0),
        ]
        out = dedupe_similar_news(items)
        assert len(out) == 1
        assert out[0]["id"] == "a"  # final_score가 높은 쪽이 남는다
        assert out[0]["duplicate_count"] == 1
        assert "b" in out[0]["duplicate_sources"]

    def test_does_not_merge_across_categories(self):
        items = [
            self._news("a", "동일한 제목의 기사입니다", 80.0, category="icfr"),
            self._news("b", "동일한 제목의 기사입니다", 60.0, category="esg"),
        ]
        out = dedupe_similar_news(items)
        assert len(out) == 2

    def test_condition_a_merges_regardless_of_day_gap(self):
        # ADDENDUM-5 §5-3 조건(a)는 유사도만 보고 날짜는 안 본다 — 20일 떨어져
        # 있어도 유사도(0.55 이상)만 넘으면 병합된다(조건 (b)와 다른 점).
        items = [
            self._news("a", "남부발전, 내부통제 고도화 '앞장'…6대 중점관리 분야 분과위 가동", 80.0, published_at="2026-08-01"),
            self._news("b", "남부발전, 내부통제 고도화 위한 '6대 중점관리 분야' 분과위 가동", 60.0, published_at="2026-08-20"),
        ]
        out = dedupe_similar_news(items)
        assert len(out) == 1

    def test_condition_b_requires_day_window_for_moderate_similarity(self):
        # 같은 주체 + 유사도 0.375(0.35~0.55 사이, 조건 a는 미달) → 조건(b) 적용,
        # 3일보다 멀면 안 묶인다.
        items = [
            self._news("a", "남부발전, 알파베타 감마델타 입실론", 80.0, published_at="2026-08-01"),
            self._news("b", "남부발전, 알파베타 감마델타 제타에타 세타요타 카파람다 뮤뉴크시", 60.0, published_at="2026-08-20"),
        ]
        out = dedupe_similar_news(items)
        assert len(out) == 2

    def test_condition_b_merges_within_day_window_for_moderate_similarity(self):
        items = [
            self._news("a", "남부발전, 알파베타 감마델타 입실론", 80.0, published_at="2026-08-18"),
            self._news("b", "남부발전, 알파베타 감마델타 제타에타 세타요타 카파람다 뮤뉴크시", 60.0, published_at="2026-08-20"),
        ]
        out = dedupe_similar_news(items)
        assert len(out) == 1

    def test_no_subject_and_moderate_similarity_does_not_merge(self):
        # 주체가 없으면 조건(b) 자체가 적용 안 됨 — ESG 로드맵 예시(ADDENDUM-5 §5-4).
        items = [
            self._news("a", "ESG 공시 로드맵 연기", 80.0, category="esg"),
            self._news("b", "ESG 공시 의무화 로드맵 핵심쟁점 6가지", 60.0, category="esg"),
        ]
        out = dedupe_similar_news(items)
        assert len(out) == 2

    def test_media_suffix_stripped_before_comparison(self):
        items = [
            self._news("a", "남부발전, 내부통제 고도화 위한 분과위 가동 - 스트레이트뉴스", 80.0),
            self._news("b", "남부발전, 내부통제 고도화 위한 분과위 가동 - 에너지플랫폼뉴스", 60.0),
        ]
        out = dedupe_similar_news(items)
        assert len(out) == 1

    def test_over_merge_guard_different_content_with_dash_suffix_shape(self):
        # ADDENDUM-5 §5-4: "법인세법 시행령 개정안 — 접대비 한도" 류는 매체명이 아닌
        # 실제 내용 차이인데, 원안 정규식(공백 허용)대로면 "접대비 한도"/"감가상각
        # 특례"가 매체명처럼 잘려나가 오탐 병합된다 — 그러면 안 된다.
        items = [
            self._news("a", "법인세법 시행령 개정안 — 접대비 한도", 80.0, category="tax"),
            self._news("b", "법인세법 시행령 개정안 — 감가상각 특례", 60.0, category="tax"),
        ]
        out = dedupe_similar_news(items)
        assert len(out) == 2

    def test_l1_l2_items_untouched(self):
        items = [
            {"id": "l1a", "category": "tax", "title": "법인세법 개정", "final_score": 90.0,
             "published_at": "2026-08-20", "source": {"name": "국세청"}, "layer": "L1"},
        ]
        out = dedupe_similar_news(items)
        assert out == items

    def test_local_gov_subject_merges_below_normal_subject_threshold(self):
        # 2026-09-02 사용자 지시 — 실측: 두 기사 모두 주체는 "송파구"로 정확히
        # 일치하지만 어절 유사도가 0.25로 일반 SUBJECT_SIMILARITY_THRESHOLD(0.35)
        # 에 못 미친다. 기초자치단체 주체는 LOCAL_GOV_SUBJECT_SIMILARITY_
        # THRESHOLD(0.20)를 적용해 병합돼야 한다.
        items = [
            self._news("gukjenews", "송파구, 신축주택 재산세 급증 막는다…지방세법 시행령 개정 건의",
                       80.0, category="tax", published_at="2026-08-24"),
            self._news("jeonmae", "송파구, 신축주택 과세표준 상한 적용 건의",
                       60.0, category="tax", published_at="2026-08-24"),
        ]
        out = dedupe_similar_news(items)
        assert len(out) == 1
        assert out[0]["duplicate_count"] == 1

    def test_non_local_gov_subject_still_uses_normal_threshold(self):
        # 위 완화가 "주체 일치 + 낮은 유사도"를 전부 다 묶어버리는 건 아니어야
        # 한다 — 위 송파구 예시와 같은 구조(같은 어절 집합, 주체만 교체)를
        # 기업 주체(남부발전)로 바꿔 유사도 0.25를 유지한 채로 확인: 기업
        # 주체는 기존 임계값(0.35) 그대로라 병합되면 안 된다.
        items = [
            self._news("a", "남부발전, 신축주택 재산세 급증 막는다…지방세법 시행령 개정 건의",
                       80.0, category="tax", published_at="2026-08-24"),
            self._news("b", "남부발전, 신축주택 과세표준 상한 적용 건의",
                       60.0, category="tax", published_at="2026-08-24"),
        ]
        out = dedupe_similar_news(items)
        assert len(out) == 2  # 유사도 0.25 < 0.35 + 기업 주체라 병합 안 됨(기존 동작 유지)

    def test_higher_trust_source_survives_even_with_lower_final_score(self):
        # 2026-09-02 사용자 지시 — "신뢰도 높은 매체를 우선". trust_score가 높으면
        # final_score가 더 낮아도 대표로 남아야 한다(기존엔 final_score만 봄).
        items = [
            self._news("low_trust_high_score", "동일한 제목의 기사입니다", 90.0, trust_score=20),
            self._news("high_trust_low_score", "동일한 제목의 기사입니다", 50.0, trust_score=80),
        ]
        out = dedupe_similar_news(items)
        assert len(out) == 1
        assert out[0]["id"] == "high_trust_low_score"

    # ── 조건 (c): 핵심 키워드 교집합 (2026-09-14 사용자 지시) ────────────
    # 실측 사례 재현 — "부가세법 개정 전 포인트 결제액 과세" 대법원 판결을
    # 세 매체가 각각 다른 리드 문장으로 보도. "주체, ..." 형태가 아니라
    # extract_subject()가 못 잡고(조건 b 불가), 리드 문장 차이가 커서 전체
    # 어절 유사도도 0.55 미만(조건 a 불가) — 조건 (c)가 있어야만 묶인다.
    def test_condition_c_merges_nationwide_ruling_across_differing_leads(self):
        items = [
            self._news("edaily", "포인트 결제도 부가가치세 과세 대상…대법원, 법 개정 전 건도 정당 판단",
                       70.0, category="tax", published_at="2026-09-11", trust_score=50),
            self._news("hankyung", "대법원 \"포인트 결제, 부가가치세 과세해야\"…세법 개정 전 거래도 해당",
                       80.0, category="tax", published_at="2026-09-11", trust_score=60),
            self._news("ytn", "부가가치세 논란 종지부…대법원 \"포인트 결제 과세 정당\", 개정 전 거래 첫 판단",
                       60.0, category="tax", published_at="2026-09-12", trust_score=90),
        ]
        # 사전 확인: 조건 (a)/(b)는 이 조합에서 실제로 실패한다(조건 c 없이는 안 묶임).
        assert title_similarity(items[0]["title"], items[1]["title"]) < SIMILARITY_THRESHOLD
        assert extract_subject(items[0]["title"]) is None

        out = dedupe_similar_news(items)
        assert len(out) == 1
        assert out[0]["id"] == "ytn"  # trust_score가 가장 높은 매체가 대표로 남는다
        assert out[0]["duplicate_count"] == 2
        assert set(out[0]["duplicate_sources"]) == {"edaily", "hankyung", "ytn"}

    def test_condition_c_does_not_merge_across_day_window(self):
        items = [
            self._news("edaily", "포인트 결제도 부가가치세 과세 대상…대법원, 법 개정 전 건도 정당 판단",
                       70.0, category="tax", published_at="2026-09-01"),
            self._news("hankyung", "대법원 \"포인트 결제, 부가가치세 과세해야\"…세법 개정 전 거래도 해당",
                       80.0, category="tax", published_at="2026-09-20"),
        ]
        out = dedupe_similar_news(items)
        assert len(out) == 2

    def test_condition_c_topic_word_overlap_alone_does_not_merge(self):
        # HEADLINE_STOPWORDS가 "ESG"/"공시"/"로드맵"을 빼주지 않으면 카테고리
        # 전체를 관통하는 토픽어만 겹쳐도 서로 다른 사안이 묶여버린다(실측:
        # esg 카테고리 안에서 이런 헤드라인 10여 건이 전부 다른 사안).
        items = [
            self._news("a", "ESG 공시 로드맵 연기", 80.0, category="esg"),
            self._news("b", "ESG 공시 의무화 로드맵 핵심쟁점 6가지", 60.0, category="esg"),
        ]
        out = dedupe_similar_news(items)
        assert len(out) == 2

    def test_condition_c_generic_regulatory_words_alone_do_not_merge(self):
        # 시행령/개정안처럼 세법 뉴스 제목에 흔한 범용어만 겹치면 안 묶여야
        # 한다(over_merge_guard 시나리오를 조건 c 관점에서도 그대로 지켜야 함).
        items = [
            self._news("a", "법인세법 시행령 개정안 — 접대비 한도", 80.0, category="tax"),
            self._news("b", "법인세법 시행령 개정안 — 감가상각 특례", 60.0, category="tax"),
        ]
        out = dedupe_similar_news(items)
        assert len(out) == 2

    # 2026-10-08: 묶음 안에 §1 통과 기사가 있으면 신뢰도·점수보다 그쪽을 대표로.
    def test_representative_prefers_regulatory_signal_over_trust(self):
        # 실측(10/7): 신뢰도 높은 중앙신문(신호 없음)이 대표가 돼 §1에서 탈락하면서
        # 신호 단어("의결")가 있는 연합뉴스까지 묶음째 사라졌다.
        items = [
            self._news("joongang", "금융위, 회계처리 기준 위반 금양에 76억3300만원 과징금", 90.0,
                       category="kifrs", trust_score=50, published_at="2026-10-07"),
            self._news("yonhap", "금융위, '회계기준 위반' 금양에 76억3천만원 과징금 의결", 60.0,
                       category="kifrs", trust_score=40, published_at="2026-10-07"),
        ]
        out = dedupe_similar_news(items)
        assert len(out) == 1
        assert out[0]["id"] == "yonhap"
        assert out[0]["duplicate_count"] == 1
        assert out[0]["duplicate_sources"] == ["yonhap", "joongang"]

    def test_representative_unchanged_when_anchor_passes_gate(self):
        items = [
            self._news("a", "법인세법 시행령 개정안 입법예고 — 접대비 한도", 80.0, category="tax", trust_score=50),
            self._news("b", "법인세법 시행령 개정안 입법예고 — 접대비 한도 상향", 60.0, category="tax", trust_score=40),
        ]
        out = dedupe_similar_news(items)
        assert [it["id"] for it in out] == ["a"]

    def test_representative_unchanged_when_nobody_passes_gate(self):
        items = [
            self._news("a", "남부발전, 내부통제 고도화 '앞장'…6대 중점관리 분야 분과위 가동", 80.0, trust_score=50),
            self._news("b", "남부발전, 내부통제 고도화 위한 '6대 중점관리 분야' 분과위 가동", 90.0, trust_score=40),
        ]
        out = dedupe_similar_news(items)
        assert [it["id"] for it in out] == ["a"]

    def test_with_excluded_returns_merged_items_with_representative(self):
        items = [
            self._news("joongang", "금융위, 회계처리 기준 위반 금양에 76억3300만원 과징금", 90.0,
                       category="kifrs", trust_score=50, published_at="2026-10-07"),
            self._news("yonhap", "금융위, '회계기준 위반' 금양에 76억3천만원 과징금 의결", 60.0,
                       category="kifrs", trust_score=40, published_at="2026-10-07"),
        ]
        kept, merged = dedupe_similar_news_with_excluded(items)
        assert [it["id"] for it in kept] == ["yonhap"]
        assert [it["id"] for it in merged] == ["joongang"]
        assert merged[0]["excluded_reason"] == "excluded:similar_news_merged"
        assert merged[0]["merged_into"] == items[1]["title"]
        assert "excluded_reason" not in items[0]  # 원본은 건드리지 않는다


class TestApplyRegulatoryGate:
    def _news(self, id_, title, tier=5):
        return {"id": id_, "category": "tax", "title": title, "layer": "L3",
                "source": {"name": id_, "tier": tier}}

    def test_returns_kept_and_excluded_with_reason(self):
        items = [
            self._news("a", "추미애 지사 제안 지방세제 개편, 6개 개정안 순차 발의"),
            self._news("b", "상장사 재무제표 비적정 53곳…전년比 소폭 감소"),
            self._news("c", "상장사 재무제표 비적정 53곳", tier=1),  # tier1 면제
        ]
        kept, excluded = apply_regulatory_gate(items)
        assert [it["id"] for it in kept] == ["a", "c"]
        assert [it["id"] for it in excluded] == ["b"]
        assert excluded[0]["excluded_reason"] == "excluded:no_regulatory_signal"


class TestCoreKeywords:
    def test_strips_stopwords_and_short_tokens(self):
        kw = _core_keywords("ESG 공시 로드맵 연기")
        assert kw == {"연기"}

    def test_keeps_specific_legal_and_institution_terms(self):
        kw = _core_keywords("대법원 \"포인트 결제, 부가가치세 과세해야\"…세법 개정 전 거래도 해당")
        assert {"대법원", "포인트", "부가가치세", "과세해야"} <= kw
        assert "개정" not in kw


# ── 공식-뉴스 연결 (ADDENDUM-4 §4) ───────────────────────────────────────────
class TestAttachRelatedNews:
    def _official(self, title="지속가능성 공시기준 제2호 공개초안 발표", published_at="2026-08-20", category="esg"):
        return {
            "id": "off1", "category": category, "title": title, "final_score": 90.0,
            "published_at": published_at, "source": {"name": "금융위원회"},
            "urls": {"news": None, "official": "https://fsc.go.kr/x"}, "layer": "L1",
        }

    def _news(self, id_, title, published_at="2026-08-20", category="esg", score=60.0):
        return {
            "id": id_, "category": category, "title": title, "final_score": score,
            "published_at": published_at, "source": {"name": "임팩트온"},
            "urls": {"news": f"https://impacton.net/{id_}", "official": None}, "layer": "L3",
        }

    def test_links_matching_news_and_removes_it_from_feed(self):
        off = self._official()
        news = self._news("n1", "지속가능성 공시기준 제2호 공개초안 관련 해설")
        out = attach_related_news([off, news])
        assert [it["id"] for it in out] == ["off1"]  # n1은 피드에서 빠짐
        assert len(off["related_news"]) == 1
        assert off["related_news"][0]["title"] == news["title"]
        assert off["related_news"][0]["source"] == "임팩트온"

    def test_unrelated_news_not_linked_and_stays_in_feed(self):
        off = self._official()
        news = self._news("n2", "전혀 관련 없는 다른 주제의 기사")
        out = attach_related_news([off, news])
        assert off["related_news"] == []
        assert "n2" in [it["id"] for it in out]

    def test_max_3_related_news_sorted_by_final_score(self):
        off = self._official()
        candidates = [self._news(f"n{i}", "지속가능성 공시기준 제2호 공개초안 후속보도", score=float(i))
                      for i in range(1, 6)]
        attach_related_news([off] + candidates)
        assert len(off["related_news"]) == 3
        assert off["related_news"][0]["title"] == candidates[-1]["title"]  # score 5.0이 최상위

    def test_different_category_not_linked(self):
        off = self._official(category="esg")
        news = self._news("n3", "지속가능성 공시기준 제2호 공개초안 후속", category="tax")
        attach_related_news([off, news])
        assert off["related_news"] == []

    def test_outside_day_window_not_linked(self):
        off = self._official(published_at="2026-08-20")
        news = self._news("n4", "지속가능성 공시기준 제2호 공개초안 관련", published_at="2026-07-01")
        attach_related_news([off, news])
        assert off["related_news"] == []


class TestExtractCorePhrase:
    def test_strips_org_name_and_keeps_leading_words(self):
        phrase = extract_core_phrase("금융위원회 지속가능성 공시기준 제2호 공개초안 발표")
        assert phrase == "지속가능성 공시기준 제2호 공개초안"

    def test_too_short_returns_none(self):
        assert extract_core_phrase("금융위원회 발표") is None


# ── required_strong/required_weak 문맥 게이팅 (SPEC-ADDENDUM-5.md §4) ───────
class TestRequiredStrongWeakGating:
    # icfr: "내부통제"는 회계 문맥(weak_context) 없이는 통과 못 함(§4-3)
    def test_icfr_weak_keyword_without_context_fails(self):
        assert match_loose("타에브의 바시즈 사령관 복귀, 모즈타바의 내부 통제 강화 포석", "icfr") is False

    def test_icfr_weak_keyword_without_context_fails_corporate_pr_case(self):
        assert match_loose("남부발전, 내부통제 고도화 위한 분과위 가동", "icfr") is False

    def test_icfr_weak_keyword_with_context_passes(self):
        assert match_loose("금융지주 내부통제 강화…감사위원회 역할 확대", "icfr") is True

    def test_icfr_strong_keyword_passes_without_context(self):
        assert match_loose("내부회계관리제도 평가·보고 지침 개정", "icfr") is True

    def test_icfr_classify_drops_military_article_entirely(self):
        # §4 효과: 이 카테고리뿐 아니라 classify() 전체에서 걸리는 카테고리가 없어야 한다.
        assert classify("타에브의 바시즈 사령관 복귀, 모즈타바의 내부 통제 강화 포석") is None

    # kifrs: "금융위원회"/"금융감독원"도 동일 원칙(§4-4)
    def test_kifrs_weak_keyword_without_context_fails(self):
        assert match_loose("금융위원회, 부동산 PF 대책 발표", "kifrs") is False

    def test_kifrs_weak_keyword_with_context_passes(self):
        assert match_loose("금융위원회 재무제표 공시 관련 지침 개정", "kifrs") is True

    def test_kifrs_strong_keyword_passes_without_context(self):
        assert match_loose("K-IFRS 제1116호 리스 기준 개정", "kifrs") is True

    def test_keyword_score_uses_combined_strong_and_weak_list(self):
        # required_strong 1개("회계기준원") 히트 → hit_req=1 → 최소 20점 이상.
        score = keyword_score("회계기준원 참고자료", "kifrs")
        assert score >= 20

    def test_matched_keywords_includes_strong_hits(self):
        hits = matched_keywords("내부회계관리제도 평가 지침", "icfr")
        assert "내부회계관리제도" in hits

    def test_google_query_still_buildable_for_split_categories(self):
        for cat in ("kifrs", "icfr"):
            q = build_google_query(cat)
            assert q.startswith("(") and " AND (" in q


# ── 기관명 키워드 제거 (SPEC-ADDENDUM-6.md §2) ────────────────────────────────
# §0-1 실측 오탐 3건 + §8 테스트 필수 케이스. "금융위원회"/"금융감독원"을 kifrs
# 매칭 키워드에서 완전히 제거하고 내용 키워드(§2-2)로 대체한 효과를 검증한다.
class TestInstitutionNameRemoved:
    def test_financial_regulation_by_fsc_not_classified_as_kifrs(self):
        # §0-1 실측 오탐 1: 대부업법은 금융업 규제이지 회계기준이 아니다.
        assert classify("금융위, 대부업법 개정해 신협도 부실채권 전담기관 허용") != "kifrs"

    def test_supervisory_regulation_not_classified_as_kifrs(self):
        # §0-1 실측 오탐 2: "감독규정"은 weak_context 시절 "회계"류와 우연히
        # 안 겹쳤을 뿐 회계기준 개정이 아니다.
        assert classify("신협자산관리회사, 대부채권 양도…금융위 감독규정 개정 예고") != "kifrs"

    def test_capital_market_policy_not_classified_as_kifrs(self):
        # §0-1 실측 오탐 3: 저PBR 공표제도는 자본시장 정책이지 회계기준이 아니다.
        assert classify('금융위 "저PBR기업 공표제도 세부기준(안)" 의견수렴') != "kifrs"

    def test_fsc_accounting_regulation_still_classified_as_kifrs(self):
        # §8 통과 예시: 기관명 없이도 "외부감사"·"회계" 내용 키워드로 잡혀야 한다.
        assert classify("금융위, 외부감사 및 회계 등에 관한 규정 개정") == "kifrs"

    def test_law_reform_still_classified_as_tax(self):
        # §8 통과 예시: tax에서 "국세청"을 빼도 세법 자체 키워드로는 정상 분류돼야 한다.
        assert classify("법인세법 시행령 개정안 입법예고") == "tax"


# ── 기관 홍보·외교 활동 제외 (SPEC-ADDENDUM-6.md §3) ─────────────────────────
class TestPromotionalActivityAdminNoise:
    def test_tax_administration_export_pr_is_admin_noise(self):
        # §0-1/§8 실측 오탐: 규제 변경이 아니라 기관의 대외 활동 홍보.
        assert is_admin_noise("글로벌최저한세, 한국 국세청의 선진 세정경험 수출") is True

    def test_core_tax_terms_not_removed(self):
        # §3-2 주의사항: "국제조세"·"조세조약"·"글로벌최저한세" 자체는 실무
        # 관련성이 높으므로 제거하지 않는다 — 홍보 표현이 없으면 admin_noise가
        # 아니어야 한다.
        for term in ("국제조세", "조세조약", "글로벌최저한세"):
            assert is_admin_noise(f"{term} 관련 개정안 발표") is False

    def test_all_new_keywords_individually_detected(self):
        new_keywords = ["세정경험", "경험 수출", "우수사례 공유", "국제협력",
                        "기술협력", "초청 연수", "방한", "방문단", "업무협약 체결",
                        "양해각서", "공동선언", "국제기구 진출", "수상", "표창"]
        for kw in new_keywords:
            assert is_admin_noise(f"{kw} 관련 소식") is True


# ── 적용 대상 판정 게이트 (SPEC-ADDENDUM-6.md §1) ────────────────────────────
class TestIsApplicable:
    def test_financial_regulation_excluded(self):
        ok, reason = is_applicable("금융위, 대부업법 개정해 신협도 부실채권 전담기관 허용")
        assert ok is False
        assert reason == "excluded:financial"

    def test_supervisory_regulation_excluded(self):
        ok, reason = is_applicable("신협자산관리회사, 대부채권 양도…금융위 감독규정 개정 예고")
        assert ok is False
        assert reason == "excluded:financial"

    def test_nonprofit_excluded(self):
        ok, reason = is_applicable("사회복지법인 전문인력 확보 절실…법인세법 시행령 개정 선행돼야")
        assert ok is False
        assert reason == "excluded:nonprofit"

    # 2026-09-10 사용자 지시 — 종교단체 전용 제외.
    def test_religious_entity_real_example_excluded(self):
        ok, reason = is_applicable(
            "한교총, 상증법 및 법인세법 시행령 재개정 및 법적용에 관한 공청회 개최"
        )
        assert ok is False
        assert reason == "excluded:religious"

    def test_foreign_jurisdiction_excluded(self):
        ok, reason = is_applicable("EFRAG, 비EU 기업 대상 ESRS-40a 공개초안")
        assert ok is False
        assert reason == "excluded:foreign"

    def test_foreign_jurisdiction_with_domestic_context_passes(self):
        # §8 통과 예시: 해외 관할이라도 국내 도입 맥락이 함께 있으면 예외.
        ok, reason = is_applicable("EU CSRD 국내 도입 영향…금융위 검토 착수")
        assert ok is True
        assert reason is None

    def test_tax_law_reform_passes(self):
        ok, reason = is_applicable("법인세법 시행령 개정안 입법예고")
        assert ok is True
        assert reason is None

    def test_kssb_disclosure_standard_passes(self):
        ok, reason = is_applicable("KSSB, 지속가능성 공시기준 제2호 공개초안")
        assert ok is True
        assert reason is None

    def test_all_excluded_entity_keywords_individually_detected(self):
        for scope, kws in APPLICABILITY["excluded_entities"].items():
            for kw in kws:
                ok, reason = is_applicable(f"{kw} 관련 개정 소식")
                assert ok is False, f"{kw}가 통과됨(scope={scope})"
                assert reason == f"excluded:{scope}"

    def test_all_foreign_jurisdiction_keywords_individually_detected(self):
        for kw in APPLICABILITY["foreign_jurisdiction"]:
            ok, reason = is_applicable(f"{kw} 관련 공개초안 발표")
            assert ok is False, f"{kw}가 통과됨"
            assert reason == "excluded:foreign"

    def test_apply_applicability_gate_splits_kept_and_excluded(self):
        items = [
            {"category": "kifrs", "title": "K-IFRS 제1118호 기준서 개정"},
            {"category": "kifrs", "title": "신협, 대부채권 양도 감독규정 개정"},
        ]
        kept, excluded = apply_applicability_gate(items)
        assert [it["title"] for it in kept] == ["K-IFRS 제1118호 기준서 개정"]
        assert len(excluded) == 1
        assert excluded[0]["excluded_reason"] == "excluded:financial"

    # ── 업종 특화 감리·회계 제외 (SPEC-ADDENDUM-7.md §2) ────────────────────
    def test_public_apartment_audit_excluded(self):
        ok, reason = is_applicable("한국공인회계사회, 2025년 공동주택 감리 지적사례 공개")
        assert ok is False
        assert reason == "excluded:industry_specific"

    def test_all_industry_specific_keywords_individually_detected(self):
        for kw in APPLICABILITY["excluded_entities"]["industry_specific"]:
            ok, reason = is_applicable(f"{kw} 관련 개정 소식")
            assert ok is False, f"{kw}가 통과됨"
            assert reason == "excluded:industry_specific"

    def test_labor_union_not_excluded_by_industry_specific(self):
        # §2-2 주의: "조합" 단독은 목록에 없어 "노동조합"/"조합원"은 안 걸려야 한다.
        ok, reason = is_applicable("노동조합 임금교섭 타결, 조합원 총회 개최")
        assert ok is True
        assert reason is None

    # ── K-IFRS 업종 특화 기준서 제외 (2026-09-02 사용자 지시) ──────────────────
    def test_insurance_standard_1117_excluded(self):
        ok, reason = is_applicable("2025년 제1117호 보험계약")
        assert ok is False
        assert reason == "excluded:industry_specific"

    def test_insurance_standard_1104_excluded(self):
        ok, reason = is_applicable("2017년 제1104호 '보험계약'과 제1109호 '금융상품'의 동시 적용")
        assert ok is False
        assert reason == "excluded:industry_specific"

    def test_construction_arrangement_2115_excluded(self):
        ok, reason = is_applicable(
            "2015년 건설계약 공시 (제1011호 건설계약, 제2115호 부동산건설약정)"
        )
        assert ok is False
        assert reason == "excluded:industry_specific"

    def test_interest_rate_benchmark_reform_not_excluded_despite_mentioning_1104(self):
        # 실측 오탐 방지: "이자율지표 개혁" 항목은 제1104호(보험계약)를 여러
        # 개정 대상 기준서 중 하나로만 나열할 뿐, 내용은 금리지표 개혁(모든
        # 업종의 변동금리 금융상품·헤지회계에 영향)이라 제외하면 안 된다.
        ok, reason = is_applicable(
            "2020년 이자율지표 개혁 - 2단계 (제1039호 금융상품: 인식과측정, "
            "제1104호 보험계약, 제1107호 금융상품: 공시, 제1109호 금융상품, 제1116호 리스)"
        )
        assert ok is True
        assert reason is None

    def test_agriculture_annual_improvements_not_excluded(self):
        # 농림어업(제1041호)은 애매해서(종자 사업 관련 가능성) 목록에 안 넣었다
        # — 이 회귀 테스트가 그 결정을 고정한다.
        ok, reason = is_applicable(
            "2020년 한국채택국제회계기준 2018-2020 연차개선 (제1041호 농림어업, "
            "제1101호 한국채택국제회계기준의 최초채택, 제1109호 금융상품, 제1116호 리스)"
        )
        assert ok is True
        assert reason is None

    # ── "일반기업회계기준" + K-IFRS 동반 공표 예외 (2026-12-21 사용자 지시) ─────
    # 제목은 source_cache.json/EXCLUDED_LOG 이력의 실제 제목 그대로.
    @pytest.mark.parametrize("title", [
        "한국채택국제회계기준과 일반기업회계기준 개정 공표",
        "한국회계기준원, 한국채택국제회계기준 및 일반기업회계기준 개정 - 조세플러스",
        "일반기업회계기준 및 한국채택국제회계기준 제•개정(금융위, 증선위) - Crowe",
        "회계기준원, 국제·일반기업회계기준 개정…내년부터 시행 - 팝콘뉴스",
        "회계기준원, 국제·일반기업회계기준 개정…내년부터 시행",
    ])
    def test_kgaap_with_kifrs_in_title_passes(self, title):
        assert is_applicable(title) == (True, None)

    @pytest.mark.parametrize("title", [
        # 경계 사례: 내용 자체가 일반기업회계기준 — "연결재무제표"는 신호가 아니다.
        "2026년 제10회 회계기준위원회(일반기업회계기준 개정안 – 제4장 연결재무제표 등)",
        "소상공인 카드매출 세액공제 1년 연장",
        "윤영석, 부가세 간이과세 기준 2억원 상향 추진",
        # 개인사업자: 이력에 실제 제외 제목이 없어 대표 문구로 대신한다.
        "개인사업자 부가세 확정신고 기한 안내",
    ])
    def test_smb_only_still_excluded(self, title):
        assert is_applicable(title) == (False, "excluded:smb_only")

    def test_kgaap_exception_reads_title_only(self):
        body = "한국채택국제회계기준 적용 기업과의 차이도 함께 설명했다."
        assert is_applicable("소상공인 부가세 간이과세", body) == (False, "excluded:smb_only")
        assert is_applicable("일반기업회계기준 개정", body) == (False, "excluded:smb_only")

    def test_kgaap_exception_still_checks_other_smb_keywords(self):
        ok, reason = is_applicable("한국채택국제회계기준·일반기업회계기준 소상공인 설명회")
        assert (ok, reason) == (False, "excluded:smb_only")


# ── 규제성 게이트 신호어 5개 추가 + 어절 안 오탐 차단, 세목 "지방세" 제거 (2026-12-21) ──
class TestRegulatorySignals20261221:
    @pytest.mark.parametrize("title", [
        "기업 보유 토지 '공시지가' 재무제표에 공개…올해 말부터 적용",
        "국회 본회의 통과한 게임 세액공제",
        "ESG 공시, 10조이상 코스피 상장사 내후년부터 사업보고서 의무",
        "연결내부회계관리제도, 2029년부터 자산 5천억 이상 상장사로 확대",
        "전기차 세액공제 신설·종부세 공제 14억원…세제개편안 재경위 통과",
        # 앞말이 두 글자 이상인 진짜 합성어는 통과(이력 실제 제목)
        "용인시 건의,철도건설용역 \"영세율\" 적용개정안 국회재경위통과 - 광역행정신문",
    ])
    def test_new_signals_pass(self, title):
        assert has_regulatory_signal(title) is True

    @pytest.mark.parametrize("title", [
        # 실측 오탐: 신호어 앞에 한 글자만 붙고 그 앞이 어절 경계(인적|용역, 소통|과, 전통|과)
        "인적용역 사업소득 원천징수세율 2%로 인하",
        "인적용역 원천징수율 1월부터 2.2%로 낮아진다",
        "소통과 상생·협력으로  건전한 공무원 노사문화 확산",
        "인천세무사회, ‘2026년 회직자 워크숍’성료...소통과 화합의 장 마련",
        "한국전통문화대학교, 전통회화전공 기획전시 「Memory: 전통과 오늘이 만나는 자리」 개최",
    ])
    def test_embedded_false_hits_blocked(self, title):
        assert has_regulatory_signal(title) is False

    def test_existing_signal_still_counts_next_to_blocked_word(self):
        # 차단은 새 신호어에만 걸린다 — 같은 제목의 기존 신호("인하"는 신호 아님, "개정"은 신호)는 그대로.
        assert has_regulatory_signal("인적용역 사업소득 원천징수세율 개정") is True

    def test_gyeonggi_local_tax_series_still_excluded(self):
        # "개정안"(기존 신호)으로 #9는 통과하지만 세목 필터에서 빠진다.
        t = "추미애 지사 제안 지방세제 개편, 6개 개정안 순차 발의"
        assert pass_tax_filter(category="tax", layer="L3", text=t) is False
        t = "경기도 지방세제 개편 6개 법안 발의"
        assert pass_tax_filter(category="tax", layer="L3", text=t) is False
        assert has_regulatory_signal(t) is False

    @pytest.mark.parametrize("title", [
        "지방세법 일부개정법률안 입법예고",
        "지방세법 시행령 일부개정령안 입법예고",
        "공장 재산세 감면 연장…지방세특례제한법 개정",
        "취득세 중과 완화 검토",
        "지방소득세 신고 기한 안내",
    ])
    def test_local_tax_specific_titles_still_pass_tax_filter(self, title):
        assert pass_tax_filter(category="tax", layer="L3", text=title) is True


# ── 개별 기업 소식 제외 (SPEC-ADDENDUM-7.md §1) ──────────────────────────────
class TestIsCompanyEvent:
    def test_ipo_denial_excluded(self):
        assert is_company_event('두나무 "美 상장 확정 아냐…회계기준 전환도 사실무근"') is True

    def test_market_panic_headline_excluded(self):
        assert is_company_event("삼전닉스에 몰려 '재무제표' 발표가 두려운 기업들…흑자도산 공포") is True

    def test_manufacturing_accounting_context_passes_despite_company_event_keyword(self):
        # §1-2 제조업 회계 예외: "인수"가 있어도 재고자산 문맥이면 통과.
        assert is_company_event("A사, 재고자산 저가법 적용 오류로 감리 지적") is False

    def test_strong_regulatory_signal_passes_despite_company_event_keyword(self):
        assert is_company_event("상장기업 재고자산 평가 관련 K-IFRS 질의회신 공개") is False

    def test_no_company_event_keyword_passes(self):
        assert is_company_event("법인세법 시행령 개정안 입법예고") is False

    def test_all_company_event_keywords_individually_detected(self):
        for kw in COMPANY_EVENTS:
            assert is_company_event(f"{kw} 관련 소식") is True, f"{kw}가 통과됨"

    # ── "상장"/"비상" 부분일치 오탐 회귀 테스트 (2026-08-31 실측으로 발견) ────
    def test_listed_company_noun_not_excluded(self):
        # "상장사"는 "상장 이벤트"가 아니라 그냥 "상장된 회사"를 가리키는 일반
        # 명사 — 퍼센트·통계 문구가 없는 제목으로 "상장" 부정 전방탐색만 검증한다
        # (원래 이 테스트가 쓰던 "…감사의견 '적정' 97%…" 제목은 2026-09-01
        # 사용자가 실제 화면에서 재확인해 통계 기사로 재분류했다 — 아래
        # test_audit_opinion_statistics_with_kifrs_context_now_excluded 참고).
        assert is_company_event("상장사 재고자산 평가 관련 새로운 K-IFRS 도입 검토") is False

    def test_non_listed_company_noun_not_excluded(self):
        # "비상장회사"도 "비상"(긴급) 오탐 + "상장"(공모) 오탐 둘 다 없어야 한다.
        assert is_company_event("신외감법 시행으로 비상장회사 규제비용 증가") is False

    def test_listing_confirmation_still_excluded(self):
        # "상장" 뒤에 회사 관련 명사가 안 붙으면(공백·"확정" 등) 실제 이벤트로 본다.
        assert is_company_event("OO기업, 코스닥 상장 확정") is True

    def test_kifrs_series_explainer_not_excluded_by_operating_profit(self):
        # "영업이익"은 실적 발표 신호이자 K-IFRS 제1118호 손익계산서 개편의 핵심
        # 용어이기도 하다 — K-IFRS 시리즈 해설 기사가 오탐 제외되던 걸 실측 확인.
        assert is_company_event("[K-IFRS 제1118호 시리즈] 두 개의 영업이익") is False

    def test_apply_company_event_filter_l3_only(self):
        items = [
            {"category": "kifrs", "title": "두나무 상장 준비", "layer": "L3",
             "source": {"tier": 5}},
            {"category": "kifrs", "title": "K-IFRS 제1118호 개정 공표", "layer": "L1",
             "source": {"tier": 1}},
        ]
        kept = apply_company_event_filter(items)
        assert [it["title"] for it in kept] == ["K-IFRS 제1118호 개정 공표"]

    # ── 제재·감리 결과 + 집계·통계성 보도 제외 (2026-09-01 사용자 지시) ────────
    def test_named_company_sanction_excluded(self):
        assert is_company_event("영풍 회계처리 위반 중징계") is True

    def test_named_company_audit_finding_excluded(self):
        assert is_company_event("증선위, 만호제강 회계기준 위반 적발") is True

    def test_sanction_policy_change_passes_via_override(self):
        # "제재" 자체는 목록에 없지만, 그 결과인 "과징금"이 있어도 "개정"/"의결"
        # 같은 제도 변경 신호가 있으면 정책 기사로 보고 제외하지 않는다.
        assert is_company_event("회계처리기준 위반 시 제재 양정기준 개정안 의결") is False

    def test_audit_opinion_statistics_excluded(self):
        # 실측: 사용자가 보고한 바로 그 헤드라인 — 정책 연결 없는 순수 통계 보도.
        assert is_company_event("상장사 감사의견 '적정' 97%") is True

    def test_audit_opinion_statistics_with_kifrs_context_now_excluded(self):
        # 2026-08-31 세션은 이 제목을 "K-IFRS 오버라이드로 통과시켜야 할 정상
        # 기사"로 판단했었는데, 2026-09-01 사용자가 실제 화면에서 이 기사를
        # 다시 보고 "감사의견 통계 기사일 뿐"이라고 재확인해 결정을 뒤집었다 —
        # 감사의견 통계 리드(_AUDIT_OPINION_STATS_RE)는 뒤에 K-IFRS가 언급돼도
        # STRONG_SIGNALS 오버라이드 없이 항상 제외한다.
        assert is_company_event(
            "상장사 감사의견 '적정' 97%…내년 새로운 K-IFRS 도입에 손익계산서 변경"
        ) is True

    def test_generic_stat_signal_still_respects_override(self):
        # _AUDIT_OPINION_STATS_RE(감사의견+의견유형+퍼센트)와 달리, 좀 더 느슨한
        # "퍼센트 + STATISTICAL_REPORT_SIGNALS" 조합은 여전히 STRONG_SIGNALS
        # 오버라이드를 존중한다 — 진짜 정책 기사(개정안)까지 지우면 안 되니까.
        assert is_company_event(
            "실태조사 결과 회계기준 위반 30%…양정기준 개정안 마련"
        ) is False

    def test_bare_percent_without_stat_signal_not_excluded(self):
        # 퍼센트 수치만으로는 통계 보도로 안 본다(세율 인상 등 진짜 정책 기사가
        # 훨씬 흔하다) — STATISTICAL_REPORT_SIGNALS과 함께 있을 때만 잡는다.
        assert is_company_event("법인세율 25%로 인상하는 개정안 국회 통과") is False


# ── 행사·포럼 안내 제외 보강 (SPEC-ADDENDUM-7.md §4) ─────────────────────────
class TestIsEventAnnouncement:
    def test_forum_name_excluded(self):
        assert is_event_announcement("한국회계기준원, 제149회 KAI Forum: IASB 공개초안 '위험경감회계' 개최") is True

    def test_serial_number_with_strong_signal_passes(self):
        assert is_event_announcement("회계기준위원회 제12차 회의, 제1116호 개정 의결") is False

    def test_admin_noise_still_excluded(self):
        # is_admin_noise()의 상위 호환이므로 기존 케이스도 그대로 걸려야 한다.
        assert is_event_announcement("금융위원회 인사보도(과장급 전보)") is True

    def test_no_serial_no_keyword_passes(self):
        assert is_event_announcement("재무제표 중점심사 회계이슈 사전예고") is False


# ── 해외 기준 처리 — 안 A (SPEC-ADDENDUM-7.md §3) ────────────────────────────
class TestIsForeignStandard:
    def test_iasb_exposure_draft_is_foreign_standard(self):
        assert is_foreign_standard("IASB 공개초안 '위험경감회계(Risk Mitigation Accounting)' 검토의견 조회 기한 연장") is True

    def test_domestic_adoption_context_passes(self):
        # §3-4: 국내 도입 논의는 항상 통과.
        assert is_foreign_standard("IASB 리스 기준 개정, K-IFRS 반영 시기는") is False

    def test_no_foreign_body_passes(self):
        assert is_foreign_standard("KSSB, 지속가능성 공시기준 제2호 공개초안") is False

    def test_domestic_committee_reporting_on_issb_passes(self):
        # KASB "주요일정" 게시판 연동(2026-08-31) 이후 실측: 지속가능성기준위원회
        # 자체 회의 안건에 ISSB가 언급돼도 국내 절차이지 해외기준이 아니다.
        assert is_foreign_standard("2026년 제6회 지속가능성기준위원회(ISSB 6월 주요 논의내용 및 회의결과 보고 등)") is False

    def test_all_foreign_standard_bodies_individually_detected(self):
        for kw in FOREIGN_STANDARD_BODIES:
            assert is_foreign_standard(f"{kw} 공개초안 발표") is True, f"{kw}가 통과됨"

    def test_finalize_item_overrides_doc_type_to_foreign_standard(self):
        item = {
            "id": "x1", "category": "kifrs", "doc_type": "검토의견",
            "title": "IASB 공개초안 '위험경감회계' 검토의견 조회 기한 연장",
            "summary": [], "impact": None, "published_at": "2026-08-20",
            "collected_at": "2026-08-26T10:00:00+09:00", "effective_date": None,
            "source": {"name": "한국회계기준원", "domain": "kasb.or.kr", "tier": 1, "type": "official"},
            "trust_score": 100, "keyword_score": 0, "final_score": 55.0,
            "matched_keywords": [], "urls": {"news": None, "official": None},
            "law_meta": None, "attachments": None, "layer": "L1", "is_noise": False,
        }
        out = finalize_item(item)
        assert out["doc_type"] == "해외기준"


# ── 논의자료(TF·실무그룹 중간 산출물) 판정 (2026-08-28 사용자 피드백) ────────
class TestIsDiscussionMaterial:
    def test_tf_discussion_note_detected(self):
        assert is_discussion_material("제1118호 정착지원 TF 논의 내용(4차)") is True

    def test_kickoff_meeting_variant_detected(self):
        assert is_discussion_material("K-IFRS 제1118호 정착지원 TF 논의 내용(킥오프 미팅)") is True

    def test_all_keywords_individually_detected(self):
        for kw in ["TF", "태스크포스", "논의 내용", "회의 결과", "진행 경과",
                   "중간 보고", "검토 경과", "워킹그룹", "실무그룹"]:
            assert is_discussion_material(f"{kw} 관련 자료") is True

    def test_no_keyword_not_discussion_material(self):
        assert is_discussion_material("내부회계관리제도 평가·보고 지침") is False

    # 사용자 지시: 의결/공표/제정/개정/확정이 함께 있으면 그대로 통과(재분류 안 함)
    @pytest.mark.parametrize("override", ["의결", "공표", "제정", "개정", "확정"])
    def test_override_keywords_prevent_reclassification(self, override):
        title = f"TF 논의 내용 최종 {override}"
        assert is_discussion_material(title) is False

    def test_finalize_item_reclassifies_regardless_of_original_doc_type(self):
        # kasb.py fetch_qna()처럼 doc_type을 "질의회신"으로 하드코딩한 경로도 잡아야 한다.
        item = {
            "id": "x1", "category": "kifrs", "doc_type": "질의회신",
            "title": "제1118호 정착지원 TF 논의 내용(4차)",
            "summary": [], "impact": None, "published_at": "2026-08-20",
            "collected_at": "2026-08-26T10:00:00+09:00", "effective_date": None,
            "source": {"name": "한국회계기준원", "domain": "kasb.or.kr", "tier": 1, "type": "official"},
            "trust_score": 100, "keyword_score": 0, "final_score": 55.0,
            "matched_keywords": [], "urls": {"news": None, "official": None},
            "law_meta": None, "attachments": None, "layer": "L1", "is_noise": False,
        }
        out = finalize_item(item)
        assert out["doc_type"] == "논의자료"
        assert out["stage"] == "참고"

    def test_finalize_item_keeps_original_when_override_present(self):
        item = {
            "id": "x2", "category": "kifrs", "doc_type": "질의회신",
            "title": "제1118호 TF 논의 결과 최종 의결", "summary": [], "impact": None,
            "published_at": "2026-08-20", "collected_at": "2026-08-26T10:00:00+09:00",
            "effective_date": None,
            "source": {"name": "한국회계기준원", "domain": "kasb.or.kr", "tier": 1, "type": "official"},
            "trust_score": 100, "keyword_score": 0, "final_score": 55.0,
            "matched_keywords": [], "urls": {"news": None, "official": None},
            "law_meta": None, "attachments": None, "layer": "L1", "is_noise": False,
        }
        out = finalize_item(item)
        assert out["doc_type"] == "질의회신"


# ── 제목 정제 (SPEC-ADDENDUM-5.md §5-2) ──────────────────────────────────────
class TestCleanTitleForCompare:
    def test_strips_media_suffix(self):
        assert clean_title_for_compare("남부발전, 분과위 가동 - 스트레이트뉴스") == "남부발전, 분과위 가동"

    def test_keeps_multiword_dash_content(self):
        # §5-4 과다병합 방지: 공백 있는 트레일링 세그먼트는 매체명이 아니므로 안 지운다.
        assert "접대비 한도" in clean_title_for_compare("법인세법 시행령 개정안 — 접대비 한도")

    def test_strips_bracket_prefix(self):
        assert clean_title_for_compare("[로컬 게시판] 남부발전 소식") == "남부발전 소식"

    def test_strips_quotes(self):
        assert '"' not in clean_title_for_compare('남부발전 "내부통제" 고도화')

    def test_display_title_untouched(self):
        # clean_title_for_compare는 비교 전용 — title_similarity가 원본을 바꾸지 않는지 확인.
        original = "남부발전, 분과위 가동 - 스트레이트뉴스"
        title_similarity(original, "다른 제목")
        assert original == "남부발전, 분과위 가동 - 스트레이트뉴스"


class TestExtractSubject:
    def test_extracts_leading_subject_before_comma(self):
        assert extract_subject("남부발전, 내부통제 고도화") == "남부발전"

    def test_no_comma_returns_none(self):
        assert extract_subject("ESG 공시 로드맵 연기") is None


# ── 규제성 판정 게이트 (SPEC-ADDENDUM-5.md §1) ────────────────────────────────
class TestHasRegulatorySignal:
    def test_military_article_has_false_positive_signal(self):
        # ADDENDUM-5 §1-3 스스로 인정하는 한계: "강화"가 REGULATORY_SIGNALS에
        # 있어서 §1 단독으로는 못 거른다("§3에서 재차단" — 그런데 §3도 이 예시엔
        # 홍보 동사가 없어서 못 거른다. §2(무관 업종·군사 키워드)가 있어야 완전히
        # 걸러진다 — 이번 라운드는 §2를 안 하기로 했으니 이 한계는 남아있다).
        assert has_regulatory_signal("타에브의 바시즈 사령관 복귀…내부 통제 강화 포석") is True

    def test_corporate_activity_no_signal(self):
        assert has_regulatory_signal("남부발전, 내부통제 고도화 위한 분과위 가동") is False

    def test_kssb_resolution_delay_has_signal(self):
        assert has_regulatory_signal("KSSB, ESG공시 기준서 권고안 의결 연기") is True

    def test_tax_reform_bill_has_signal(self):
        assert has_regulatory_signal("2026년 정부 세제개편(안) - 국제조세 관련 주요 개정사항") is True

    def test_all_signals_individually_detected(self):
        for kw in REGULATORY_SIGNALS:
            assert has_regulatory_signal(f"{kw} 관련 소식") is True


# ── 타사 홍보성 보도 제외 (SPEC-ADDENDUM-5.md §3) ─────────────────────────────
class TestIsCorporatePr:
    def test_pr_without_strong_signal_is_pr(self):
        assert is_corporate_pr("남부발전, 내부통제 고도화 위한 분과위 가동") is True

    def test_pr_verb_with_strong_signal_is_not_pr(self):
        assert is_corporate_pr("금감원, 내부회계관리제도 평가 지침 개정") is False

    def test_no_pr_verb_is_not_pr(self):
        assert is_corporate_pr("KSSB, ESG공시 기준서 권고안 의결 연기") is False

    def test_explanation_session_without_signal_is_pr(self):
        assert is_corporate_pr("회계기준원, ESG 공시기준 설명회 개최") is True

    # 2026-09-02 사용자 지시 — 개별 기업 ESG 홍보(실측 예시들).
    def test_individual_company_sustainability_report_is_pr(self):
        assert is_corporate_pr("지오영, 창사 첫 지속가능경영보고서 발간") is True

    def test_esg_roadmap_presentation_is_pr(self):
        assert is_corporate_pr("OO그룹, 2030 ESG 로드맵 제시") is True

    # 2026-12-16 사용자 지시(12-12 점검 C): "확대"·"추진"은 정책·제도 기사의 동사라 홍보 신호가 아니다.
    @pytest.mark.parametrize("title", [
        "자금부정통제 공시 전면 시행…2029년 연결내부회계 확대 적용",
        "“횡령 방지 내부통제 공시 확대”…금감원, 기업 회계관리 강화",
        "2029년부터 내부회계관리 확대 시행…금감원, 유의사항 안내",
        "금감원, 자금부정통제 공시 전면 시행…연결내부회계 적용도 확대",
        "금감원, 상장사 회계감리 주기 단축 추진···부실감사 감독 강화 - 서울파이낸스",
        "20년에 한 번꼴 상장사 회계감리… 금감원, 주기 단축·책임강화 추진 - 문화일보",
        "국힘 \"법인세 전 구간 1%p 인하·주52시간제 완화 추진해야\"",
    ])
    def test_policy_expand_or_pursue_is_not_pr(self, title):
        assert is_corporate_pr(title) is False

    def test_other_pr_words_still_catch_with_expand(self):
        # "확대"를 빼도 같은 제목의 다른 홍보 문구는 그대로 잡는다.
        assert is_corporate_pr("오스템임플란트, ESG 공시 항목 70% 확대…지속가능경영보고서 발간") is True


class TestApplyCorporatePrFilter:
    """2026-09-02 사용자 지시로 (통과분, 제외분) 튜플 반환으로 변경."""

    def _item(self, title, layer="L3", tier=5):
        return {"category": "esg", "title": title, "layer": layer,
                "source": {"tier": tier}, "urls": {"news": "https://x", "official": None}}

    def test_splits_kept_and_excluded(self):
        items = [
            self._item("지오영, 창사 첫 지속가능경영보고서 발간"),
            self._item("금감원, 내부회계관리제도 평가 지침 개정"),
        ]
        kept, excluded = apply_corporate_pr_filter(items)
        assert [it["title"] for it in kept] == ["금감원, 내부회계관리제도 평가 지침 개정"]
        assert len(excluded) == 1
        assert excluded[0]["excluded_reason"] == "excluded:corporate_pr"

    def test_l1_exempt(self):
        items = [self._item("지오영, 창사 첫 지속가능경영보고서 발간", layer="L1", tier=1)]
        kept, excluded = apply_corporate_pr_filter(items)
        assert len(kept) == 1
        assert excluded == []


# ── 지자체 주체 뉴스 제외 (2026-09-02, 2026-11-24 주체 기준으로 변경) ─────────
class TestIsLocalGovPetition:
    def test_real_example_excluded(self):
        assert is_local_gov_petition("송파구, 신축주택 재산세 급증 막는다…지방세법 시행령 개정 건의") is True

    def test_verb_not_needed_comma_form(self):
        # 11/9 실측 — 건의·촉구 류 동사가 없어도 주체가 지자체면 제외.
        assert is_local_gov_petition("인천시, 친환경 버스 부가세 면제 유지 공동 대응") is True
        assert is_local_gov_petition("강남구, 지방세법 개정 시행 안내") is True

    def test_quote_form(self):
        # 11/5·11/6 실측 — 서울시 "…" 형태(쉼표 없음).
        assert is_local_gov_petition("서울시 “친환경버스 부가세 면제 유지해 달라”") is True
        assert is_local_gov_petition("서울시 “친환경 버스 부가세 면제 유지해야”…15개 지자체와 공동") is True
        assert is_local_gov_petition('서울시 "친환경버스 부가세 면제 유지해 달라"') is True
        assert is_local_gov_petition("서울시 '친환경버스 부가세 면제 유지'") is True

    def test_bracket_prefix_skipped(self):
        assert is_local_gov_petition('[인천] 인천시 "친환경 버스 부가세 면제 혜택 유지 해야"') is True

    def test_metropolitan_and_basic_govs(self):
        for name in ["경기도", "서울특별시", "인천광역시", "제주특별자치도", "담양군", "서해구", "창원특례시"]:
            assert is_local_gov_petition(f"{name}, 지방세 감면 확대") is True, name

    def test_local_gov_in_middle_is_not_subject(self):
        assert is_local_gov_petition("국세청, 서울시와 협력…지방세 체납 공동 징수") is False
        assert is_local_gov_petition("[정책 짚어보기] 친환경 버스 부가세 면제 축소 추진…인천시 “내년 7월”") is False
        assert is_local_gov_petition("전국 16개 지자체 “친환경버스 부가세 면제 특례 유지” 촉구") is False

    def test_non_gov_names_ending_in_gov_suffix_not_matched(self):
        # 과거 데이터 실측 오탐 후보: 인명·일반명사가 …시/도/군/구로 끝남.
        for t in ["한병도, “대학을 지역의 심장으로”", '한병도 "대학을 지역 성장 거점으로"',
                  "기후공시, 숫자만으론 부족", "임도, 설치를 넘어 현장 활용성 높인다",
                  "해외에서도 '전역증 재발급' 손쉽게", "오시코시, 3분기 누적 순이익"]:
            assert is_local_gov_petition(t) is False, t

    def test_non_gov_subject_passes(self):
        assert is_local_gov_petition("대한상공회의소, 지방세법 개정 건의") is False
        assert is_local_gov_petition("지방세법 개정 건의 잇따라") is False

    def test_lead_subject_returns_name(self):
        assert local_gov_lead_subject("인천시, 친환경 버스 부가세 면제 유지 공동 대응") == "인천시"
        assert local_gov_lead_subject("국세청, 서울시와 협력") is None

    def test_name_list_has_no_generic_suffix_words(self):
        assert "한병도" not in LOCAL_GOV_NAMES and "제도" not in LOCAL_GOV_NAMES


class TestApplyLocalGovPetitionFilter:
    def _item(self, title, layer="L3", tier=5):
        return {"category": "tax", "title": title, "layer": layer,
                "source": {"tier": tier}, "urls": {"news": "https://x", "official": None}}

    def test_splits_kept_and_excluded(self):
        items = [
            self._item("송파구, 신축주택 재산세 급증 막는다…지방세법 시행령 개정 건의"),
            self._item("서울시 “친환경버스 부가세 면제 유지해 달라”"),
            self._item("기획재정부, 법인세법 시행령 개정"),
        ]
        kept, excluded = apply_local_gov_petition_filter(items)
        assert [it["title"] for it in kept] == ["기획재정부, 법인세법 시행령 개정"]
        assert len(excluded) == 2
        assert all(e["excluded_reason"] == "excluded:local_gov_petition" for e in excluded)

    def test_l1_exempt(self):
        items = [self._item("송파구, 신축주택 재산세 급증 막는다…지방세법 시행령 개정 건의",
                             layer="L1", tier=1)]
        kept, excluded = apply_local_gov_petition_filter(items)
        assert len(kept) == 1
        assert excluded == []


# ── 비대상 세목 뉴스 제외 (2026-09-10 사용자 지시) ──────────────────────────
class TestIsNonTargetTaxSubject:
    def test_real_example_excluded_even_with_enabled_subject_keyword(self):
        # "법인세법 시행령"(활성 세목 corp의 키워드)이 같이 있어도 제외돼야 한다.
        assert is_non_target_tax_subject(
            "tax", "한교총, 상증법 및 법인세법 시행령 재개정 및 법적용에 관한 공청회 개최"
        ) is True

    def test_all_keywords_individually_detected(self):
        for kw in NON_TARGET_TAX_SUBJECTS:
            assert is_non_target_tax_subject("tax", f"{kw} 개정 관련 공청회") is True, f"{kw}가 통과됨"

    def test_non_tax_category_never_excluded(self):
        # 카테고리 자체가 tax가 아니면(예: kifrs) 이 필터 대상이 아니다.
        assert is_non_target_tax_subject("kifrs", "상속세 및 증여세법 개정") is False

    def test_target_subject_only_passes(self):
        assert is_non_target_tax_subject("tax", "법인세법 시행령 개정안 입법예고") is False


class TestApplyNonTargetTaxSubjectFilter:
    def _item(self, title, category="tax", layer="L3", tier=5):
        return {"category": category, "title": title, "layer": layer,
                "source": {"tier": tier}, "urls": {"news": "https://x", "official": None}}

    def test_splits_kept_and_excluded(self):
        items = [
            self._item("한교총, 상증법 및 법인세법 시행령 재개정 및 법적용에 관한 공청회 개최"),
            self._item("기획재정부, 법인세법 시행령 개정"),
        ]
        kept, excluded = apply_non_target_tax_subject_filter(items)
        assert [it["title"] for it in kept] == ["기획재정부, 법인세법 시행령 개정"]
        assert len(excluded) == 1
        assert excluded[0]["excluded_reason"] == "excluded:non_target_tax_subject"

    def test_applies_to_l1_too_unlike_local_gov_petition_filter(self):
        # 이 필터는 §1(적용 대상 게이트)과 같은 자리에서 전 계층에 적용된다 —
        # local_gov_petition_filter와 달리 L1도 면제하지 않는다.
        items = [self._item("국세청, 상속세 및 증여세법 시행령 개정 고시", layer="L1", tier=1)]
        kept, excluded = apply_non_target_tax_subject_filter(items)
        assert kept == []
        assert len(excluded) == 1

    def test_other_category_unaffected(self):
        items = [self._item("상속세 및 증여세법 관련 회계처리 안내", category="kifrs")]
        kept, excluded = apply_non_target_tax_subject_filter(items)
        assert len(kept) == 1
        assert excluded == []


# ── 해외 전용 뉴스 제외 (2026-09-02 사용자 지시) ────────────────────────────
class TestIsForeignNewsOnly:
    def test_real_example_excluded(self):
        assert is_foreign_news_only("서클 CEO 美 디지털자산 회계기준 개정") is True

    def test_all_signals_individually_detected(self):
        for kw in FOREIGN_NEWS_SIGNALS:
            assert is_foreign_news_only(f"{kw} 회계기준 개정 소식") is True, f"{kw}가 통과됨"

    def test_domestic_adoption_context_passes(self):
        assert is_foreign_news_only("EU 회계기준 국내 도입 영향 검토") is False

    def test_no_foreign_signal_passes(self):
        assert is_foreign_news_only("K-IFRS 제1118호 재무제표 표시 개정") is False

    def test_iasb_not_excluded_by_this_filter(self):
        # ADDENDUM-7 §3(안 A) — IASB/ISSB는 doc_type="해외기준"으로 유지·분류
        # 하기로 이미 결정했다. 여기서 완전 제외하면 그 결정과 충돌한다.
        assert is_foreign_news_only("IASB, 새 공개초안 발표") is False

    def test_foreign_domain_excluded_regardless_of_title(self):
        assert is_foreign_news_only("K-IFRS 관련 국내 기사", domain="fr.tradingview.com") is True

    def test_korean_domain_not_excluded(self):
        assert is_foreign_news_only("서클 CEO 美 디지털자산 회계기준 개정", domain=None) is True
        assert is_foreign_news_only("K-IFRS 국내 소식", domain="hankyung.com") is False


class TestIsOpinionPiece:
    """2026-09-15 사용자 지시 — 실측: "[시선] '세 번째 IPO 도전은 다르다'...빗썸,
    K-IFRS 전환·내부통제 정비". 이 기사는 `is_company_event()`를 통과했다 —
    "IPO"(COMPANY_EVENTS)로 일단 걸렸지만 같은 제목의 "K-IFRS"
    (COMPANY_EVENT_STRONG_SIGNALS)가 오버라이드를 발동시켰기 때문이다. 개별
    기업 필터는 회사명 위치가 아니라 키워드 조합만 보므로 이 사각지대는
    `is_company_event()` 쪽 개선이 아니라 말머리 태그를 보는 별도 게이트로
    막는다."""

    def test_real_example_still_passes_company_event_filter(self):
        # 개별 기업 필터의 사각지대를 그대로 문서화 — 회사명(빗썸) 위치 문제가
        # 아니라 "IPO"+"K-IFRS" 키워드 조합이 정책 기사 오버라이드를 발동시킨다.
        title = "[시선] '세 번째 IPO 도전은 다르다'...빗썸, K-IFRS 전환·내부통제 정비"
        assert is_company_event(title) is False

    def test_real_example_excluded_as_opinion(self):
        title = "[시선] '세 번째 IPO 도전은 다르다'...빗썸, K-IFRS 전환·내부통제 정비"
        assert is_opinion_piece(title) is True

    def test_all_prefixes_individually_detected(self):
        for kw in OPINION_PREFIX_KEYWORDS:
            assert is_opinion_piece(f"[{kw}] 금융위원회, 회계기준 개정 방향") is True, f"{kw}가 통과됨"

    def test_non_opinion_bracket_prefix_passes(self):
        assert is_opinion_piece("[단독] 금융위원회, 회계기준 개정 방향") is False

    def test_no_bracket_prefix_passes(self):
        assert is_opinion_piece("금융위원회, 회계기준 개정 방향") is False

    def test_opinion_keyword_mid_title_without_bracket_prefix_passes(self):
        # 말머리 대괄호가 아니면(예: 본문에 "사설" 언급) 대상이 아니다 — 표기
        # 관용구만 본다.
        assert is_opinion_piece("사설을 인용한 회계기준 개정 기사") is False

    def test_other_bracket_content_not_matched_by_substring(self):
        # "[시선집중]"처럼 논평 키워드를 포함하는 다른 코너명과 헷갈리지 않는지
        # 확인(부분일치라 여전히 걸리는 게 의도된 동작 — 코너명 자체가 논평
        # 성격이라 제외해도 무방하다는 걸 문서화).
        assert is_opinion_piece("[시선집중] 회계기준 개정 방향") is True


class TestApplyOpinionPieceFilter:
    def _item(self, title, layer="L3", tier=5):
        return {"category": "kifrs", "title": title, "layer": layer,
                "source": {"tier": tier}, "urls": {"news": "https://x", "official": None}}

    def test_splits_kept_and_excluded(self):
        items = [
            self._item("[시선] '세 번째 IPO 도전은 다르다'...빗썸, K-IFRS 전환·내부통제 정비"),
            self._item("금융위원회, K-IFRS 제1118호 제정"),
        ]
        kept, excluded = apply_opinion_piece_filter(items)
        assert [it["title"] for it in kept] == ["금융위원회, K-IFRS 제1118호 제정"]
        assert len(excluded) == 1
        assert excluded[0]["excluded_reason"] == "excluded:opinion_piece"

    def test_l1_exempt(self):
        items = [self._item("[사설] 회계기준 개정 방향", layer="L1", tier=1)]
        kept, excluded = apply_opinion_piece_filter(items)
        assert len(kept) == 1
        assert excluded == []


class TestApplyForeignNewsFilter:
    def _item(self, title, layer="L3", tier=5, domain=None):
        return {"category": "kifrs", "title": title, "layer": layer,
                "source": {"tier": tier, "domain": domain},
                "urls": {"news": "https://x", "official": None}}

    def test_splits_kept_and_excluded(self):
        items = [
            self._item("서클 CEO 美 디지털자산 회계기준 개정"),
            self._item("회계기준원, K-IFRS 제1118호 제정"),
        ]
        kept, excluded = apply_foreign_news_filter(items)
        assert [it["title"] for it in kept] == ["회계기준원, K-IFRS 제1118호 제정"]
        assert len(excluded) == 1
        assert excluded[0]["excluded_reason"] == "excluded:foreign_news"

    def test_l1_exempt(self):
        items = [self._item("서클 CEO 美 디지털자산 회계기준 개정", layer="L1", tier=1)]
        kept, excluded = apply_foreign_news_filter(items)
        assert len(kept) == 1
        assert excluded == []

    def test_foreign_domain_excluded_even_without_keyword(self):
        items = [self._item("국내 회계 소식 헤드라인", domain="fr.tradingview.com")]
        kept, excluded = apply_foreign_news_filter(items)
        assert kept == []
        assert excluded[0]["excluded_reason"] == "excluded:foreign_news"


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-v"]))


# ── 2026-10-01: 기준 제정 절차·조직 자료 제외(전 계층) ───────────────────────
class TestStandardSetterGovernanceFilter:
    from sources._utils import (apply_standard_setter_governance_filter as _apply,
                                is_standard_setter_governance as _is)

    @pytest.mark.parametrize("title", [
        "IFRS 재단 '정관 개정 공개초안' 검토의견 조회",          # 실측 사례(회계기준원)
        "IFRS Foundation Constitution 개정안 의견 요청",
        "IASB Due Process Handbook 개정 공개초안",
        "IFRS 재단 트러스티 구성 및 감독 체계 개편",
        "IFRS Foundation Trustees, 신규 트러스티 선임",
        "IASB 제3차 의제 협의(Agenda Consultation) 결과 발표",
        "ISSB 의제협의 피드백 요약",
    ])
    def test_governance_titles_excluded(self, title):
        assert type(self)._is(title) is True

    @pytest.mark.parametrize("title", [
        "IASB 공개초안 '재무제표 표시와 공시 개선' 의견조회",      # 실제 기준서 공개초안 → 유지
        "ISSB, 자연공시 의무화 대신 '권고' 택했다...10월 초안 공개",
        "최운열 한공회 회장은...신외감법 아버지·정관계 인맥도 '주목'",  # 맥락 없는 "정관"
        "[KAI 세미나] 최중경 IFRS재단 이사 \"재무와 연계성 확보된 KSSB, 기업엔...\"",
        "주주총회 정관 변경 안건 공시 강화",
    ])
    def test_standard_content_and_unrelated_kept(self, title):
        assert type(self)._is(title) is False

    def test_applies_to_official_l1_and_marks_reason(self):
        items = [
            {"title": "IFRS 재단 '정관 개정 공개초안' 검토의견 조회", "layer": "L1",
             "source": {"tier": 1, "type": "official"}},
            {"title": "IASB 공개초안 '리스' 의견조회", "layer": "L1",
             "source": {"tier": 1, "type": "official"}},
        ]
        kept, excluded = type(self)._apply(items)
        assert [it["title"] for it in kept] == ["IASB 공개초안 '리스' 의견조회"]
        assert excluded[0]["excluded_reason"] == "excluded:standard_setter_governance"

    # 2026-11-13 사용자 지시(안전장치): 10/1 결정은 유지하되, 기준 "내용"(공시기준·기준서
    # 제정안/공개초안)은 이 필터에 걸리지 않고, 조직 거버넌스(재단 정관 등)만 빠지는지 고정.
    CONTENT_TITLES = [
        "지속가능성 공시기준 공개초안 의견조회",
        "KSSB 제1호 제정안 '지속가능성 관련 재무정보 공시를 위한 일반 요구사항'",
        "KSSB 제2호 제정안 '기후 관련 공시'",
        "2026년 제11회 회계기준위원회(K-IFRS 제1119호 제정안 ‘공공에 대한 회계책임이 없는 종속기업: 공시’ 등)",
        "ISSB 공개초안 '온실가스 배출 공시 개정' 의견조회",
    ]
    GOVERNANCE_TITLES = [
        "IFRS 재단 정관 개정 공개초안",
        "2026년 제9회 지속가능성기준위원회(IFRS 재단 정관 개정 공개초안에 대한 검토의견)",  # 11/13 실측
    ]

    def test_content_kept_only_governance_excluded(self):
        items = [{"title": t, "layer": "L1", "source": {"tier": 1, "type": "official"}}
                 for t in self.CONTENT_TITLES + self.GOVERNANCE_TITLES]
        kept, excluded = type(self)._apply(items)
        assert [it["title"] for it in kept] == self.CONTENT_TITLES
        assert [it["title"] for it in excluded] == self.GOVERNANCE_TITLES


# ── 2026-10-14: 같은 문서 변형본 병합 / 상설 기준 문서 ─────────────────────
from sources._utils import (dedupe_doc_variants, doc_variant_key, is_standing_document,
                            mark_standing_documents)


def _off(title, published_at="2025-01-02", doc_type="적용지침", category="icfr", **kw):
    return {"title": title, "published_at": published_at, "doc_type": doc_type,
            "category": category, "source": {"type": "official"}, **kw}


class TestDocVariants:
    def test_clean_ver_merged_into_plain(self):
        clean = _off("내부회계관리제도 평가·보고 지침 Clean ver. ('24.12.23 개정)", "2025-01-08")
        plain = _off("내부회계관리제도 평가·보고 지침 ('24.12.23 개정)", "2025-01-02")
        kept, excluded = dedupe_doc_variants([clean, plain])
        assert kept == [plain]
        assert excluded[0]["excluded_reason"] == "excluded:doc_variant_merged"
        assert excluded[0]["merged_into"] == plain["title"]

    def test_different_revision_kept(self):
        a = _off("내부회계관리제도 평가·보고 지침 ('24.12.23 개정)")
        b = _off("내부회계관리제도 평가·보고 지침 ('23.12.29 배포)")
        kept, excluded = dedupe_doc_variants([a, b])
        assert kept == [a, b] and excluded == []

    @pytest.mark.parametrize("variant", [
        "내부회계관리제도 평가 및 보고 모범규준 전문(2021.10.1. 개정)",
        "내부회계관리제도 평가 및 보고 모범규준 요약본(2021.10.1. 개정)",
        "내부회계관리제도 평가 및 보고 모범규준 (요약본) (2021.10.1. 개정)",
    ])
    def test_modifiers_stripped(self, variant):
        base = "내부회계관리제도 평가 및 보고 모범규준(2021.10.1. 개정)"
        assert doc_variant_key(_off(variant)) == doc_variant_key(_off(base))

    def test_word_containing_jeonmun_not_stripped(self):
        assert doc_variant_key(_off("전문가 의견 지침")) != doc_variant_key(_off("가 의견 지침"))

    def test_undated_paren_kept_in_key(self):
        a = _off("공시 서식 예시 개정본 및 참고자료 (작성 사례, FAQ)")
        b = _off("공시 서식 예시 개정본 및 참고자료 (작성 사례)")
        assert doc_variant_key(a) != doc_variant_key(b)

    def test_news_untouched(self):
        a = dict(_off("평가·보고 지침 Clean ver. ('24.12.23 개정)"), source={"type": "news"})
        b = dict(_off("평가·보고 지침 ('24.12.23 개정)"), source={"type": "news"})
        kept, _ = dedupe_doc_variants([a, b])
        assert len(kept) == 2

    def test_both_with_modifier_keeps_latest(self):
        a = _off("X 지침 전문('24.12.23 개정)", "2025-01-01")
        b = _off("X 지침 Clean ver.('24.12.23 개정)", "2025-01-05")
        kept, _ = dedupe_doc_variants([a, b])
        assert kept == [b]


class TestStandingDocuments:
    TODAY = date(2026, 10, 14)

    @pytest.mark.parametrize("item", [
        _off("내부회계관리제도 관련 FAQ('25.12)", "2025-12-23", doc_type="FAQ"),
        _off("내부회계관리제도 평가·보고 지침 ('24.12.23 개정)", "2025-01-02"),
        _off("설계 및 운영 개념체계 전문(2021.10.1. 개정)", "2021-10-01", doc_type="모범규준"),
        _off("연결 대상범위 선정 가이드라인", "2024-06-05", doc_type="해설·교육자료"),
    ])
    def test_old_standing_doc_is_static(self, item):
        mark_standing_documents([item], today=self.TODAY)
        assert item["is_static"] is True

    def test_new_revision_not_static(self):
        """새 개정이 게시되면 신규로 잡혀야 한다(사용자 요구)."""
        item = _off("내부회계관리제도 평가·보고 지침 ('26.10.10 개정)", "2026-10-13", is_static=True)
        mark_standing_documents([item], today=self.TODAY)
        assert item["is_static"] is False

    def test_date_estimated_is_static(self):
        item = _off("모범규준", "2026-10-13", doc_type="모범규준", date_estimated=True)
        mark_standing_documents([item], today=self.TODAY)
        assert item["is_static"] is True

    @pytest.mark.parametrize("item", [
        _off("감리 결과 보도자료", doc_type="보도자료"),
        _off("K-IFRS 적용지침", category="kifrs"),
        dict(_off("내부회계 FAQ", doc_type="FAQ"), source={"type": "news"}),
    ])
    def test_not_standing(self, item):
        assert not is_standing_document(item)
        mark_standing_documents([item], today=self.TODAY)
        assert "is_static" not in item


def test_doc_variant_paren_without_date_kept():
    """실측 오탐: 같은 날 게시된 서로 다른 제1012호 개정이 병합되면 안 된다."""
    a = _off("2023년 국제조세개혁 - 필라2 모범규칙 (제1012호 문단 4A, 88A)", "2023-09-15", category="kifrs")
    b = _off("2023년 국제조세개혁 - 필라2 모범규칙 (제1012호 문단 88B~88D)", "2023-09-15", category="kifrs")
    kept, excluded = dedupe_doc_variants([a, b])
    assert len(kept) == 2 and excluded == []


# ── 2026-10-14: 기업이 주체인 자사 활동 소식 ────────────────────────────────
from sources._utils import (apply_company_self_activity_filter, extract_actor_subject,
                            is_company_self_activity)


class TestCompanySelfActivity:
    @pytest.mark.parametrize("title", [
        "한난, '경영진 대상 내부회계 관리교육'…“예방 중심 내부통제 강화”",
        "한국지역난방공사, '경영진 대상 내부회계 관리 교육' 시행",
        "지역난방公, 경영진 대상 내부회계 관리 강화",
        "에머슨 일렉트릭, 퇴직연금 회계처리 방식 변경…시가평가법 도입 - 데이터투자",
        "하나금융, 공시 넘어 기후금융 관리 강화…KSSB·전환금융 동시 대응 - ESG경제",
        "해태제과, 증선위 회계위반 제재에 “내부통제·윤리교육 강화” - 에너지경제신문",
        "수출입은행, 회계처리 위반 기업에 여신 54조…“심사·관리 강화해야” - 한겨레",
        # 강한 제도 신호 오버라이드 없음(사용자 결정)
        "씨에이에스, 외감법 개정따라 내부회계관리운영 소프트웨어 재출시 - SBS Biz",
        "NMP 애퀴지션, GTS와의 합병 계약 개정…감사 재무제표 제출 기한 연장 - datatooza.com",
        "미래에셋증권, 내부회계관리제도 고도화",                                   # "~권"이지만 기업
    ])
    def test_excluded(self, title):
        assert is_company_self_activity(title)

    @pytest.mark.parametrize("title", [
        "금융위, 지속가능성 공시 로드맵 이달 발표 목표 - ESG경제",           # ~위 약칭
        "금감원, PB업무 내부통제 모범규준 시행 - 아시아경제",
        "한국공인회계사회, 3분기 재무제표 회계투명성·감사품질 강화 유의사항 안내",
        "이억원 금융위원장, \"ESG공시 일본보다 적극적인 안으로 확정\"",
        "【단독】청와대, 국민연금 CIO 긴급면담…ESG 공시로드맵 전면 수정하나",
        "국민연금, 금융위에 ESG 공시 로드맵 '전면 수정' 의견",               # 기관투자자
        "ICGN, 한국 ESG공시 로드맵 환영…“다른 시장에 모범사례로 소개”",      # 거버넌스 단체
        "IGCN, \"ESG 공시 로드맵 최종안, 한국 자본시장의 국제적 위상 강화\"",
        "新외감법, 내부회계관리제도 시스템 도입 필요성 커져",                 # 법령명
        "ISSA 5000, “인증기준 중 업무 지침 가장 구체적”",                    # 기준명
        "서울 송파구, 신축주택 재산세 급증 막는다…지방세법 시행령 개정 건의",
        "은행권, 내부통제 모범규준 마련...고위험 비예금상품 판매시 손실위험 정확히 설명해야",  # 업계 전체
        "與김현정, 'ESG 공시 의무화법' 발의...\"지속가능성 사안 주기적 제출\"",       # 정당 소속 의원
        "민주당, 외감법 개정안 당론 채택",
        "국민의힘, ESG 공시 의무화 시기 유예 법안 발의",
        "보험업계, 내부통제 가이드라인 마련",
        "A전자, 재고자산 평가 방식 변경…저가법 적용 확대",                      # §1-2 제조업 회계
        "내년 K-IFRS 제1118호 의무 적용…금감원 \"기업들, 도입 준비 철저히 해야\"",  # 주체 없음
    ])
    def test_kept(self, title):
        assert not is_company_self_activity(title)

    # 2026-12-15(12-12 점검 E): 공적 주체 이름 목록에 없어도 기업이 아닌 주체 — 이력 제목 실례.
    @pytest.mark.parametrize("title", [
        "회계기준위, ‘IFRS 19 자회사 공시’ 국내 도입 않기로 - 조세금융신문",     # "~위" 5자(전엔 4자까지)
        "개인정보위, 안전조치 의무 위반 2개 사업자에 38억 8,500만 원 과징금 부과",
        "[종합] 당정, ESG공시 법정공시 전환 확정...2028년 107社 대상 - 뉴스핌",    # 정치 주체 합성어
        "여야, 전기차 국내생산세액공제 포함 가닥…오늘 조세소위서 결론",
        "경기도, 지방세제 개편 입법 논의 본격화",                                # 광역(도) — 기존 LOCAL_GOV_NAMES
        "용인시 건의,철도건설용역 \"영세율\" 적용개정안 국회재경위통과 - 광역행정신문",
        "[ESGX 이슈 5] EU, 역외기업 지속가능성 공시 완화안 재검토…공시 범위...",  # 국가 — 기존 국가 목록
        "ESG 공시, 2028년부터 대폭 확대…자산 10조 이상 코스피 기업 의무화",       # 주체가 주제(키워드)
        "\"조특법 개정안, 자사주 소각을 주주환원 실적으로 인정\"-대신",
        "공급망 실사지침, EU에 직접 질문…산업부, 설명회 마련",
        "김주영, 조세특례제한법 개정안 발의…2031년 말까지 연장",                   # 의원 — "발의"
        "한정애, 'ESG 공시 의무화법' 발의…\"기업 지속가능성도 사업보고서에\" - 월요신문",
    ])
    def test_non_company_subjects_kept(self, title):
        assert not is_company_self_activity(title)

    @pytest.mark.parametrize("title", [
        # 회사 이름에 키워드가 없고 "발의"도 없다 — 새 신호가 기업 판정을 건드리지 않는다.
        "우리은행, AI 기반 ESG보고서 발간… KSSB 기준 첫 준용 - 한국보험신문",
        "화우, 장석일 전 금감원 전문심의위원 영입…회계감리 대응 강화",
        "코오롱베니트, ESG 공시 의무화 앞두고 통합관리 사업 확대…공급망 실사까지 지원 - 지디넷코리아",
        "삼정KPMG, 9일 콘텐츠 산업 세미나…AI 도입·새 회계기준 대응 논의 - 뉴스1",
    ])
    def test_companies_still_excluded(self, title):
        assert is_company_self_activity(title)

    def test_middle_dot_is_not_subject_separator(self):
        """오탐 수정: "·"는 나열에 쓰여 주체 구분자로 쓰지 않는다."""
        assert extract_actor_subject("대출 인지세·전산용역 부가세 면제 종료…농가 실익 축소 우려") is None

    def test_official_and_tier1_exempt(self):
        title = "한난, 경영진 대상 내부회계관리 교육 실시…위험관리 강화"
        official = {"title": title, "layer": "L1", "source": {"type": "official", "tier": 1}}
        news = {"title": title, "layer": "L3", "source": {"type": "news", "tier": 3}}
        kept, excluded = apply_company_self_activity_filter([official, news])
        assert kept == [official]
        assert excluded[0]["excluded_reason"] == "excluded:company_self_activity"


# ── 2026-10-14: 언론 발행일 상한 ──────────────────────────────────────────
from sources._utils import apply_news_age_limit


class TestNewsAgeLimit:
    TODAY = date(2026, 10, 14)

    def test_old_news_dropped_official_kept(self):
        old_news = {"layer": "L3", "published_at": "2011-04-11", "title": "a"}
        edge_news = {"layer": "L3", "published_at": "2025-10-14", "title": "b"}   # 정확히 365일 — 남김
        new_news = {"layer": "L3", "published_at": "2026-10-13", "title": "c"}
        old_official = {"layer": "L1", "published_at": "2012-12-01", "title": "d"}
        kept, excluded = apply_news_age_limit([old_news, edge_news, new_news, old_official], today=self.TODAY)
        assert kept == [edge_news, new_news, old_official]
        assert [e["title"] for e in excluded] == ["a"]
        assert excluded[0]["excluded_reason"] == "excluded:news_too_old"

    @pytest.mark.parametrize("published_at", [None, "", "날짜없음"])
    def test_missing_or_bad_date_kept(self, published_at):
        item = {"layer": "L3", "published_at": published_at, "title": "x"}
        kept, _ = apply_news_age_limit([item], today=self.TODAY)
        assert kept == [item]


# ── 2026-10-29: 블로그·커뮤니티 도메인 / 자기 조직 내부 활동 / 제외 로그 보강 ──────────
from sources._utils import (apply_blog_community_filter, apply_internal_activity_filter,
                            apply_category_caps_with_excluded, apply_company_event_filter_with_excluded,
                            attach_related_news_with_excluded, is_blog_community, is_internal_activity,
                            noise_reason_l3)


class TestBlogCommunity:
    @pytest.mark.parametrize("domain", ["https://brunch.co.kr", "brunch.co.kr", "https://brunch.co.kr/@x/12",
                                        "https://m.blog.naver.com/abc", "https://someone.tistory.com"])
    def test_blog_domains(self, domain):
        assert is_blog_community(domain) is True

    @pytest.mark.parametrize("domain", ["https://www.hankyung.com", "https://news.naver.com", None, ""])
    def test_news_domains(self, domain):
        assert is_blog_community(domain) is False

    def test_filter_drops_l3_blog_keeps_official(self):
        blog = {"layer": "L3", "title": "강냉이콘의 산업별 재무제표 해석법 - 브런치",
                "source": {"tier": 5, "domain": "https://brunch.co.kr"}}
        official = {"layer": "L1", "title": "a", "source": {"tier": 1, "domain": "kasb.or.kr"}}
        kept, excluded = apply_blog_community_filter([blog, official])
        assert kept == [official]
        assert excluded[0]["excluded_reason"] == "excluded:blog_community"


class TestForeignNewsDomainWithScheme:
    def test_scheme_and_path_still_matched(self):
        # 2026-10-29: source.domain은 "https://…/경로" 꼴로도 온다.
        assert is_foreign_news_only("국내 회계 소식", domain="https://fr.tradingview.com/news/1") is True


class TestInternalActivity:
    def test_local_gov_staff_training(self):
        assert is_internal_activity("장수군 회계교육에 직원 100여 명 참여…예산 집행 기준·감사 사례 학습") is True

    def test_company_executive_training(self):
        assert is_internal_activity("한난, 경영진 대상 내부회계관리 교육 실시") is True

    def test_mandatory_training_rule_kept(self):
        assert is_internal_activity("임직원 내부회계 교육 의무화 외감법 개정안 발의") is False

    def test_training_without_internal_audience_kept(self):
        assert is_internal_activity("국세청, 개정세법 설명회 개최…법인 대상 교육") is False

    def test_filter_l3_only(self):
        title = "장수군 회계교육에 직원 100여 명 참여"
        official = {"title": title, "layer": "L1", "source": {"type": "official", "tier": 1}}
        news = {"title": title, "layer": "L3", "source": {"type": "news", "tier": 5}}
        kept, excluded = apply_internal_activity_filter([official, news])
        assert kept == [official]
        assert excluded[0]["excluded_reason"] == "excluded:internal_activity"


class TestNoiseReasonL3:
    def test_reasons(self):
        assert noise_reason_l3("제149회 KAI Forum 개최", tier=1, category="kifrs") == "collect:event_announcement"
        assert noise_reason_l3("K-IFRS 수혜주 급등", tier=5, category="kifrs") == "collect:noise_keyword"
        assert noise_reason_l3("세법 위반 혐의 기소", tier=5, category="tax") == "collect:incident"
        assert noise_reason_l3("상속세 개정안 발표", tier=5, category="tax") == "collect:tax_subject"
        assert noise_reason_l3("K-IFRS 제1118호 개정", tier=5, category="kifrs") is None

    def test_matches_is_noise_l3(self):
        for t in ["K-IFRS 수혜주 급등", "K-IFRS 제1118호 개정"]:
            assert is_noise_l3(t, tier=5, category="kifrs") == (noise_reason_l3(t, tier=5, category="kifrs") is not None)


class TestExcludedVariants:
    def test_category_cap_excluded(self):
        news = [{"category": "tax", "layer": "L3", "final_score": float(i), "title": str(i),
                 "source": {"tier": 2}} for i in range(18)]
        tier4 = [{"category": "tax", "layer": "L3", "final_score": 100.0 + i, "title": f"t{i}",
                  "source": {"tier": 4}} for i in range(7)]
        kept, excluded = apply_category_caps_with_excluded(news + tier4)
        assert len(kept) == 15
        reasons = [e["excluded_reason"] for e in excluded]
        assert reasons.count("excluded:category_cap_tier4") == 2
        assert reasons.count("excluded:category_cap") == 18 + 5 - 15
        assert len(kept) + len(excluded) == 25

    def test_company_event_excluded(self):
        news = {"title": "OO전자 유상증자 결정", "layer": "L3", "source": {"tier": 5}}
        official = {"title": "OO전자 유상증자 결정", "layer": "L1", "source": {"tier": 1}}
        kept, excluded = apply_company_event_filter_with_excluded([news, official])
        assert kept == [official]
        assert excluded[0]["excluded_reason"] == "excluded:company_event"

    def test_related_news_excluded_with_note(self):
        off = {"id": "off1", "category": "esg", "title": "지속가능성 공시기준 제2호 공개초안 발표",
               "final_score": 90.0, "published_at": "2026-08-20", "source": {"name": "금융위원회"},
               "urls": {"news": None, "official": "https://fsc.go.kr/x"}, "layer": "L1"}
        news = {"id": "n1", "category": "esg", "title": "지속가능성 공시기준 제2호 공개초안 관련 해설",
                "final_score": 60.0, "published_at": "2026-08-20", "source": {"name": "임팩트온"},
                "urls": {"news": "https://impacton.net/n1", "official": None}, "layer": "L3"}
        kept, excluded = attach_related_news_with_excluded([off, news])
        assert [it["id"] for it in kept] == ["off1"]
        assert excluded[0]["excluded_reason"] == "excluded:related_news_attached"
        assert off["title"] in excluded[0]["excluded_note"]


class TestForeignNewsDomainsExtended:
    # 2026-10-29: 해외 매체 한국어 번역판(목록) + 국가 도메인(목록 없이).
    @pytest.mark.parametrize("domain", ["https://www.idnfinancials.com", "https://www.tradingkey.com/x",
                                        "https://vietnam.vn/abc", "https://www.coindesk.com/ko/x",
                                        "https://news.example.jp", "https://www.example.co.id",
                                        "https://www.datatooza.com/article/1"])
    def test_foreign(self, domain):
        assert is_foreign_news_only("재무제표 발표 관련 소식", domain=domain) is True

    @pytest.mark.parametrize("domain", ["https://www.hankyung.com", "https://kr.investing.com/news/1",
                                        "https://www.etaxnews.co.kr", "https://unite.example.ai",
                                        "https://some.io", "https://it.chosun.com/x"])
    def test_not_foreign(self, domain):
        assert is_foreign_news_only("재무제표 발표 관련 소식", domain=domain) is False

    def test_datatooza_us_filing_excluded(self):
        # 2026-11-05: 11/5 메일 발송분 — 미국 기업 SEC 공시 요약. 주체가 세 어절이라 자사 활동 필터도 통과했다.
        item = {"category": "kifrs", "layer": "L3", "trust_tier": 5,
                "title": "퍼포먼스 푸드 그룹, 연료 파생상품으로 1분기 490만 달러 이익…헤지회계 기준 조기 도입 - 데이터투자",
                "source": {"domain": "https://www.datatooza.com", "tier": 5, "type": "news"}}
        kept, excluded = apply_foreign_news_filter([item])
        assert kept == []
        assert excluded[0]["excluded_reason"] == "excluded:foreign_news"

    def test_idx_example_excluded(self):
        item = {"category": "kifrs", "layer": "L3", "title": "다난타라 신호 및 재무제표 발표가 IDX 종합 지수를 지지합니다. - IDNFinancials",
                "source": {"tier": 5, "domain": "https://www.idnfinancials.com"}, "urls": {"news": "https://x", "official": None}}
        kept, excluded = apply_foreign_news_filter([item])
        assert kept == [] and excluded[0]["excluded_reason"] == "excluded:foreign_news"


def test_apply_excluded_ids_filter_removes_listed_ids_with_reason_note():
    from sources._utils import apply_excluded_ids_filter
    items = [{"id": "a", "title": "남김"}, {"id": "b", "title": "뺌"}]
    kept, excluded = apply_excluded_ids_filter(items, {"b": "현행 유지 결론"})
    assert [it["id"] for it in kept] == ["a"]
    assert excluded[0]["excluded_reason"] == "excluded:manual_id"
    assert excluded[0]["excluded_note"] == "현행 유지 결론"


class TestReaderContent:
    """2026-11-05: 독자 대상 도서·교육 상품·행사 안내 — 제목 머리·말머리로 판정."""

    def test_signal_inside_book_noun_is_not_regulatory(self):
        from sources._utils import has_regulatory_signal
        assert has_regulatory_signal('"재무제표 몰라도 매수에서 매도까지"…초보자용 실전 주식 지침서 - 뉴스1') is False
        assert has_regulatory_signal("배출권거래제 지침으로 배출량 공시 기업, 보완할 점은? - ESG경제") is True
        assert has_regulatory_signal("금감원, 내부회계 안내서 발간") is True  # "발간"은 따로 남는다

    @pytest.mark.parametrize("title,kind", [
        ('"재무제표 몰라도 매수에서 매도까지"…초보자용 실전 주식 지침서 - 뉴스1', "book"),
        ("'KSSB 공시 의무화 시대, 무엇을 준비해야 하나' 세미나 - ESG경제", "event"),
        ("영림원소프트랩, IFRS 18 전환 지원…ERP 고도화·고객 세미나 확대 - IT조선", "event"),
        ("상장협, 'ESG 공시담당자 실무 쟁점' 과정 개설", "edu"),
        ("ESG 공시 의무화 대응 전문인력 양성과정 확대 편성 - 에너지프로슈머", "edu"),
        ("[강의 소개] 전·당기 감사인 간 의견불일치 조정 협의회 사례 해설 - CPA뉴스", "bracket"),
        ("[신간] 좋은 회사 재무제표 - 한국사회복지저널", "bracket"),
        ("[주린이를 위한 썰] 주식이 뭔지도 모르고 샀다면… '두 갈래 성장'부터 알자 - 자본시장뉴스", "bracket"),
    ])
    def test_excluded_kinds(self, title, kind):
        from sources._utils import reader_content_kind
        assert reader_content_kind(title) == kind

    @pytest.mark.parametrize("title", [
        "금감원, '新외감법 및 K-IFRS 제·개정' 설명회 개최 - 조세일보",  # 공적 주최 행사
        "한국회계기준원-한국환경산업기술원, 지속가능성 공시기준 이행지원 세미나 개최 - intn.co.kr",
        "한국공인회계사회, 『공익법인회계기준 실무사례와 해설』 발간 - CPA뉴스",
        "[KAI 세미나] 주성호 KSSB실장 “KSSB 파일럿 테스트 연말까지…일관적 질의회신 체계 구축” - 조세금융신문",
        "[정책자료] IFRS 지속가능성 공시기준 공개초안 주요 내용 요약(한국회계기준원) - 국가기후위기대응위원회",
        "금융위, 중소기업 회계 지원 정책",  # "정책"의 "책"은 머리가 아니다
        "내년 도입 新회계기준, 주요 변경사항은 - 데일리안",
    ])
    def test_kept(self, title):
        from sources._utils import reader_content_kind
        assert reader_content_kind(title) is None

    def test_public_host_does_not_exempt_education_products(self):
        from sources._utils import reader_content_kind
        assert reader_content_kind("한국공인회계사회, 공시 실무 과정 개설") == "edu"

    def test_l1_and_tier1_exempt(self):
        from sources._utils import apply_reader_content_filter
        title = "상장협, 'ESG 공시담당자 실무 쟁점' 과정 개설"
        items = [
            {"category": "esg", "layer": "L1", "title": title, "source": {"tier": 1, "type": "official"}},
            {"category": "esg", "layer": "L3", "title": title, "source": {"tier": 1, "type": "news"}},
            {"category": "esg", "layer": "L3", "title": title, "source": {"tier": 4, "type": "news"}},
        ]
        kept, excluded = apply_reader_content_filter(items)
        assert len(kept) == 2
        assert excluded[0]["excluded_reason"] == "excluded:reader_content"
        assert excluded[0]["excluded_note"] == "edu"


# ── 기관 내부 조직·인력 소식 제외 (2026-12-21 사용자 지시) ───────────────────────
class TestOrgStaffingNews:
    @pytest.mark.parametrize("title", [
        "한국회계기준원, 투자자 전문위원회 확대",
        "회계기준원, 투자자 전문위원회 12인으로 확대…첫 회의 개최",
        "금감원, 정원 200명 증원 추진…IT검사국 추가·민생특사경 신설",
        "금감원, 디지털보안국·민생특사경준비단 신설…회계감리 3국 체제로 확대",
        "금감원, 특사경 확대 앞두고 인력 배분 고심",
        # 화면에 떴던 제목(08-31~09-01) — 자문위원 위촉도 조직 소식(사용자 결정)
        "회계기준원, 지속가능성기준 자문위원 10명 위촉…공시 이행지원 강화 - 한경매거진&북",
        # 이 필터에서 빠지는 것이 맞다(사용자 결정): "회계감리 3국 체제로 확대"와 구조로 가를 수
        # 없는 감리 조직 확대이고, 제목 하나에 맞춘 예외어("감리부서")는 두지 않는다. 실제로는
        # 수집 단계(`collect:no_category`)에서 이미 빠져 이 필터까지 오지 않았다.
        "금감원, 내년부터 감리부서 2→4개…전담 인력도 90명까지 확대",
    ])
    def test_org_staffing_excluded(self, title):
        assert is_org_staffing_news(title) is True

    def test_audit_cycle_exception_passes(self):
        # 안전장치: 감리 주기 단축은 상장사 피감 확률에 직접 영향 — 조직 모양이 있어도 통과
        assert is_org_staffing_news(
            "금감원, 회계감리 전담인력 150명 안팎으로 확대...“감리 주기 본격 단축”") is False

    @pytest.mark.parametrize("title", [
        "총공사예정원가 추정 오류에 따른 매출액 과대계상 (FSS/2612-02)",  # "정원" 어절 안
        "한국ESG교육원·윤리준법경영인증원, ESG 공시 의무화 대비 ‘ISO/UNDP 53001’ 무료 웨비나 8일 개최",  # "증원" 어절 안
        "[국회입법] 박정의원 등 11인, 부가가치세법 일부개정법률안 발의",
        "주주 300인 미만 외감법인, 사업보고서 제출의무 면제",
    ])
    def test_not_org_staffing(self, title):
        assert is_org_staffing_news(title) is False

    def test_exempt_like_corporate_pr_filter(self):
        t = "한국회계기준원, 투자자 전문위원회 확대"
        official = {"title": t, "layer": "L1", "source": {"tier": 1}}
        tier1_news = {"title": t, "layer": "L3", "source": {"tier": 1}}
        news = {"title": t, "layer": "L3", "source": {"tier": 4}}
        kept, excluded = apply_org_staffing_filter([official, tier1_news, news])
        assert kept == [official, tier1_news]
        assert [e["excluded_reason"] for e in excluded] == ["excluded:org_staffing"]
