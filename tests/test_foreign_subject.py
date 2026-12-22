# -*- coding: utf-8 -*-
"""주체 자리 해외 판정 테스트 (2026-12-22).

#9 신호어 "신설"로 "스위스 의회, …부가가치세 인상"이 화면에 들어왔다. 기존 해외 목록
(美·미국·EU·FASB·SEC / 아세안·중동)에 유럽·미주·동아시아가 없었다. 새 목록
`FOREIGN_SUBJECT_COUNTRIES`는 **제목 맨 앞 주체 자리에서만** 쓴다 — 제목 어디든 보면
한국 기사가 외국을 비교 대상으로 드는 경우가 더 많아서(이력 화면 13건 중 11건) 오제외가 된다.
"""
import pytest

from sources import _utils as U
from sources._config import (FOREIGN_NEWS_SIGNALS, FOREIGN_SUBJECT_COUNTRIES,
                             FOREIGN_TAX_COUNTRIES)


def _news(title, category="tax", tier=5):
    return {"title": title, "category": category, "layer": "L3",
            "source": {"type": "news", "tier": tier, "domain": "example.co.kr"}}


class TestForeignSubjectExcluded:
    @pytest.mark.parametrize("title", [
        "스위스 의회, 37조원 규모 '국방기금' 신설…재원 마련 부가가치세 인상",   # 실측(12/21 화면)
        "러시아 하원, USDT 부가세 22% 면제법 통과…거래 첫날 체결 0건",          # 실측(화면)
        "러시아, USDT 거래 부가세 22% 면제 추진…9월부터 소급 적용",
        "泰, ISSB 지속가능성 공시 의무화 확정…28년 SET50부터 단계적 시행",       # 한자 약칭
        "아시아 각국, ESG 공시 의무화 '질주'...한국은 계속 '헛바퀴'만 - ESG경제",
        "[해외브리핑] 중국, 내년 탄소배출권 거래제에 화학·석유화학 추가",       # 말머리 뒤 주체
    ])
    def test_excluded(self, title):
        assert U.is_foreign_subject(title)
        assert U.is_foreign_news_only(title)

    def test_filter_reason(self):
        kept, excluded = U.apply_foreign_news_filter(
            [_news("스위스 의회, 37조원 규모 '국방기금' 신설…재원 마련 부가가치세 인상")])
        assert not kept and excluded[0]["excluded_reason"] == "excluded:foreign_news"

    def test_official_and_tier1_exempt(self):
        title = "스위스 의회, 37조원 규모 '국방기금' 신설…재원 마련 부가가치세 인상"
        official = dict(_news(title), layer="L1")
        tier1 = _news(title, tier=1)
        kept, excluded = U.apply_foreign_news_filter([official, tier1])
        assert kept == [official, tier1] and not excluded

    def test_domestic_context_exception_applies(self):
        # 국내 도입 맥락(APPLICABILITY.foreign_exception_context)은 새 판정에도 똑같이.
        title = "일본, ISSB 기준 공시 의무화…금융위 국내 도입 검토"
        assert U.is_foreign_subject(title)
        assert not U.is_foreign_news_only(title)


class TestComparisonTitlesKept:
    """국가명이 비교 대상·수식어인 한국 기사 — 이력에서 화면에 뜬 7건(판본 포함) 전부."""

    @pytest.mark.parametrize("title", [
        # 12/11부터 키워드 빈틈으로 적어둔 건 — 고정.
        "韓 ESG 공시 입법 공회전할 때…日은 면책·인증 세부안 내놨다",
        "韓 ESG 공시 입법 공회전할 때…日은 면책·인증 세부안 내놨다 - 머니투데이 - 머니투데이",
        "이억원 금융위원장, \"ESG공시 일본보다 적극적인 안으로 확정\" - ESG경제",
        "이억원 금융위원장, \"ESG공시 일본보다 적극적인 안으로 확정\" - esgeconomy.com",
        "중국산 전기차 비중 43%… 생산세액공제 도입에 촉각",
        "생산세액공제 도입 지연 속... 대중국 車 무역적자 42억弗",
        # "中企"(중소기업)가 "中"으로 걸리면 안 된다.
        "[KAI 세미나] 권미엽 삼일회계 전무 “ESG공시의 복병 ‘보고서 일정‧연결 中企’…모의결산 꼭 필요” - 조세금융신문",
    ])
    def test_kept(self, title):
        assert not U.is_foreign_subject(title)
        assert not U.is_foreign_news_only(title)
        assert not U.is_foreign_tax_news("tax", title)

    @pytest.mark.parametrize("title", [
        # 주체가 없는 제목은 국가명으로 시작해도 해외로 보지 않는다(이력 49건 중 해외 6건).
        "中 전기차 추격에…국회 재경위 ‘국산 전기차’ 세액공제 의결",
        "중국 전기차 거센 공세, 250만원 생산세액공제로는 못 막아",    # 쉼표는 있지만 주체가 네 어절
        "홍콩 H지수 ELS 관련 은행·증권사 검사 결과 조치 - 제19차 금융위원회(11.4.) 의결",
        # 매체명 안의 국가·지역명.
        "금감원, PB업무 내부통제 모범규준 시행 - 아시아경제",
        "금감원, 디지털보안국·민생특사경준비단 신설…회계감리 3국 체제로 확대 - 아시아투데이",
    ])
    def test_not_subject_position(self, title):
        assert not U.is_foreign_subject(title)


class TestExistingListsUnchanged:
    def test_foreign_news_signal_still_anywhere(self):
        # 주체 자리로 좁히지 않았다 — 제목 중간의 "美"도 계속 잡는다.
        assert U.is_foreign_news_only("서클 CEO 美 디지털자산 회계기준 개정")

    @pytest.mark.parametrize("title", [
        "한-베트남 조세조약 개정의정서 서명",
        "한-독일 이중과세방지협정 개정 서명",     # 새 목록 국가 — 주체 정규식이 "-"를 받지 않음
        "한·영국 조세조약 개정 협상 타결",
    ])
    def test_bilateral_treaty_kept(self, title):
        assert not U.is_foreign_tax_news("tax", title)
        assert not U.is_foreign_subject(title)
        assert not U.is_foreign_news_only(title)


class TestListShape:
    def test_korea_never_in_list(self):
        for name in ("한국", "韓", "대한민국", "북한"):
            assert name not in FOREIGN_SUBJECT_COUNTRIES

    def test_india_left_out(self):
        # "인도(引渡) 시점, …"처럼 물품 인도로 시작할 수 있다(K-IFRS 1115).
        assert "인도" not in FOREIGN_SUBJECT_COUNTRIES
        assert not U.is_foreign_subject("인도 시점, 수익인식 기준 질의회신")

    def test_no_overlap_with_existing_lists(self):
        assert not set(FOREIGN_SUBJECT_COUNTRIES) & (set(FOREIGN_TAX_COUNTRIES) | set(FOREIGN_NEWS_SIGNALS))

    def test_exact_first_word_only(self):
        # "중국산"·"대중국"·"일본계"는 국가명이 아니다.
        assert not U.is_foreign_subject("중국산 배터리, 관세 부과 검토")
        assert not U.is_foreign_subject("일본계 은행, 국내 지점 회계처리 변경")
        assert U.is_foreign_subject("중국 정부, 배터리 관세 부과 검토")


class TestSelfActivityCountryNames:
    """자사 활동 필터(E) — 새 목록을 `_COUNTRY_NAMES`에 합쳐 2026-12-15 한계(泰·아시아 각국) 해결."""

    @pytest.mark.parametrize("title", [
        "泰, ISSB 지속가능성 공시 의무화 확정…28년 SET50부터 단계적 시행",
        "아시아 각국, ESG 공시 의무화 '질주'...한국은 계속 '헛바퀴'만 - ESG경제",
        "러시아, USDT 거래 부가세 22% 면제 추진…9월부터 소급 적용",
        "노르웨이 국부펀드, EU 역외기업 공시에 자발적 ISSB 보고서 활용 요구",
    ])
    def test_country_subject_not_company(self, title):
        assert not U.is_company_self_activity(title)
