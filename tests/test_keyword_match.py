# -*- coding: utf-8 -*-
"""키워드 비교가 제목에 없는 단어를 만들지 않는지(FILTER_RULES §7, 2026-12-12)."""
from sources._utils import (_match_text, is_admin_noise, is_company_event,
                            is_event_announcement, match_tax_subject)


# ── B: 공백을 넘어 이어 붙는 일치는 받지 않는다 ─────────────────────────────
def test_two_syllable_keyword_does_not_join_across_space():
    assert not _match_text("지속가능성 공시 담당이사 서명 책임 명문화").has("임명")
    assert not _match_text("10만 원 전액 지원").has("원전")
    assert not _match_text("재정지원 전환").has("원전")
    assert not _match_text("법인세법 일부개정법률안 입법예고 (예고 시작 2026-08-04)").has("고시")


def test_one_syllable_piece_breaks_longer_keyword():
    assert not _match_text("법무법인 세종, 기업승계 세미나").has("법인세")
    assert not _match_text("아이 낳고 키우면 세금 덜 낸다").has("면세")


def test_spacing_variants_still_match():
    assert _match_text("정부 세제 개편안 발표").has("세제개편")
    assert _match_text("기업 내부통제 강화").has("내부 통제")
    assert _match_text("국내생산 세액공제 도입").has("생산세액공제")
    assert _match_text("회계 처리 기준 명확화").has("회계처리기준")


def test_keyword_own_space_and_non_hangul_piece():
    assert _match_text("창사 첫 흑자").has("창사 첫")
    assert _match_text("외부 감사 및 회계 등에 관한 규정").has("외부감사 및 회계")
    assert _match_text("최초 시기·스코프 3 두고 이견").has("스코프3")


def test_plain_substring_inside_word_unchanged():
    # 단어 안 일치(A 종류)는 이 비교의 대상이 아니다 — 전과 같이 걸린다.
    assert _match_text("임명장 수여").has("임명")


def test_b_case_title_no_longer_event_announcement():
    t = "자본시장법 개정안, 지속가능성 공시 담당이사 서명 책임 명문화...면책..."
    assert not is_admin_noise(t)
    assert not is_event_announcement(t)
    assert is_admin_noise("○○공사 신임 사장 임명")


def test_accidental_tax_subject_removed():
    assert match_tax_subject("법무법인 세종, '기업승계 오너가 리스크 관리' 세미나") == []
    assert "corp" in match_tax_subject("법인세 최저한세율 인상")


# ── A: "비상"은 어절 첫머리에서만 ─────────────────────────────────────────
def test_emergency_not_inside_word():
    assert not is_company_event('내년 새 회계기준 도입…금감원 "기업 준비상황 점검해야" - 연합뉴스')
    assert is_company_event("금융지주 비상경영 돌입")
    assert is_company_event("지주사 ‘비상’ 걸렸다")
