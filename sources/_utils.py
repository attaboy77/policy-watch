# -*- coding: utf-8 -*-
"""쿼리 생성 / 노이즈 필터 / 신뢰도 / 중복제거 / 날짜파싱 유틸리티.
"""
import hashlib, re
from datetime import date, datetime, timezone, timedelta
from urllib.parse import urlparse, quote_plus, parse_qsl, urlencode
from ._config import (CATEGORIES, NOISE_KEYWORDS, TRUST_TIERS,
                      DEFAULT_TIER, DEFAULT_TRUST, DOC_TYPE_RULES,
                      INCIDENT_KEYWORDS, PROCEDURAL_KEYWORDS, TAX_INVESTIGATION_COMBO,
                      TAX_SUBJECTS, MAX_NEWS_PER_CATEGORY, MAX_TIER4_PER_CATEGORY,
                      ADMIN_NOISE_KEYWORDS, SIMILARITY_THRESHOLD, SUBJECT_SIMILARITY_THRESHOLD,
                      SIMILARITY_DAY_WINDOW, LOCAL_GOV_SUBJECT_SIMILARITY_THRESHOLD,
                      CORE_KEYWORD_MIN_OVERLAP, HEADLINE_STOPWORDS,
                      RELATED_NEWS_MAX, RELATED_NEWS_DAY_WINDOW, RELATED_NEWS_MIN_SIMILARITY,
                      DISCUSSION_MATERIAL_KEYWORDS, DISCUSSION_OVERRIDE_KEYWORDS,
                      REGULATORY_SIGNALS, REGULATORY_SIGNALS_WORD_GUARDED, ORG_BODY_WORDS, ORG_BODY_VERBS, ORG_STAFFING_EXCEPTIONS, CORPORATE_PR_KEYWORDS, CORPORATE_PR_STRONG_SIGNALS,
                      APPLICABILITY, COMPANY_EVENTS, COMPANY_EVENT_STRONG_SIGNALS,
                      MANUFACTURING_ACCOUNTING_CONTEXT, EVENT_ANNOUNCEMENT_STRONG_SIGNALS,
                      FOREIGN_STANDARD_BODIES, STATISTICAL_REPORT_SIGNALS,
                      LOCAL_GOV_NAMES, FOREIGN_NEWS_SIGNALS, FOREIGN_NEWS_DOMAINS, GENERIC_USE_CCTLDS,
                      NON_TARGET_TAX_SUBJECTS, OPINION_PREFIX_KEYWORDS,
                      FOREIGN_TAX_COUNTRIES, FOREIGN_TAX_BILATERAL_PREFIXES, FOREIGN_SUBJECT_COUNTRIES,
                      OTHER_INDUSTRY_TAX_INDUSTRIES, OTHER_INDUSTRY_TAX_MEASURES,
                      OTHER_INDUSTRY_TAX_GENERAL_MEASURES, OUR_INDUSTRY_KEYWORDS, INDUSTRY_TAX_PROGRAMS,
                      STANDARD_SETTER_GOVERNANCE, STANDING_DOC, STANDING_DOC_FRESH_DAYS,
                      DOC_VARIANT_MODIFIERS, SELF_ACTIVITY_PUBLIC_SUFFIXES,
                      SELF_ACTIVITY_PUBLIC_ABBREV_RE, SELF_ACTIVITY_STAKEHOLDERS,
                      SELF_ACTIVITY_NON_ENTITY_RE, NEWS_MAX_AGE_DAYS,
                      SELF_ACTIVITY_ABBREV_ANY_LEN_RE, SELF_ACTIVITY_POLITICAL_BLOC_RE,
                      SELF_ACTIVITY_BILL_SIGNAL,
                      SELF_ACTIVITY_PARTY_PREFIXES, SELF_ACTIVITY_COLLECTIVE_SUFFIXES,
                      BLOG_COMMUNITY_DOMAINS, INTERNAL_AUDIENCE_KEYWORDS,
                      INTERNAL_TRAINING_KEYWORDS, INTERNAL_ACTIVITY_OVERRIDE, EXCLUDED_IDS,
                      READER_EVENT_HEADS, READER_BOOK_HEADS, READER_EDU_HEADS, READER_HEAD_TAILS,
                      READER_BRACKET_LABELS)
from . import _esg_roadmap


# ── 0-1) required_strong/required_weak 카테고리 지원 (SPEC-ADDENDUM-5.md §4) ─
# icfr/kifrs는 "내부통제"/"금융위원회"처럼 일반 명사 성격의 약한 키워드가
# required_strong 없이도 카테고리를 확정시켜버리는 문제(예: 이란 군부 기사가
# "내부 통제"로 icfr에 걸림)가 있어, required를 강/약으로 나눴다. 약한 키워드는
# weak_context(회계 문맥)와 함께 있을 때만 인정한다. tax/esg처럼 나누지 않은
# 카테고리는 기존 "required" 리스트를 그대로 쓴다(하위 호환).
def _required_list(cat_key: str) -> list[str]:
    """점수 계산 등 '히트 개수 세기' 용도의 평평한 필수 키워드 리스트."""
    c = CATEGORIES[cat_key]
    if "required_strong" in c:
        return c["required_strong"] + c.get("required_weak", [])
    return c["required"]


# ── 0-2) 분류 단계 전용 필수 키워드 (2026-11-20) ────────────────────────────
# 필터·검색 쪽에서 이미 쓰는 목록이 분류(classify/match_loose)에는 안 쓰여 앞뒤가
# 안 맞던 것을 맞춘다. 구글 뉴스 검색어(build_google_query → _required_list)에는
# 넣지 않는다 — 수집 범위는 그대로 두고 "가져온 것을 버리지 않게"만 한다.
#  - tax: data/tax_subjects.yml 활성 세목의 keywords·laws(세목 필터가 쓰는 목록 그대로).
#    tax 필수 키워드가 세법·세제개편·유권해석 3개뿐이라 "글로벌최저한세 신고 준비"처럼
#    세목 이름만 있는 제목은 세목 필터에 닿기도 전에 미분류로 버려졌다.
#    상속세·증여세(NON_TARGET_TAX_SUBJECTS)는 분류 뒤 apply_non_target_tax_subject_filter가
#    지금처럼 뺀다.
#  - 그 밖의 카테고리: CATEGORIES[k]["classify_extra"](esg의 네이버 검색어 2개).
#
# 세목 이름 단어 경계: 앞쪽은 보지 않는다 — "국내생산세액공제"·"이연법인세"·
# "매입세금계산서"처럼 앞에 다른 말이 붙은 합성어가 정상이다. 뒤쪽은 "…세" 다음에
# 다른 낱말이 이어 붙어 뜻이 바뀌는 경우만 막는다(실측: "인천지방세무사회"가
# "지방세"로 잡힘 → 세무·세대·세관·세계·세력·세균). "국제조세조정"·"법인세회계기준"·
# "지방세제"처럼 뒤에 붙는 정상 합성어는 그대로 통과한다. 두 글자 이름("면세")은
# 앞뒤 모두 한글이 붙으면 안 된다("감면세액"·"면세점" 방지).
_TAX_NAME_BAD_NEXT_AFTER_SE = ("무", "대", "관", "계", "력", "균")


def _tax_subject_name_patterns() -> list[tuple[str, "re.Pattern[str]"]]:
    names: list[str] = []
    for subject in TAX_SUBJECTS:
        for k in list(subject.get("keywords", [])) + list(subject.get("laws", [])):
            if k and k not in names:
                names.append(k)
    out = []
    for k in names:
        body = r"\s*".join(re.escape(ch) for ch in k.replace(" ", ""))
        if len(k.replace(" ", "")) <= 2:
            rx = r"(?<![가-힣])" + body + r"(?![가-힣])"
        elif k.endswith("세"):
            rx = body + "(?![" + "".join(_TAX_NAME_BAD_NEXT_AFTER_SE) + "])"
        else:
            rx = body
        out.append((k, re.compile(rx, re.IGNORECASE)))
    return out


_TAX_NAME_PATTERNS = _tax_subject_name_patterns()


def tax_subject_name_hits(text: str) -> list[str]:
    """제목에 든 활성 세목 이름(data/tax_subjects.yml keywords·laws) — 단어 경계 적용."""
    return [k for k, rx in _TAX_NAME_PATTERNS if rx.search(text or "")]


def _classify_extra_hits(text: str, cat_key: str) -> list[str]:
    """분류 단계에서만 필수 키워드로 인정하는 추가 목록의 히트(0-2 참고)."""
    if cat_key == "tax":
        return tax_subject_name_hits(text)
    t = _match_text(text)
    return [k for k in CATEGORIES[cat_key].get("classify_extra", []) if t.has(k)]


def _has_required_match(text: str, cat_key: str) -> bool:
    """카테고리 확정 여부(통과/탈락) 판정. required_strong/required_weak로 나뉜
    카테고리는 약한 키워드가 weak_context와 함께 있을 때만 통과시킨다.
    2026-11-20: 분류 전용 추가 목록(`_classify_extra_hits`)에 걸려도 통과.
    """
    c = CATEGORIES[cat_key]
    t = _match_text(text)
    if _classify_extra_hits(text, cat_key):
        return True
    if "required_strong" in c:
        if any(t.has(k) for k in c["required_strong"]):
            return True
        weak = c.get("required_weak", [])
        if any(t.has(k) for k in weak):
            return any(t.has(k) for k in c.get("weak_context", []))
        return False
    return any(t.has(k) for k in c["required"])


# ── 1) 구글 뉴스 RSS: (A OR B) AND (C OR D) NOT(...) 완전 지원 ──────────────
def build_google_query(cat_key: str, days: int = 30) -> str:
    """(필수 OR ...) AND (조합 OR ...) -노이즈 -노이즈 ... when:30d

    required_strong/required_weak로 나뉜 카테고리는 두 리스트를 합쳐 넓게 검색어를
    구성한다 — weak_context 문맥 판정은 검색 단계가 아니라 결과를 받은 뒤
    `match_loose()`(사후 필터)에서 적용한다.
    """
    c = CATEGORIES[cat_key]
    q = lambda k: f'"{k}"' if " " in k else k
    required = " OR ".join(q(k) for k in _required_list(cat_key))
    combine  = " OR ".join(q(k) for k in c["combine"])
    negative = " ".join(f"-{q(n)}" for n in NOISE_KEYWORDS)
    return f"({required}) AND ({combine}) {negative} when:{days}d"


def google_news_rss_url(cat_key: str, days: int = 30) -> str:
    q = quote_plus(build_google_query(cat_key, days))
    return f"https://news.google.com/rss/search?q={q}&hl=ko&gl=KR&ceid=KR%3Ako"


# ── 2) 네이버 뉴스 API: 복합 불리언 미지원 → 단순 질의 × N + 사후 필터 ──────
def build_naver_queries(cat_key: str) -> list[str]:
    return CATEGORIES[cat_key]["naver_queries"]


def naver_news_api_url(query: str, display: int = 100, start: int = 1) -> str:
    return ("https://openapi.naver.com/v1/search/news.json"
            f"?query={quote_plus(query)}&display={display}&start={start}&sort=date")


# ── 3) 사후 매칭: 느슨한 매칭(필수 1개면 통과) + 점수화 ────────────────────
def match_loose(text: str, cat_key: str) -> bool:
    """필수 키워드가 하나라도 있으면 통과(약한 키워드는 문맥 필요). 조합 키워드는 점수에만 반영."""
    return _has_required_match(text, cat_key)


def keyword_score(text: str, cat_key: str) -> int:
    t = _match_text(text)
    c = CATEGORIES[cat_key]
    hit_req = sum(1 for k in _required_list(cat_key) if t.has(k))
    hit_com = sum(1 for k in c["combine"]  if t.has(k))
    # 2026-11-20: 분류 전용 추가 목록(_classify_extra_hits)으로만 통과한 제목은 그 히트를
    # 필수 키워드처럼 친다. 기존 필수 키워드가 이미 있으면 더하지 않는다 — 기존 항목의
    # 점수·순위는 그대로 두기 위해서다("법인세법"은 "세법"으로 이미 20점). 조합 키워드와
    # 같은 단어("공급망 실사")도 조합으로 이미 세었으니 빼고 센다.
    if hit_req == 0:
        hit_req = sum(1 for k in _classify_extra_hits(text, cat_key) if k not in c["combine"])
    # "세무조사"는 combine 목록에 없다(단독 매칭 금지, ADDENDUM-3 §5-2) — 조합 조건을
    # 만족할 때만 combine 히트 하나로 친다.
    if cat_key == "tax" and matches_tax_investigation_combo(text):
        hit_com += 1
    return min(100, hit_req * 20 + hit_com * 10)


def matched_keywords(text: str, cat_key: str) -> list[str]:
    t = _match_text(text)
    c = CATEGORIES[cat_key]
    hits = [k for k in (_required_list(cat_key) + c["combine"]) if t.has(k)]
    hits += [k for k in _classify_extra_hits(text, cat_key) if k not in hits]
    if cat_key == "tax" and matches_tax_investigation_combo(text):
        hits.append("세무조사")
    return hits


def classify(text: str) -> str | None:
    """가장 점수가 높은 카테고리 1개로 확정. 어디에도 안 걸리면 None(=버림)."""
    scored = [(k, keyword_score(text, k)) for k in CATEGORIES if match_loose(text, k)]
    if not scored:
        return None
    return max(scored, key=lambda x: x[1])[0]


def _norm(s: str) -> str:
    return re.sub(r"\s+", "", (s or "")).lower()


# ── 0-3) 키워드 포함 판정 — 공백을 지운 비교의 "없는 단어" 막기 (2026-12-12) ──
# 예전에는 제목과 키워드의 공백을 모두 지우고(`_norm`) 부분 문자열로 비교했다.
# 그러면 앞 어절의 끝 글자와 뒤 어절의 첫 글자가 이어 붙어 **제목에 없는 단어**가
# 생긴다: "책임 명문화"→"임명"(행사·인사 공지로 제외), "10만 원 전액"→"원전",
# "입법예고 (예고 시작"→"고시". 공백 제거는 "세제 개편"↔"세제개편",
# "내부통제"↔"내부 통제"처럼 띄어쓰기가 갈리는 표기를 같게 보려고 쓰는 것이라
# 버릴 수 없다. 그래서 공백을 넘는 일치는 받아 주되, 제목의 공백이 키워드를 자른
# 자리 양쪽 조각 중 하나라도 **한글 한 글자**면 우연한 이어 붙임으로 본다(한국어는
# 두 글자 낱말을 띄어 쓰지 않는다 — "임|명"·"원|전"은 서로 다른 낱말의 끝과 처음).
# 키워드에 원래 있는 공백("창사 첫"·"외부감사 및 회계")은 자른 자리로 치지 않고,
# 숫자·영문 조각("스코프 3"↔"스코프3")은 한 글자여도 받아 준다.
# 이력 제목 전체 대조 결과는 docs/FILTER_RULES.md "공백을 지우고 비교하면…" 참고.
_HANGUL_SYLLABLE_RE = re.compile(r"[가-힣]")


def _compact_with_cuts(s: str) -> tuple[str, frozenset[int]]:
    """공백을 지운 소문자 문자열과, 원래 공백이 있던 자리(그 뒤 글자의 위치) 집합."""
    out: list[str] = []
    cuts: set[int] = set()
    pending = False
    for ch in (s or "").lower():
        if ch.isspace():
            pending = True
            continue
        if pending and out:
            cuts.add(len(out))
        pending = False
        out.append(ch)
    return "".join(out), frozenset(cuts)


class _MatchText:
    """제목 하나를 여러 키워드와 비교할 때 쓰는 준비된 문자열. `t.has(k)`로 판정한다."""
    __slots__ = ("compact", "cuts")

    def __init__(self, s: str):
        self.compact, self.cuts = _compact_with_cuts(s)

    def has(self, keyword: str) -> bool:
        nk, own = _compact_with_cuts(keyword)
        if not nk:
            return False
        s, n = self.compact, len(nk)
        i = s.find(nk)
        while i != -1:
            j = i + n
            foreign = [b for b in range(i + 1, j) if b in self.cuts and (b - i) not in own]
            if not foreign or _cuts_are_spacing_variant(s, i, j, foreign, own):
                return True
            i = s.find(nk, i + 1)
        return False


def _cuts_are_spacing_variant(s: str, i: int, j: int, foreign: list[int], own: frozenset[int]) -> bool:
    """제목 공백이 키워드를 자른 자리(`foreign`) 양옆 조각이 모두 띄어쓰기 변형으로 볼 만한지."""
    bounds = sorted({i, j, *foreign, *(i + o for o in own if 0 < o < j - i)})
    fset = set(foreign)
    for a, b in zip(bounds, bounds[1:]):
        if a not in fset and b not in fset:
            continue  # 제목 공백에 닿지 않은 조각
        if b - a == 1 and _HANGUL_SYLLABLE_RE.match(s[a]):
            return False
    return True


def _match_text(s: str) -> _MatchText:
    return _MatchText(s)


# ── 4) 노이즈 필터 (tier 1 공식기관은 면제) ───────────────────────────────
def is_noise(text: str, tier: int = 5) -> bool:
    if tier == 1:
        return False
    t = _match_text(text)
    return any(t.has(n) for n in NOISE_KEYWORDS)


# ── 4-1) 조직 운영성 공지 제외 (SPEC-ADDENDUM-4.md §1) ──────────────────────
def is_admin_noise(title: str) -> bool:
    """기관의 인사·조직·운영 공지 판정. **계층(tier)과 무관하게 적용**한다 —
    L1(공식기관)도 NOISE_KEYWORDS는 면제받지만 이 판정은 면제받지 않는다.
    각 어댑터가 `classify()`/카테고리 확정 이전에 이 함수로 먼저 걸러야 한다.
    """
    t = _match_text(title)
    return any(t.has(k) for k in ADMIN_NOISE_KEYWORDS)


# ── 4-1b) 행사·포럼 안내 제외 보강 (SPEC-ADDENDUM-7.md §4) ──────────────────
# "제N회"/"제N차" 패턴. 영문 행사 표현(Forum 등)은 ADMIN_NOISE_KEYWORDS에 이미
# 포함돼 있어 is_admin_noise() 쪽에서 잡힌다 — 이 정규식은 그걸로 못 잡는
# "제149회 OO" 처럼 숫자 회차로만 식별되는 경우를 추가로 잡기 위한 것이다.
_SERIAL_EVENT_RE = re.compile(r"제\s*\d+\s*[회차]")


def is_event_announcement(title: str) -> bool:
    """행사·운영 공지 판정(§4-2). `is_admin_noise()`의 상위 호환 —
    ADMIN_NOISE_KEYWORDS 매칭에 더해 "제N회/제N차" 패턴을 규제 신호 유무로
    한 번 더 본다. §5 처리순서 2번(수집 단계) — google_news.py/naver_news.py의
    is_noise_l3()와 각 공식 어댑터가 기존 is_admin_noise() 대신 이 함수를 쓴다.

    2026-12-12까지는 `_norm()`이 공백을 지워 "회의 결과"가 "회의결과"가 되고
    그 안의 "의결"이 강한 신호로 우연히 걸렸다. 그래서 "…제12차 회의 결과"류는
    이 판정을 빠져나갔다. 지금은 `_match_text()`가 "의|결" 이어 붙음을 받지 않는다.
    이력 제목 전체에서 이 변화로 새로 걸린 것은 정책브리핑 부서 밖 행사 2건뿐이었다
    (docs/REPORT.md 2026-12-12). 원문에 공백이 없는 "회의결과"는 지금도 "의결"에 걸린다.
    """
    t = _match_text(title)
    if any(t.has(k) for k in ADMIN_NOISE_KEYWORDS):
        return True
    if _SERIAL_EVENT_RE.search(title):
        return not any(t.has(k) for k in EVENT_ANNOUNCEMENT_STRONG_SIGNALS)
    return False


# ── 4-2) 적용 대상 판정 게이트 (SPEC-ADDENDUM-6.md §1) ──────────────────────
# "일반기업회계기준" 제외의 예외 신호(2026-12-21). **제목에서만** 판정한다 — 본문까지
# 보면 소상공인 기사 본문에 K-IFRS가 한 번 언급된 것만으로 통과해 버린다.
#  (나) 제목에 "국제회계기준"(한국채택국제회계기준 포함) 또는 "K-IFRS"가 함께 있음
#  (다) "국제·일반기업회계기준"처럼 "국제"가 열거 구분자(·ㆍ∙・, 쉼표, 및, 과, 와)를
#       사이에 두고 "일반기업회계기준" 바로 앞에 옴. 이 축약형에는 "국제회계기준"이라는
#       단어가 통째로 없어서 단어 목록으로는 못 잡고 열거 구조로 판정한다.
# "연결재무제표"·"상장"·"외부감사"는 신호에 넣지 않는다 — "2026년 제10회
# 회계기준위원회(일반기업회계기준 개정안 – 제4장 연결재무제표 등)"처럼 내용 자체가
# 일반기업회계기준인 항목이 통과해 버린다(이 건은 계속 제외돼야 한다).
_KIFRS_WORD_RE = re.compile(r"국제회계기준|k-?ifrs")
_KIFRS_ENUM_RE = re.compile(r"국제\s*(?:[·ㆍ∙・,]|및|과|와)\s*일반기업회계기준")


def _has_kifrs_companion(title: str) -> bool:
    compact = re.sub(r"\s+", "", (title or "").lower())
    return bool(_KIFRS_WORD_RE.search(compact) or _KIFRS_ENUM_RE.search(title or ""))


def is_applicable(title: str, body: str = "") -> tuple[bool, str | None]:
    """이 규제가 우리 조직(비금융 일반 제조법인)에 적용되는지 판정.

    "이게 회계·세무 주제인가"가 아니라 "적용 대상에 우리가 포함되는가"를 묻는다
    (§0-2). **L1/L2/L3 전 계층에 적용** — 호출부(main.py)가 tier/layer로 면제
    처리하지 않는다(§1-2, 기존 필터들과의 핵심 차이).

    Returns:
        (적용여부, 제외사유). 적용되면 (True, None).
    """
    t = _match_text(title + " " + body)

    for scope, kws in APPLICABILITY["excluded_entities"].items():
        for k in kws:
            if not t.has(k):
                continue
            # 2026-09-02 사용자 지시: "제1104호"(보험계약, 舊 기준서)는 업종특화로
            # 제외 대상이지만, "2020년 이자율지표 개혁 - 2단계"류 항목은 여러
            # 개정 대상 기준서 중 하나로 제1104호를 나열할 뿐 내용 자체는 금리
            # 지표 개혁(모든 업종의 변동금리 금융상품·헤지회계에 영향)이라
            # 제외하면 안 된다(실측: 이 가드 없이는 오탐 제외됨).
            if k == "제1104호" and "이자율지표" in title:
                continue
            # 2026-12-21 사용자 지시: "일반기업회계기준"은 K-IFRS와 함께 공표·보도된
            # 기사("한국채택국제회계기준과 일반기업회계기준 개정 공표" 등)까지 통째로
            # 빼버렸다(EXCLUDED_LOG 실측 오제외 4건). **제목**에 K-IFRS 동반 신호가
            # 있으면 이 키워드로는 제외하지 않는다 — 다른 제외 키워드는 계속 본다.
            if k == "일반기업회계기준" and _has_kifrs_companion(title):
                continue
            return False, f"excluded:{scope}"

    if any(t.has(k) for k in APPLICABILITY["foreign_jurisdiction"]):
        if not any(t.has(k) for k in APPLICABILITY["foreign_exception_context"]):
            return False, "excluded:foreign"

    return True, None


def apply_applicability_gate(items: list[dict]) -> tuple[list[dict], list[dict]]:
    """items 전체(L1/L2/L3 구분 없이)에 `is_applicable()`을 적용해 (통과분, 제외분)을
    반환한다. 제외분에는 `excluded_reason`을 채워 넣어 `main.py`가 로그로 남길 수
    있게 한다(§1-3). 반드시 다른 필터들보다 먼저, `main.build_data_json()`에서
    `dedupe()` 이전에 호출한다.
    """
    kept, excluded = [], []
    for it in items:
        ok, reason = is_applicable(it.get("title", ""))
        if ok:
            kept.append(it)
        else:
            it = dict(it, excluded_reason=reason)
            excluded.append(it)
    return kept, excluded


# ── 4-3) 비대상 세목 뉴스 제외 (2026-09-10 사용자 지시) ─────────────────────
def is_non_target_tax_subject(category: str, title: str) -> bool:
    """세법 카테고리 뉴스 중 주제가 `data/tax_subjects.yml`에 없는 세목(예:
    상증법)인지 판정. `NON_TARGET_TAX_SUBJECTS` 참고. tax 카테고리가 아니면
    항상 False(다른 카테고리는 이 필터 대상이 아님)."""
    if category != "tax":
        return False
    t = _match_text(title)
    return any(t.has(k) for k in NON_TARGET_TAX_SUBJECTS)


def apply_non_target_tax_subject_filter(items: list[dict]) -> tuple[list[dict], list[dict]]:
    """`is_applicable()`(적용 대상 게이트)과 같은 자리(카테고리 분류 직후, 다른
    필터 이전)에서 전 계층에 적용한다 — 비대상 세목은 공식 자료가 냈어도
    우리와 무관하다(법인세법 등 활성 세목 키워드가 부수적으로 같이 있어도
    제외, `is_non_target_tax_subject()` 참고)."""
    kept, excluded = [], []
    for it in items:
        if not is_non_target_tax_subject(it.get("category", ""), it.get("title", "")):
            kept.append(it)
        else:
            excluded.append(dict(it, excluded_reason="excluded:non_target_tax_subject"))
    return kept, excluded


# ── 5) 신뢰도 ────────────────────────────────────────────────────────────
def trust_of(url: str) -> tuple[int, int, str]:
    """returns (tier, score, source_name)"""
    u = url or ""
    if "://" not in u:
        u = "//" + u  # 스킴 없는 순수 도메인(예: RSS <source> 힌트)도 netloc으로 파싱되게
    host = (urlparse(u).hostname or "").lower()
    if host.startswith("www."):
        host = host[4:]
    # 정확 일치를 서브도메인(suffix) 일치보다 먼저 본다 — 2026-09-01 실측 버그:
    # "news.kicpa.or.kr"(CPA뉴스 칼럼이 실리는 한국공인회계사회의 뉴스 포털
    # 서브도메인)가 tier1 "kicpa.or.kr"의 suffix 규칙에 걸려 공식 자료로
    # 오분류됐다. 두 번째 패스로 넘어가기 전에 exact-match 후보가 있으면
    # 그게 우선이어야, 아래 TRUST_TIERS에 서브도메인을 별도 항목(예: tier2
    # "CPA뉴스")으로 명시해도 상위 tier의 suffix 규칙에 먹히지 않는다.
    for tier, score, domains in TRUST_TIERS:
        if host in domains:
            return tier, score, domains[host]
    for tier, score, domains in TRUST_TIERS:
        for dom, name in domains.items():
            if host.endswith("." + dom):
                return tier, score, name
    return DEFAULT_TIER, DEFAULT_TRUST, host or "기타"


def recency_score(published: date, today: date | None = None) -> int:
    base = today or date.today()
    d = (base - published).days
    return max(0, 100 - d * 6)


def final_score(trust: int, kw: int, rec: int) -> float:
    return round(trust * 0.55 + kw * 0.30 + rec * 0.15, 2)


# ── 6) 중복 제거 ─────────────────────────────────────────────────────────
# 2026-11-20: 뉴스 URL id에서 버리는 추적 파라미터(블랙리스트). 이 밖의 파라미터는 전부
# id에 남긴다 — 모르는 사이트의 모르는 기사번호 파라미터가 뭉개지지 않게.
# 예전 make_id()는 쿼리를 통째로 지워서 articleView.html?idxno=… 꼴 사이트의 기사가
# 사이트당 id 하나로 뭉개졌다(정확 일치 중복으로 잘못 제거 — 10/29~ 32건, 조세일보
# 감리지적사례 연재 등). 공식 소스는 같은 버그를 make_id_exact()로 이미 고쳤고(law_api
# 18건→1건) 뉴스(google_news·naver_news)만 남아 있었다.
# "oc"는 구글 뉴스 RSS 링크(…/rss/articles/<기사키>?oc=5)의 출력 옵션이다. 기사 키는 경로에
# 있고, 남기면 구글 뉴스 항목 id가 전부 바뀌어 요약 캐시·디코딩 캐시를 잃는다.
TRACKING_PARAM_PREFIXES = ("utm_",)
TRACKING_PARAMS = frozenset({
    "fbclid", "gclid", "igshid", "dclid", "gbraid", "wbraid", "msclkid", "yclid",
    "mc_cid", "mc_eid", "_ga", "_gl", "oc",
})


def _is_tracking_param(name: str) -> bool:
    n = name.lower()
    return n in TRACKING_PARAMS or n.startswith(TRACKING_PARAM_PREFIXES)


def make_id(url: str) -> str:
    """뉴스 URL id. 소문자화·프래그먼트 제거 후 추적 파라미터만 버리고 나머지 쿼리는
    정렬해 남긴다(순서가 달라도 같은 id). 남는 파라미터가 없으면 예전 make_id()와 같은
    값이다 — 쿼리 없는 URL·추적 파라미터만 있는 URL의 id는 바뀌지 않는다."""
    u = (url or "").strip().lower()
    u = u.split("#", 1)[0]
    base, _, query = u.partition("?")
    kept = sorted((k, v) for k, v in parse_qsl(query, keep_blank_values=True)
                  if not _is_tracking_param(k))
    canon = base + ("?" + urlencode(kept) if kept else "")
    return hashlib.sha1(canon.encode()).hexdigest()[:16]


def make_id_exact(url: str) -> str:
    """`make_id()`와 달리 쿼리스트링/프래그먼트를 지우지 않는다.

    `make_id()`는 뉴스 URL의 추적 파라미터(?utm_source=...)를 무시하려고 일부러
    쿼리스트링을 지운다 — 뉴스 중복 제거엔 맞는 설계다. 하지만 정부 사이트
    상세 페이지처럼 **쿼리 파라미터 자체가 유일 식별자**인 URL(예:
    `lsInfoP.do?lsiSeq=123`, `view.do?nttId=456`, 목록+프래그먼트 앵커)에
    `make_id()`를 쓰면 경로가 같은 모든 항목이 같은 id로 뭉개져버린다
    (실측: law_api.py 18건이 dedupe에서 1건으로 뭉개지는 버그로 발견됨).
    공식 어댑터(kasb/fss/moef/nts/policy_briefing/law_api)는 전부 이 함수를 쓴다.
    """
    canon = (url or "").strip().lower()
    return hashlib.sha1(canon.encode()).hexdigest()[:16]


def dedupe(items: list[dict]) -> list[dict]:
    """URL 해시 + 제목 정규화(전체 일치) 이중 제거. 신뢰도 높은 쪽을 남긴다.

    id 또는 정규화된 제목이 겹치는 항목들을 같은 그룹으로 묶은 뒤(Union-Find),
    그룹마다 final_score가 가장 높은 항목 하나만 남긴다.
    """
    n = len(items)
    parent = list(range(n))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a: int, b: int) -> None:
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb

    key_owner: dict[str, int] = {}
    for i, it in enumerate(items):
        for key in (it["id"], "T:" + _norm(it["title"])):
            if key in key_owner:
                union(i, key_owner[key])
            else:
                key_owner[key] = i

    groups: dict[int, list[int]] = {}
    for i in range(n):
        groups.setdefault(find(i), []).append(i)

    out = [items[max(idxs, key=lambda i: items[i]["final_score"])] for idxs in groups.values()]
    out.sort(key=lambda x: -x["final_score"])
    return out


# ── 7) 문서 종류 판정 (SPEC-ADDENDUM-2.md §4) ───────────────────────────────
# "회의결과"/"논의결과"(공백 없는 복합명사)가 "의결"과 부분일치하는 걸 막는다.
# doc_type_of() 참고 — 공백 유무와 무관한 문제라 _norm_keep_spaces()만으로는
# 못 잡는다.
_MEETING_RESULT_RE = re.compile(r"(?:회의|논의)\s*결과")


def doc_type_of(title: str, source_tier: int = 1) -> str:
    """제목 기준 doc_type 판정. 어디에도 안 걸리고 tier>=4면 '기사', 아니면 '보도자료'.

    DOC_TYPE_RULES는 앞쪽 규칙이 우선이다("개정"보다 "공개초안"이 먼저 걸려야
    "K-IFRS 제1116호 개정안 공개초안"이 공개초안으로 판정된다).

    `_norm()`이 아니라 `_norm_keep_spaces()`를 쓴다(2026-08-31 사용자 지시) —
    다어절 키워드("평가 및 보고" 등)가 공백을 사이에 둔 서로 다른 두 단어와
    우연히 부분일치하는 걸 막는다(예: 원래 `_norm()`은 "회의 결과"처럼 제목에
    실제 공백이 있는 경우, 그 공백을 지워버려 "의결"과 겹치는 문제가 있었다).

    **주의 — 이것만으로는 부족한 경우가 있다**: "…ISSB 6월 논의내용 및
    회의결과 보고…"의 "회의결과"는 원문에 애초에 공백이 없는 한 단어(붙여
    쓴 복합명사)라 `_norm_keep_spaces()`를 써도 그대로 "의결"과 부분일치한다
    (실측으로 발견 — 처음엔 공백 제거가 원인인 줄 알았으나 원문 자체에 공백이
    없었다). 공백 유무와 무관한 이 케이스는 `_MEETING_RESULT_RE`로 별도
    방어한다: "회의결과"/"논의결과" 복합어가 있으면 "의결" 키워드만 예외로
    빼고 매칭한다(다른 키워드는 그대로 정상 동작).
    """
    t = _norm_keep_spaces(title)
    has_meeting_result = bool(_MEETING_RESULT_RE.search(title))
    for dtype, kws in DOC_TYPE_RULES:
        for kw in kws:
            if kw == "의결" and has_meeting_result:
                continue  # "회의결과"/"논의결과" 부분일치 오탐 방지
            if _norm_keep_spaces(kw) in t:
                return dtype
    return "기사" if source_tier >= 4 else "보도자료"


def _norm_keep_spaces(s: str) -> str:
    """`_norm()`과 달리 공백을 지우지 않고 한 칸으로만 정리한다.

    "회의 결과"처럼 두 어절짜리 키워드는 `_norm()`으로 공백을 전부 지우면
    "회의결과"가 되어 그 안에 override 키워드 "의결"이 우연히 부분 문자열로
    끼어버린다(2026-08-28 실측으로 발견). `is_discussion_material()`처럼 다어절
    구문을 다루는 곳에서만 이 정규화를 쓴다.
    """
    return re.sub(r"\s+", " ", (s or "")).strip().lower()


def is_discussion_material(title: str) -> bool:
    """TF·실무그룹 중간 산출물 판정(2026-08-28 사용자 피드백). 제목에 확정을
    뜻하는 표현(의결·공표·제정·개정·확정)이 함께 있으면 재분류하지 않는다
    (사용자 지시 — 이미 결론이 난 문서를 논의자료로 숨기면 안 되므로).
    `finalize_item()`에서 doc_type을 최종 확정하기 직전에 호출해, 어댑터가
    doc_type을 `doc_type_of()`로 판정했든 하드코딩했든 상관없이 일관되게 적용한다.
    """
    t = _norm_keep_spaces(title)
    if any(_norm_keep_spaces(k) in t for k in DISCUSSION_OVERRIDE_KEYWORDS):
        return False
    return any(_norm_keep_spaces(k) in t for k in DISCUSSION_MATERIAL_KEYWORDS)


# ── 해외 기준 처리 — 안 A: 별도 분류 (SPEC-ADDENDUM-7.md §3) ────────────────
def is_foreign_standard(title: str) -> bool:
    """IASB/ISSB 발신 항목인지 판정(§3-2 안 A). True면 `finalize_item()`이
    doc_type을 "해외기준"으로 재분류해 기본 조회/오늘의 정책동향에서 뺀다
    (완전 제외가 아니다 — EFRAG/FASB/SEC 등과 달리 K-IFRS/KSSB의 원천이라
    수집은 유지). §3-4: 국내 도입 맥락(APPLICABILITY.foreign_exception_context)이
    함께 있으면 정상 항목으로 취급한다(False 반환).

    안 B(전면 제외)로 전환하려면 이 함수를 안 쓰고 FOREIGN_STANDARD_BODIES를
    `APPLICABILITY.foreign_jurisdiction`으로 옮기면 된다(§3-3, _config.py 참고).
    """
    t = _match_text(title)
    if not any(t.has(k) for k in FOREIGN_STANDARD_BODIES):
        return False
    if any(t.has(k) for k in APPLICABILITY["foreign_exception_context"]):
        return False
    return True


def is_standard_setter_governance(title: str) -> bool:
    """기준 제정 기구의 절차·조직(IFRS 재단 정관, Due Process Handbook, Trustees,
    Agenda Consultation)에 관한 자료인지 — 2026-10-01 사용자 지시, 전 계층 제외.
    `STANDARD_SETTER_GOVERNANCE` 참고. IASB 기준서 공개초안("IASB 공개초안 '…'")은
    terms에 안 걸려 False다."""
    t = _match_text(title)
    g = STANDARD_SETTER_GOVERNANCE
    if any(t.has(k) for k in g["standalone"]):
        return True
    return (any(t.has(k) for k in g["context"])
            and any(t.has(k) for k in g["terms"]))


def apply_standard_setter_governance_filter(items: list[dict]) -> tuple[list[dict], list[dict]]:
    """`is_standard_setter_governance()` 항목을 계층 무관하게 제외한다(공식 L1 포함 —
    회계기준원이 게시한 검토의견 조회도 대상). (통과분, 제외분) 튜플, 제외분은
    EXCLUDED_LOG.md 기록용 `excluded_reason`을 단다."""
    kept, excluded = [], []
    for it in items:
        if is_standard_setter_governance(it.get("title", "")):
            excluded.append(dict(it, excluded_reason="excluded:standard_setter_governance"))
        else:
            kept.append(it)
    return kept, excluded


# 2026-10-14: 같은 문서의 변형본(Clean 버전·전문·요약본) 병합 — 공식 항목만.
_DOC_VARIANT_MODIFIER_RE = re.compile("|".join(DOC_VARIANT_MODIFIERS), re.IGNORECASE)
_PAREN_RE = re.compile(r"[(\[][^)\]]*[)\]]")
_EMPTY_BRACKET_RE = re.compile(r"[(\[]\s*[)\]]")


def has_doc_variant_modifier(title: str) -> bool:
    return bool(_DOC_VARIANT_MODIFIER_RE.search(title or ""))


def doc_variant_key(item: dict) -> tuple[str, str, str]:
    """(카테고리, 수식어·날짜 괄호를 뗀 문서명, 개정일). 개정일은 제목 날짜, 없으면 게시일.
    예: "…평가·보고 지침 Clean ver. ('24.12.23 개정)"와 "…평가·보고 지침 ('24.12.23 개정)"
    → 둘 다 ("icfr", "내부회계관리제도평가·보고지침", "2024-12-23")."""
    title = item.get("title", "")
    base = _DOC_VARIANT_MODIFIER_RE.sub("", title)
    # 날짜가 든 괄호만 뗀다 — "(제1012호 문단 4A, 88A)"처럼 숫자만 있는 괄호는 문서를 가른다.
    base = _PAREN_RE.sub(lambda m: "" if extract_title_revision_date(m.group(0)) else m.group(0), base)
    base = _EMPTY_BRACKET_RE.sub("", base)
    rev = extract_title_revision_date(title) or (item.get("published_at") or "")
    return (item.get("category", ""), _norm(base), rev)


def dedupe_doc_variants(items: list[dict]) -> tuple[list[dict], list[dict]]:
    """공식 항목 중 `doc_variant_key()`가 같은 것은 하나만 남긴다. 수식어 없는 원본을
    우선하고, 그다음 게시일이 늦은 쪽. 개정일이 다르면(다른 개정) 남긴다.
    (통과분, 제외분) 튜플 — 제외분은 `excluded_reason`·`merged_into`(남긴 제목)를 단다."""
    groups: dict[tuple, list[int]] = {}
    for i, it in enumerate(items):
        if (it.get("source") or {}).get("type") != "official":
            continue
        groups.setdefault(doc_variant_key(it), []).append(i)
    drop: dict[int, str] = {}
    for idxs in groups.values():
        if len(idxs) < 2:
            continue
        by_date = sorted(idxs, key=lambda i: items[i].get("published_at") or "", reverse=True)
        keep = min(by_date, key=lambda i: has_doc_variant_modifier(items[i].get("title", "")))
        for i in idxs:
            if i != keep:
                drop[i] = items[keep].get("title", "")
    kept = [it for i, it in enumerate(items) if i not in drop]
    excluded = [dict(items[i], excluded_reason="excluded:doc_variant_merged", merged_into=t)
                for i, t in drop.items()]
    return kept, excluded


# 2026-10-14: 상설 기준 문서 표시(is_static) — 메일 신규·"최근 정책동향" 제외용.
def is_standing_document(item: dict) -> bool:
    if (item.get("source") or {}).get("type") != "official":
        return False
    if item.get("category") not in STANDING_DOC["categories"]:
        return False
    title = item.get("title", "")
    return (item.get("doc_type") in STANDING_DOC["doc_types"]
            or any(k in title for k in STANDING_DOC["title_keywords"]))


def mark_standing_documents(items: list[dict], today: date | None = None) -> list[dict]:
    """상설 기준 문서는 게시일이 `STANDING_DOC_FRESH_DAYS`일 이내가 아니면(날짜 추정 포함)
    is_static=True, 이내면 새 개정으로 보고 is_static=False로 둔다. 제자리 수정 후 반환."""
    base = today or datetime.now(timezone(timedelta(hours=9))).date()
    for it in items:
        if not is_standing_document(it):
            continue
        fresh = False
        if not it.get("date_estimated"):
            try:
                d = datetime.strptime((it.get("published_at") or "")[:10], "%Y-%m-%d").date()
                fresh = 0 <= (base - d).days <= STANDING_DOC_FRESH_DAYS
            except ValueError:
                fresh = False
        it["is_static"] = not fresh
    return items


# ── 8) 시행일 추출 (SPEC-ADDENDUM.md §4-4) ──────────────────────────────────
_EFFECTIVE_DATE_PATTERNS = [
    # "2027년 1월 1일 이후 개시하는 사업연도부터" / "2026년 1월 1일부터 적용"
    re.compile(r"(\d{4})년\s*(\d{1,2})월\s*(\d{1,2})일\s*(?:이후\s*개시(?:하는)?\s*사업연도부터|부터\s*적용|부터\s*시행)"),
    # "2026. 7. 1. 시행"
    re.compile(r"(\d{4})\s*[.년]\s*(\d{1,2})\s*[.월]\s*(\d{1,2})\s*[.일]?\s*(?:부터\s*)?시행"),
]
_PROMULGATION_DELAY_RE = re.compile(r"공포\s*후\s*(\d+)\s*개월\s*(?:이\s*)?경과한?\s*날부터\s*시행")


def extract_effective_date(text: str, promulgation_date: date | None = None) -> str | None:
    """본문 텍스트에서 시행일을 뽑아 'YYYY-MM-DD' 문자열로 반환. 실패하면 None.

    "공포 후 N개월이 경과한 날부터 시행" 패턴은 promulgation_date가 있어야 계산할 수
    있다 — 없으면 이 패턴은 건너뛴다(호출부가 로그를 남기고 수동 보완하도록).
    """
    t = text or ""
    for pat in _EFFECTIVE_DATE_PATTERNS:
        m = pat.search(t)
        if m:
            y, mo, d = (int(x) for x in m.groups())
            try:
                return date(y, mo, d).isoformat()
            except ValueError:
                continue
    m = _PROMULGATION_DELAY_RE.search(t)
    if m and promulgation_date is not None:
        months = int(m.group(1))
        return _add_months(promulgation_date, months).isoformat()
    return None


# ── 8-1) 제목에서 개정·제정일 추출 (SPEC-ADDENDUM-4.md §2-1) ────────────────
# "상시 비치 자료" 게시판(예: fss.py의 k-icfr.org 모범규준)은 published_at이
# 없어 수집일로 대체되면 "오늘 나온 자료"처럼 보인다. 제목에 박힌 개정일을
# 뽑아 published_at으로 쓰고, 실패하면 호출부가 date_estimated=True를 세운다.
_TITLE_DATE_4DIGIT_RE = re.compile(r"(\d{4})\s*[.]\s*(\d{1,2})\s*[.]\s*(\d{1,2})\s*[.]?")
_TITLE_DATE_2DIGIT_RE = re.compile(r"['‘](\d{2})\s*[.]\s*(\d{1,2})\s*[.]\s*(\d{1,2})")
# "모범규준(2012.12)"/"新모범규준(2018.6)"처럼 일(day) 없이 연.월만 있는 경우
# (2026-08-28 실사용 확인: 이 패턴을 못 잡아 오늘 날짜로 새서 필터를 통과했었다).
# 위 두 패턴이 먼저 시도되고 실패했을 때만 쓰이므로 뒤에 일자가 더 있는 경우와는
# 겹치지 않는다. 일(day)은 1일로 고정.
_TITLE_DATE_YEAR_MONTH_RE = re.compile(r"(\d{4})\s*[.]\s*(\d{1,2})(?!\s*[.]?\s*\d)")


def extract_title_revision_date(title: str) -> str | None:
    """"(2021.10.1. 개정)", "('24.12.23 개정)", "Clean ver.('24.12.23)",
    "(2012.12)"(일자 없음) 등에서 날짜를 뽑아 'YYYY-MM-DD'로 반환한다. 못 찾으면 None.
    """
    t = title or ""
    m = _TITLE_DATE_4DIGIT_RE.search(t)
    if m:
        y, mo, d = (int(x) for x in m.groups())
        try:
            return date(y, mo, d).isoformat()
        except ValueError:
            pass
    m = _TITLE_DATE_2DIGIT_RE.search(t)
    if m:
        yy, mo, d = (int(x) for x in m.groups())
        try:
            return date(2000 + yy, mo, d).isoformat()
        except ValueError:
            pass
    m = _TITLE_DATE_YEAR_MONTH_RE.search(t)
    if m:
        y, mo = (int(x) for x in m.groups())
        try:
            return date(y, mo, 1).isoformat()
        except ValueError:
            pass
    return None


def matches_tax_investigation_combo(text: str) -> bool:
    """SPEC-ADDENDUM-3.md §5-2: "세무조사"는 단독 매칭하지 않고
    세무조사 + (사전통지 | 대상 선정 | 운영규정 | 절차 | 기간 연장 | 납세자권리)
    조합으로만 매칭한다. keyword_score()/matched_keywords()가 tax 카테고리에서
    이 함수 결과를 추가로 반영한다.
    """
    t = _match_text(text)
    if not t.has(TAX_INVESTIGATION_COMBO["trigger"]):
        return False
    return any(t.has(q) for q in TAX_INVESTIGATION_COMBO["qualifiers"])


# ── 9) 세법 카테고리 노이즈 보강 (SPEC-ADDENDUM.md §5) ──────────────────────
def is_incident_noise(text: str, tier: int = 5) -> bool:
    """사건·사고 기사 제외. L3(뉴스)에만 적용 — tier==1(L1 공식기관)은 면제.

    제목에 INCIDENT_KEYWORDS가 있고 **동시에** PROCEDURAL_KEYWORDS(개정·시행령·
    예규·지침)가 **없으면** 노이즈로 본다. AND 조건인 이유: "탈세 혐의 판결에
    따른 예규 변경" 같은 실무 관련 기사를 잃지 않기 위함(ADDENDUM.md §5-1).
    """
    if tier == 1:
        return False
    t = _match_text(text)
    has_incident = any(t.has(k) for k in INCIDENT_KEYWORDS)
    if not has_incident:
        return False
    has_procedural = any(t.has(k) for k in PROCEDURAL_KEYWORDS)
    return not has_procedural


# ── 규제성 판정 게이트 (SPEC-ADDENDUM-5.md §1) ──────────────────────────────
# 2026-11-05: 신호 바로 뒤에 "서·북"이 붙으면 책·문서 이름(지침서·안내서·가이드북)이지 제도 변경이 아니다.
# 실측: "…초보자용 실전 주식 지침서 - 뉴스1"이 "지침"으로 통과했다. 9/1~ 뉴스 1,831건 중 판정이 바뀐 건 이 1건.
# 2026-12-12: 공백이 남은 제목(`_match_text` 비교용)에 걸도록 신호 글자 사이에 공백을 허용한다.
_SIGNAL_COMPOUND_RE = re.compile(
    "(" + "|".join(sorted((r"\s*".join(re.escape(ch) for ch in _norm(k)) for k in REGULATORY_SIGNALS),
                          key=len, reverse=True)) + r")(서|북)")


# 2026-12-21: 새 신호어(`REGULATORY_SIGNALS_WORD_GUARDED`: 적용·통과·의무·확대·신설)의
# 어절 안 오탐 차단 — FILTER_RULES §7 A와 같은 종류(단어 안 일치, 공백과 무관).
# 실측 오탐: "인적용역"(인적|용역)의 "적용", "소통과"(소통|과)·"전통과"(전통|과)의 "통과".
# 셋 다 **신호어 바로 앞에 한글이 딱 한 글자 붙고 그 앞은 어절 경계**인 모양이다. 그 한
# 글자가 신호어 첫 글자와 묶여 다른 두 글자 낱말(인적·소통·전통)을 이룬다. 반대로 진짜
# 합성어는 앞말이 두 글자 이상이다(실무적용·소급적용·국회재경위통과·공시의무·대상확대).
# 그래서 단어 목록이 아니라 이 모양(어절 첫머리 한 글자 + 신호어)으로 막는다. §7 B("한
# 글자 조각이면 우연히 이어 붙은 것")와 같은 근거다.
# 비용: "법적용에 관한 공청회"(이력 1건, 이미 #1 종교로 제외)도 막힌다. "미적용"·"재적용"·
# "미통과"처럼 한 글자 접두사가 붙은 진짜 표현은 이 단어로는 못 잡는다(이력에는 없음).
# 두 글자 신호어라 공백을 넘는 일치("인적 용역")는 §7 B가 이미 막는다 — 여기서는 붙어 있는
# 일치만 본다.
def _guarded_signal_hit(text: str, keyword: str) -> bool:
    for m in re.finditer(re.escape(keyword), text):
        i = m.start()
        lone_lead = (i >= 1 and _HANGUL_SYLLABLE_RE.match(text[i - 1])
                     and not (i >= 2 and _HANGUL_SYLLABLE_RE.match(text[i - 2])))
        if not lone_lead:
            return True
    return False


def has_regulatory_signal(title: str) -> bool:
    """제목에 "제도가 바뀌었다"는 신호가 있는지. L3 통과의 필요조건(§1)."""
    s = _SIGNAL_COMPOUND_RE.sub("", (title or "").lower())
    t = _match_text(s)
    return any(_guarded_signal_hit(s, k) if k in REGULATORY_SIGNALS_WORD_GUARDED else t.has(k)
               for k in REGULATORY_SIGNALS)


# ── 타사 홍보성 보도 제외 (SPEC-ADDENDUM-5.md §3) ───────────────────────────
def is_corporate_pr(title: str) -> bool:
    """타사 홍보성 보도 판정. 홍보 동사가 있으면서 강한 규제 신호(제도 변경
    절차)가 없으면 홍보성으로 본다(§3)."""
    t = _match_text(title)
    if not any(t.has(k) for k in CORPORATE_PR_KEYWORDS):
        return False
    return not any(t.has(k) for k in CORPORATE_PR_STRONG_SIGNALS)


# ── 개별 기업 소식 제외 (SPEC-ADDENDUM-7.md §1) ─────────────────────────────
# "상장"/"비상"은 COMPANY_EVENTS 평문 키워드 목록에 없다(부분일치 오탐 실측—
# _config.COMPANY_EVENTS 주석 참고). 부정 전방탐색으로 "상장사"/"상장기업"/
# "상장법인"/"상장회사"(회사 상태를 가리키는 일반 명사), "비상장"(그 부정형)은
# 걸러내고 "상장 확정"/"상장 추진"처럼 실제 이벤트만 잡는다.
_LISTING_EVENT_RE = re.compile(r"상장(?!사|기업|법인|회사)")
# 2026-12-12: "비상"은 어절 첫머리에서만 본다. 앞에 한글이 붙으면 다른 낱말의 일부다
# ("기업 준비상황 점검" → "준비|상황"에 "비상"이 걸려 K-IFRS 제1118호 금감원 당부 기사가
# 개별 기업 소식으로 빠졌다. 원문에 공백이 없는 한 단어 안의 일치라 `_match_text`로는 못 막는다).
_EMERGENCY_RE = re.compile(r"(?<![가-힣])비상(?!장)")

# ── 집계·통계성 보도 (2026-09-01 사용자 지시) — is_company_event()가 함께 검사 ──
# "감사의견" 근처에 의견 종류(적정/한정/부적정/의견거절)와 퍼센트가 같이 있으면
# "상장사 감사의견 '적정' 97%"류의 연례 통계 기사로 본다. 사이 글자 수 제한은
# 인용부호·수식어("…비율은")가 껴도 잡히게 넉넉히 잡았다.
_AUDIT_OPINION_STATS_RE = re.compile(r"감사의견.{0,10}(적정|한정|부적정|의견거절).{0,15}\d+(\.\d+)?\s*%")
# 퍼센트 수치 자체는 흔해서(세율 인상 등 진짜 정책 기사에도 나옴) 단독으로는
# 안 쓰고, STATISTICAL_REPORT_SIGNALS(실태조사/설문조사 등 "집계 보도"임을
# 밝히는 표현)와 함께 있을 때만 통계 기사로 본다.
_PERCENT_STAT_RE = re.compile(r"\d+(\.\d+)?\s*%")


def is_company_event(title: str) -> bool:
    """개별 기업 소식·시황·집계 기사 판정(§1-1 + 2026-09-01 확장). `is_corporate_
    pr()`이 홍보 동사(가동·맞손)를 잡는다면, 이건 특정 기업의 자본시장 이벤트·
    실적·재무위기·시황·제재 결과, 그리고 업계 전체의 통계·집계 보도를 잡는다
    — "규제가 바뀐 게 아니라 한 회사의 개별 사정이거나 그냥 숫자 발표"인 기사
    (§0 공통 원인).

    §1-2 제조업 회계 예외: 개별 기업 사례라도 제조업 회계기준과 직결되면
    (재고자산·감가상각 등) 통과시킨다 — 실무 참고 가치가 크다는 사용자 요청.

    통계성 판정 중 "퍼센트 + STATISTICAL_REPORT_SIGNALS"(느슨한 조합)는
    COMPANY_EVENT_STRONG_SIGNALS 오버라이드를 그대로 존중해 진짜 정책 기사는
    안 지운다. 다만 "감사의견 + 의견유형 + 퍼센트"(_AUDIT_OPINION_STATS_RE,
    "상장사 감사의견 '적정' 97%…" 류)는 오버라이드 없이 항상 제외한다 —
    2026-09-01 사용자가 실제 화면에서 이 유형의 기사를 직접 보고 "뒤에 K-IFRS가
    언급돼도 그냥 통계 기사"라고 재확인했다(2026-08-31의 반대 결정을 뒤집음).
    """
    t = _match_text(title)
    is_stat_report = (bool(_AUDIT_OPINION_STATS_RE.search(title))
                       or (bool(_PERCENT_STAT_RE.search(title))
                           and any(t.has(k) for k in STATISTICAL_REPORT_SIGNALS)))
    has_event_kw = (any(t.has(k) for k in COMPANY_EVENTS)
                    or bool(_LISTING_EVENT_RE.search(title))
                    or bool(_EMERGENCY_RE.search(title))
                    or is_stat_report)
    if not has_event_kw:
        return False
    if any(t.has(k) for k in MANUFACTURING_ACCOUNTING_CONTEXT):
        return False  # §1-2 예외
    if _AUDIT_OPINION_STATS_RE.search(title):
        # 2026-09-01 사용자 재확인: "상장사 감사의견 '적정' 97%…내년 새로운
        # K-IFRS 도입에 손익계산서 변경"은 2026-08-31 세션에서 "K-IFRS 오버라이드로
        # 통과시켜야 할 정상 기사"로 판단해 예외 처리했었는데, 실제 화면에서 이
        # 기사를 다시 본 사용자가 "감사의견 통계 기사일 뿐"이라고 재확인해 결정을
        # 뒤집었다 — 감사의견 통계 리드는 뒤에 K-IFRS가 언급돼도 오버라이드 없이
        # 항상 제외한다(아래 일반 STRONG_SIGNALS 오버라이드는 이 케이스를 건너뛴다).
        return True
    return not any(t.has(k) for k in COMPANY_EVENT_STRONG_SIGNALS)


def is_noise_l3(text: str, tier: int, category: str) -> bool:
    """L3(뉴스) 전용 종합 노이즈 판정(수집 단계에서 적용). 기존 `is_noise()`
    (NOISE_KEYWORDS)에 사건·사고 필터(`is_incident_noise`)와 세목 화이트리스트
    (`pass_tax_filter`, tax 카테고리만)를 OR로 더한다. tier==1(L1 공식기관)은
    전부 면제(기존 is_noise와 동일 원칙) — 단 `is_event_announcement`(조직 운영
    공지 + 행사·포럼 안내, ADDENDUM-4 §1 + ADDENDUM-7 §4)만은 tier 무관하게
    적용한다.

    §1(규제성 게이트)·§3(홍보성 제외)는 여기 없다 — 2026-08-31 사용자 지시로
    "§5(중복제거) → §1 → §3" 순서를 적용하기 위해 `main.build_data_json()`의
    `dedupe_similar_news()` 다음 단계(`apply_regulatory_gate`/
    `apply_corporate_pr_filter`)로 옮겼다. 그래야 §1/§3에 걸려 사라졌을 기사도
    §5 중복 병합의 후보(및 duplicate_count 집계 대상)에 먼저 포함된다.
    """
    return noise_reason_l3(text, tier, category) is not None


def noise_reason_l3(text: str, tier: int, category: str) -> str | None:
    """`is_noise_l3()`와 같은 판정이지만 걸린 사유(EXCLUDED_LOG `collect:…` 코드)를 돌려준다.
    안 걸리면 None. 2026-10-29: 수집 단계 제외도 로그에 남기려고 분리."""
    if is_event_announcement(text):
        return "collect:event_announcement"
    if tier == 1:
        return None
    if is_noise(text, tier=tier):
        return "collect:noise_keyword"
    if is_incident_noise(text, tier=tier):
        return "collect:incident"
    if category == "tax" and not pass_tax_filter(category=category, layer="L3", text=text):
        return "collect:tax_subject"
    return None


# ── 10) 세목 화이트리스트 (SPEC-ADDENDUM-3.md §3) ───────────────────────────
def match_tax_subject(text: str) -> list[str]:
    """활성 세목 중 매칭되는 것들의 key 리스트를 반환.

    `TAX_SUBJECTS`가 비어있으면(설정 파일 없음/파싱 실패) **전체 통과**로 보고
    빈 리스트 대신 `["_all"]`을 반환한다 — `_config._load_tax_subjects()`의
    "조용히 0건이 되는 것보다 낫다" 원칙을 여기서도 지킨다.
    """
    if not TAX_SUBJECTS:
        return ["_all"]
    t = _match_text(text)
    return [s["key"] for s in TAX_SUBJECTS if any(t.has(k) for k in s["keywords"])]


def configured_tax_laws() -> list[str]:
    """활성 세목의 `laws:`(data/tax_subjects.yml)를 합친 법령명 목록(중복 제거, 순서 유지).

    law_api.py가 수집 대상으로 쓰는 것과 같은 목록이다. TAX_SUBJECTS가 비어 있으면
    빈 리스트 — 호출부가 "전체 통과"로 처리한다(`match_tax_law()` 참고).
    """
    seen: dict[str, None] = {}
    for subject in TAX_SUBJECTS:
        for law_name in subject.get("laws", []):
            seen.setdefault(law_name, None)
    return list(seen)


def match_tax_law(law_names) -> list[str]:
    """`law_names` 중 활성 세목 법령명과 **정확히** 일치하는 것만 반환한다.

    2026-10-01: 재정경제부 "「소득세법 시행령」 등 4개 시행령 국무회의 의결"처럼 법령
    여러 개를 묶은 보도자료는 제목 키워드만으론 세목 필터(`match_tax_subject`)를 못
    통과한다 — 묶음에 실제로 든 법령명(첨부 본문의 「…」)을 이 함수로 대조한다.
    TAX_SUBJECTS가 비어 있으면 `match_tax_subject()`와 같은 원칙으로 전부 통과.
    """
    names = [n.strip() for n in law_names if n and n.strip()]
    if not TAX_SUBJECTS:
        return names
    allowed = set(configured_tax_laws())
    return [n for n in names if n in allowed]


def pass_tax_filter(*, category: str, layer: str, text: str) -> bool:
    """계층에 따라 세목 필터 적용 여부를 결정한다(ADDENDUM-3 §3 표).

    - category != "tax": 세목 필터 대상이 아니므로 항상 통과.
    - layer == "L1_comprehensive"(세제개편안·개정세법 해설 등 전 세목 포괄 문서): 면제, 항상 통과.
    - 그 외(L1 법령은 화이트리스트 방식이 이미 law_api.py의 법령명 정확일치로
      처리되고 있어 이 함수 대상이 아님. L2/L3): 세목 매칭 필요.
    """
    if category != "tax":
        return True
    if layer == "L1_comprehensive":
        return True
    return bool(match_tax_subject(text))


# ── 11) 계층별 정렬·상한 (SPEC-ADDENDUM.md §1) ──────────────────────────────
def layer_of(item: dict) -> str:
    """items[]의 계층. 어댑터가 'layer'를 명시 안 했으면(뉴스 수집기 등) L3로 간주한다."""
    return item.get("layer") or "L3"


def _tier_of(item: dict) -> int:
    """공식 어댑터(중첩 source.tier)와 뉴스 어댑터(평면 trust_tier) 두 raw item
    모양을 다 지원한다 — Phase 4에서 완전히 합쳐지기 전까지의 과도기 대응."""
    src = item.get("source")
    if isinstance(src, dict) and "tier" in src:
        return src["tier"]
    return item.get("trust_tier", DEFAULT_TIER)


def sort_by_layer_then_score(items: list[dict]) -> list[dict]:
    """SPEC-ADDENDUM.md §1: 정렬 시 L1/L2를 항상 L3보다 위에 놓는다.
    final_score 비교 이전에 계층으로 먼저 가른다.
    """
    def key(it):
        rank = 0 if layer_of(it) in ("L1", "L2", "L1_comprehensive") else 1
        return (rank, -it.get("final_score", 0))
    return sorted(items, key=key)


def apply_category_caps(items: list[dict]) -> list[dict]:
    """카테고리별 상한 적용(ADDENDUM.md §1). L1/L2(공식)는 무제한(`MAX_OFFICIAL_PER_CATEGORY`),
    L3(뉴스)는 `MAX_NEWS_PER_CATEGORY` — 그중 tier4(종합 경제지)는 먼저
    `MAX_TIER4_PER_CATEGORY`로 서브캡한 뒤 나머지 뉴스와 합쳐 최종 상한을 적용한다.
    카테고리별로 계층 정렬(L1/L2 먼저)까지 마친 리스트를 반환한다.
    """
    return apply_category_caps_with_excluded(items)[0]


def apply_category_caps_with_excluded(items: list[dict]) -> tuple[list[dict], list[dict]]:
    """`apply_category_caps()`와 같지만 상한에 밀려 빠진 뉴스도 돌려준다(2026-10-29, EXCLUDED_LOG용)."""
    by_cat: dict[str, list[dict]] = {}
    for it in items:
        by_cat.setdefault(it["category"], []).append(it)
    # CATEGORIES 순서(kifrs/tax/icfr/esg)로 고정 — 입력 순서에 좌우되지 않게.
    cat_order = [c for c in CATEGORIES if c in by_cat] + [c for c in by_cat if c not in CATEGORIES]

    out: list[dict] = []
    excluded: list[dict] = []
    for cat in cat_order:
        cat_items = by_cat[cat]
        official = [it for it in cat_items if layer_of(it) in ("L1", "L2", "L1_comprehensive")]
        news = [it for it in cat_items if layer_of(it) == "L3"]

        tier4 = sorted((it for it in news if _tier_of(it) == 4), key=lambda x: -x.get("final_score", 0))
        other_news = [it for it in news if _tier_of(it) != 4]
        news_pool = sorted(other_news + tier4[:MAX_TIER4_PER_CATEGORY], key=lambda x: -x.get("final_score", 0))
        capped_news = news_pool[:MAX_NEWS_PER_CATEGORY]

        out.extend(official + capped_news)
        excluded.extend(dict(it, excluded_reason="excluded:category_cap_tier4",
                             excluded_note=f"종합 경제지 카테고리당 {MAX_TIER4_PER_CATEGORY}건 상한")
                        for it in tier4[MAX_TIER4_PER_CATEGORY:])
        excluded.extend(dict(it, excluded_reason="excluded:category_cap",
                             excluded_note=f"뉴스 카테고리당 {MAX_NEWS_PER_CATEGORY}건 상한")
                        for it in news_pool[MAX_NEWS_PER_CATEGORY:])
    # SPEC-ADDENDUM.md §1: 최종 배열 정렬도 계층 우선(L1/L2 먼저) + final_score DESC.
    return sort_by_layer_then_score(out), excluded


def _add_months(d: date, months: int) -> date:
    total = d.month - 1 + months
    year = d.year + total // 12
    month = total % 12 + 1
    # 말일 보정(예: 1/31 + 1개월 → 2/28)
    day = d.day
    while True:
        try:
            return date(year, month, day)
        except ValueError:
            day -= 1


# ── 12) stage 판정 (SPEC-ADDENDUM-2.md §2-2) ────────────────────────────────
_KST = timezone(timedelta(hours=9))


def compute_stage(doc_type: str) -> str:
    """doc_type만으로 stage를 정한다. "시행예정"/"시행중" 구분은 날짜에 따라
    바뀌므로 여기서 계산하지 않고 프론트엔드가 effective_date로 매번 계산한다
    (ADDENDUM-2 §2-2) — 그래서 이 함수는 "확정"까지만 반환한다.
    """
    if doc_type in ("공개초안", "검토의견"):
        return "의견수렴"
    if doc_type in ("제·개정", "적용지침", "모범규준", "감사·검토기준"):
        return "확정"
    return "참고"


# ── 13) 뉴스(L3) raw item → 최종 스키마 정규화 ──────────────────────────────
def _now_kst_iso() -> str:
    return datetime.now(_KST).isoformat(timespec="seconds")


def normalize_news_item(raw: dict, *, source_type: str = "news") -> dict:
    """google_news.py/naver_news.py의 평면(raw) item 모양을
    공식 어댑터들과 같은 최종 스키마 모양으로 맞춘다(Phase 4 main.py에서 사용).

    raw item 필수 키: id, category, title, url, published(date|None), source_name,
    source_domain, trust_tier, trust_score, keyword_score, matched_keywords, is_noise.
    """
    published = raw.get("published")
    published_at = published.isoformat() if published else None
    rec = recency_score(published) if published else 0
    trust = raw.get("trust_score", DEFAULT_TRUST)
    kw = raw.get("keyword_score", 0)
    category = raw["category"]
    title = raw["title"]
    tier = raw.get("trust_tier", DEFAULT_TIER)
    return {
        "id": raw["id"],
        "category": category,
        "doc_type": doc_type_of(title, source_tier=tier),
        "title": title,
        "summary": [],
        "impact": None,
        "published_at": published_at,  # None이면 main.py에서 collected_at 날짜로 대체(SPEC §4 필드 규칙)
        "collected_at": _now_kst_iso(),
        "effective_date": None,  # L3 뉴스는 시행일 추출 대상이 아님(공식 소스가 담당)
        "source": {"name": raw.get("source_name"), "domain": raw.get("source_domain"), "tier": tier, "type": source_type},
        "trust_score": trust,
        "keyword_score": kw,
        "final_score": final_score(trust, kw, rec),
        "matched_keywords": raw.get("matched_keywords", []),
        "urls": {"news": raw.get("url"), "official": None},
        "law_meta": None,
        "attachments": None,
        "layer": "L3",
        "is_noise": raw.get("is_noise", False),
    }


# ── 14-1) 유사 기사 중복 제거 (SPEC-ADDENDUM-4.md §3, SPEC-ADDENDUM-5.md §5로 개선) ─
# "- 스트레이트뉴스" 같은 매체명 접미사, "[로컬 게시판/...]" 같은 대괄호 접두사가
# 어절 집합에 섞이면 유사도가 희석된다(ADDENDUM-5 §5-1 실측 확인) — 비교 전용으로
# 제목을 정제한다. 표시용 title은 절대 건드리지 않는다.
_MEDIA_SUFFIX_RE = re.compile(r"\s*[-–—|]\s*[^-–—|\s]{2,15}$")
# ↑ 매체명은 보통 공백 없는 한 단어 브랜드명(스트레이트뉴스·조세일보·CPA뉴스 등)이라
#   트레일링 세그먼트에 공백이 없을 때만 매체명 접미사로 본다. ADDENDUM-5 원안은
#   공백까지 허용해서 "법인세법 시행령 개정안 — 접대비 한도" 같은 제목의 "접대비
#   한도"(공백 포함, 2어절)까지 매체명으로 오인해 지워버리는 문제가 있었다(§5-4가
#   명시적으로 "묶이면 안 된다"고 한 바로 그 케이스) — 그래서 `\s`를 제외해 고쳤다.
_BRACKET_PREFIX_RE = re.compile(r"^\s*[\[\(【][^\]\)】]{1,30}[\]\)】]\s*")
_QUOTE_RE = re.compile(r"[\"'‘’“”`]")


def clean_title_for_compare(title: str) -> str:
    """중복 비교 전용 제목 정제(ADDENDUM-5 §5-2). 표시용 title은 건드리지 않는다.

    ","와 "·"는 여기서 지우지 않는다 — `extract_subject()`가 "남부발전, ..."의
    쉼표를 주체 경계로 써야 하는데, 이 함수를 먼저 거치기 때문이다(원안 코드는
    쉼표까지 공백으로 바꿔버려서 정작 자기 자신이 쓰는 §5-3 예시("남부발전, ...")의
    주체 추출을 깨뜨리는 문제가 있었다 — 실제로 걸려서 고침). 어차피
    `title_similarity()`의 어절 추출 정규식(`[가-힣A-Za-z0-9]+`)은 쉼표·가운뎃점을
    이미 구분자로 취급하므로 지우지 않아도 유사도 계산에는 차이가 없다.
    """
    t = title or ""
    t = _BRACKET_PREFIX_RE.sub("", t)
    t = _MEDIA_SUFFIX_RE.sub("", t)
    t = _QUOTE_RE.sub("", t)
    t = re.sub(r"[…、]", " ", t)
    return t.strip()


def title_similarity(a: str, b: str) -> float:
    """정제된 제목을 어절 단위로 쪼개 자카드 유사도 계산(ADDENDUM-5 §5-2)."""
    ta = set(re.findall(r"[가-힣A-Za-z0-9]+", clean_title_for_compare(a)))
    tb = set(re.findall(r"[가-힣A-Za-z0-9]+", clean_title_for_compare(b)))
    if not ta or not tb:
        return 0.0
    return len(ta & tb) / len(ta | tb)


def _core_keywords(title: str) -> set[str]:
    """조건 (c) 전용(ADDENDUM-5 §5-3 확장, 2026-09-14 사용자 지시). 정제된
    제목에서 HEADLINE_STOPWORDS를 뺀 2자 이상 어절만 남긴다 — extract_subject()가
    못 잡는(콤마로 시작하는 주체가 없는) 전국 단위 사건, 예: 법원 판결을 매체별
    리드 문장 차이와 무관하게 묶기 위한 핵심 키워드 집합이다."""
    tokens = re.findall(r"[가-힣A-Za-z0-9]+", clean_title_for_compare(title))
    return {t for t in tokens if len(t) >= 2 and t not in HEADLINE_STOPWORDS}


def extract_subject(title: str) -> str | None:
    """제목 앞부분의 주체명 추출(ADDENDUM-5 §5-3). "남부발전, ..." → "남부발전"."""
    t = clean_title_for_compare(title)
    m = re.match(r"^([가-힣A-Za-z0-9]{2,12})\s*[,·]", t)
    return m.group(1) if m else None


def _within_days(a_iso: str | None, b_iso: str | None, window: int) -> bool:
    if not a_iso or not b_iso:
        return False
    try:
        da, db = date.fromisoformat(a_iso), date.fromisoformat(b_iso)
    except ValueError:
        return False
    return abs((da - db).days) <= window


def dedupe_similar_news(items: list[dict]) -> list[dict]:
    """L3(뉴스)끼리만 정제된 제목 유사도로 병합한다(ADDENDUM-4 §3, ADDENDUM-5 §5로
    개선). L1/L2는 완전 일치만 중복 처리하는 기존 `dedupe()`가 이미 처리했으므로
    건드리지 않는다.

    같은 카테고리 안에서 다음 중 하나라도 만족하면 동일 사안으로 보고 병합한다
    (ADDENDUM-5 §5-3):
      (a) title_similarity(정제본) >= SIMILARITY_THRESHOLD(0.55) — 날짜 무관
      (b) extract_subject()가 서로 같고 + published_at이 SIMILARITY_DAY_WINDOW일
          이내 + title_similarity(정제본) >= SUBJECT_SIMILARITY_THRESHOLD(0.35).
          단, 그 주체가 기초자치단체(OO구/OO시/OO군, `_LOCAL_GOV_SUBJECT_RE`)면
          임계값을 LOCAL_GOV_SUBJECT_SIMILARITY_THRESHOLD(0.20)로 낮춘다
          (2026-09-02 사용자 지시 — 실측: "송파구, 신축주택 재산세 급증
          막는다…지방세법 시행령 개정 건의"(국제뉴스) vs "송파구, 신축주택
          과세표준 상한 적용 건의"(전매신문)가 주체는 일치해도 어절 유사도
          0.25로 기존 임계값 0.35에 못 미쳐 병합 안 됐다 — 지자체 뉴스는
          매체마다 리드 문장이 크게 갈려도 같은 사안일 가능성이 높다).
      (c) 두 제목 다 "주체, ..." 형태가 아니라 extract_subject()가 아예 못 잡을
          때만(조건 b의 영역을 건드리지 않기 위해 — 기업 주체는 임계값을
          일부러 엄격하게 유지하는 게 조건 b의 설계 의도다, 아래 실측 참고),
          published_at이 SIMILARITY_DAY_WINDOW일 이내 + _core_keywords()
          교집합이 CORE_KEYWORD_MIN_OVERLAP개 이상이면 병합한다(2026-09-14
          사용자 지시 — 실측: "부가세법 개정 전 포인트
          결제액 과세" 대법원 판결을 이데일리/한국경제/YTN이 각각 다른 리드로
          보도해 제목이 "주체, ..." 형태로 시작하지 않으니(b) extract_subject()가
          못 잡고, 전체 어절 유사도도 0.55에 못 미쳐(a) 3건이 안 묶였다. 전국
          단위 사건은 지자체처럼 임계값만 낮추면 무관한 기사끼리도 쉽게
          묶여서(예: "ESG 공시 로드맵" 관련 10여 개의 서로 다른 사안) 대신
          핵심 키워드 교집합 개수로 판단한다. subject_i가 있으면(예: "남부발전,
          ...") 조건 (c)를 건너뛴다 — 실측: "남부발전, 신축주택 재산세 급증
          막는다…지방세법 시행령 개정 건의" vs "남부발전, 신축주택 과세표준
          상한 적용 건의"는 핵심 키워드가 {남부발전,신축주택,건의}로 3개
          겹쳐 조건 (c)를 그대로 적용하면 기업 주체에 일부러 걸어둔 조건 (b)의
          엄격한 임계값(0.35)을 무력화한다).

    살아남는 대표 항목은 신뢰도(trust_score) 우선, 동률이면 final_score
    우선으로 고른다(2026-09-02 사용자 지시 — "신뢰도 높은 매체를 우선"; 기존엔
    final_score만 봐서 키워드 점수가 신뢰도보다 앞설 수 있었다). 남은 항목에
    `duplicate_count`/`duplicate_sources`를 기록한다("외 N건 보도" 표시용).

    2026-10-08: 묶음 안에 §1(규제성 게이트)을 통과하는 기사가 있으면 신뢰도·점수보다
    그쪽을 대표로 우선한다(`_pick_representative()`). 묶음 구성(누가 누구와 묶이는지)은
    그대로 두고 대표만 바꾼다. 실측: 대표가 신호 단어 없는 기사로 뽑혀 바로 다음 §1에서
    탈락하면서, 신호 단어가 있던 "…과징금 의결"(연합뉴스)·"…6개 개정안 순차 발의"까지
    묶음째 사라졌다(10/1~10/8 뉴스 54건 전멸).
    """
    return dedupe_similar_news_with_excluded(items)[0]


def _passes_regulatory_gate(item: dict) -> bool:
    """§1(규제성 게이트)을 통과하는지 — `apply_regulatory_gate()`와 같은 판정."""
    return _l3_gate_exempt(item) or has_regulatory_signal(item["title"])


def _pick_representative(group: list[dict]) -> dict:
    """묶음(앵커가 맨 앞, 신뢰도·점수 내림차순 정렬 상태)에서 대표를 고른다.
    앵커가 §1을 통과하면 앵커 그대로, 아니면 §1을 통과하는 첫 기사(= 그중 신뢰도·점수
    최고), 아무도 통과 못 하면 앵커."""
    if _passes_regulatory_gate(group[0]):
        return group[0]
    return next((it for it in group[1:] if _passes_regulatory_gate(it)), group[0])


def dedupe_similar_news_with_excluded(items: list[dict]) -> tuple[list[dict], list[dict]]:
    """`dedupe_similar_news()`와 같지만 병합돼 빠진 항목도 함께 돌려준다(EXCLUDED_LOG 기록용).
    빠진 항목에는 `excluded_reason`과 `merged_into`(살아남은 대표 제목)를 채운다."""
    news = [it for it in items if layer_of(it) == "L3"]
    others = [it for it in items if layer_of(it) != "L3"]

    by_cat: dict[str, list[dict]] = {}
    for it in news:
        by_cat.setdefault(it["category"], []).append(it)

    kept: list[dict] = []
    merged: list[dict] = []
    for cat_items in by_cat.values():
        cat_items = sorted(cat_items, key=lambda x: (-x.get("trust_score", 0), -x.get("final_score", 0)))
        absorbed: set[int] = set()
        for i, it in enumerate(cat_items):
            if i in absorbed:
                continue
            group = [it]
            subject_i = extract_subject(it["title"])
            subject_threshold = (
                LOCAL_GOV_SUBJECT_SIMILARITY_THRESHOLD
                if subject_i and _LOCAL_GOV_SUBJECT_RE.match(subject_i)
                else SUBJECT_SIMILARITY_THRESHOLD
            )
            keywords_i = _core_keywords(it["title"])
            for j in range(i + 1, len(cat_items)):
                if j in absorbed:
                    continue
                other = cat_items[j]
                sim = title_similarity(it["title"], other["title"])
                is_dup = sim >= SIMILARITY_THRESHOLD  # 조건 (a)
                if not is_dup and subject_i and subject_i == extract_subject(other["title"]):
                    if (sim >= subject_threshold
                            and _within_days(it.get("published_at"), other.get("published_at"), SIMILARITY_DAY_WINDOW)):
                        is_dup = True  # 조건 (b)
                if (not is_dup and not subject_i
                        and _within_days(it.get("published_at"), other.get("published_at"), SIMILARITY_DAY_WINDOW)
                        and len(keywords_i & _core_keywords(other["title"])) >= CORE_KEYWORD_MIN_OVERLAP):
                    is_dup = True  # 조건 (c)
                if is_dup:
                    absorbed.add(j)
                    group.append(other)
            rep = _pick_representative(group)
            if len(group) > 1:
                rest = [g for g in group if g is not rep]
                rep["duplicate_count"] = len(rest)
                rep["duplicate_sources"] = [rep["source"]["name"]] + [g["source"]["name"] for g in rest]
                merged.extend(dict(g, excluded_reason="excluded:similar_news_merged", merged_into=rep["title"])
                              for g in rest)
            kept.append(rep)
    return others + kept, merged


# ── 14-1b) §5 이후 순서로 옮긴 §1/§3 게이트 (2026-08-31 사용자 지시) ─────────
# main.build_data_json()에서 dedupe_similar_news() 다음, apply_category_caps()
# 이전에 호출한다. L1/L2(공식 소스)와 tier==1 뉴스는 기존 is_noise_l3와 같은
# 원칙으로 게이트를 면제한다.
def _l3_gate_exempt(item: dict) -> bool:
    """§1/§3 게이트 면제 대상인지. L1/L2(공식 소스) 또는 tier==1 뉴스면 면제."""
    return layer_of(item) != "L3" or item.get("source", {}).get("tier") == 1


def apply_regulatory_gate(items: list[dict]) -> tuple[list[dict], list[dict]]:
    """ADDENDUM-5 §1. "제도가 바뀌었다"는 신호 없는 L3 뉴스를 제외한다.
    2026-10-08: 다른 필터처럼 (통과, 제외)를 돌려준다 — 제외분을 EXCLUDED_LOG에 남기기 위함."""
    kept, excluded = [], []
    for it in items:
        if _passes_regulatory_gate(it):
            kept.append(it)
        else:
            excluded.append(dict(it, excluded_reason="excluded:no_regulatory_signal"))
    return kept, excluded


def apply_corporate_pr_filter(items: list[dict]) -> tuple[list[dict], list[dict]]:
    """ADDENDUM-5 §3. §1 통과분 중 타사 홍보성 보도를 제외한다.

    2026-09-02 사용자 지시로 (통과분, 제외분) 튜플 반환으로 변경(기존엔 리스트
    단독 반환) — 개별 기업 ESG 홍보(예: "지오영, 창사 첫 지속가능경영보고서
    발간")도 이 함수가 잡도록 CORPORATE_PR_KEYWORDS에 문구를 추가했는데,
    사용자가 이번 세션 신규 필터 전부에 EXCLUDED_LOG.md 기록을 요청해서
    맞춰 리팩터링했다(과다 필터링 검토용)."""
    kept, excluded = [], []
    for it in items:
        if _l3_gate_exempt(it) or not is_corporate_pr(it["title"]):
            kept.append(it)
        else:
            excluded.append(dict(it, excluded_reason="excluded:corporate_pr"))
    return kept, excluded


# ── 기관 내부 조직·인력 소식 제외 (2026-12-21 사용자 지시, `_config.ORG_BODY_WORDS` 주석) ──
# "증원"은 **어절 첫머리에서만** 인정한다. 실측 오탐 "윤리준법경영인증원"(…인증원 = 기관명)은
# 신호어 앞말이 길어서("…경영인") 오늘 만든 `_guarded_signal_hit()`(앞에 한글이 딱 한 글자만
# 붙은 모양)으로는 안 막힌다. "정원"도 같은 이유로 "총공사예정원가"(예정|원가)를 못 막아
# 아예 뺐다. 근거는 같다 — 앞 낱말의 끝 글자와 이어 붙어 생긴 일치다. 이력에서 진짜
# 사용("200명 증원", "특사경 증원폭")은 모두 어절 첫머리였다. 놓치는 것: "대폭증원"처럼
# 붙여 쓴 표기(이력에는 없음).
_ORG_STAFFING_RES = [
    re.compile(r"(?<![가-힣])증원"),                                          # (가)
    re.compile(r"전담\s*인력"),                                               # (가)
    re.compile(r"인력\s*(?:배분|충원|확충|확대)"),                             # (가)
    re.compile(r"\d[\d,]*\s*[인명](?:\s*안팎)?\s*(?:으로|로|까지)\s*확대"),       # (다)
    re.compile(r"\d\s*국\s*체제"),                                            # (라)
]


def is_org_staffing_news(title: str) -> bool:
    """기관 내부 조직·인력 소식인지(정원·전담인력·위원회 확대·국 체제 등). 제목만 본다.
    "감리 주기"·"주기 단축"(`ORG_STAFFING_EXCEPTIONS`)이 있으면 통과."""
    t = title or ""
    m = _match_text(t)
    if any(m.has(k) for k in ORG_STAFFING_EXCEPTIONS):
        return False
    if any(rx.search(t) for rx in _ORG_STAFFING_RES):
        return True
    return any(m.has(b) for b in ORG_BODY_WORDS) and any(m.has(v) for v in ORG_BODY_VERBS)  # (나)


def apply_org_staffing_filter(items: list[dict]) -> tuple[list[dict], list[dict]]:
    """#16(홍보성) 바로 뒤. 면제는 #16과 같은 `_l3_gate_exempt()`(L1/L2 공식 소스, tier 1 뉴스).
    기관이 스스로 낸 공식 자료는 조직 개편 공지라도 수집 단계(행사·인사 공지 필터)가 따로
    다루고, 이 필터가 겨냥한 것은 언론이 다룬 기관 편제 기사라서 #9~#16 언론 필터와 같은
    기준으로 맞췄다."""
    kept, excluded = [], []
    for it in items:
        if _l3_gate_exempt(it) or not is_org_staffing_news(it.get("title", "")):
            kept.append(it)
        else:
            excluded.append(dict(it, excluded_reason="excluded:org_staffing"))
    return kept, excluded


# ── 지자체 주체 뉴스 제외 (2026-09-02 사용자 지시, 2026-11-24 주체 기준으로 변경) ──
# `_LOCAL_GOV_SUBJECT_RE`는 #8 유사 기사 병합(기초지자체 임계값)과 #11 공적 주체
# 판정에서 쓴다 — 이 필터(#14)의 주체 판정은 `local_gov_lead_subject()`.
_LOCAL_GOV_SUBJECT_RE = re.compile(r"^[가-힣]{1,8}(?:구|시|군)$")
# 제목 맨 앞 "주체, …"(쉼표형) 또는 "주체 "…""(따옴표형). 따옴표를 지우는
# clean_title_for_compare()/extract_subject()를 거치면 따옴표형을 못 잡으므로
# 원 제목(앞 말머리만 뗀 것)에 직접 맞춘다.
_LEAD_SUBJECT_RE = re.compile(r"^([가-힣]{2,10})\s*(?:,|[\"'‘’“”「『])")


def local_gov_lead_subject(title: str) -> str | None:
    """제목 맨 앞 주체가 지자체(`LOCAL_GOV_NAMES`)면 그 이름, 아니면 None.
    "인천시, …" / 서울시 "…" / "[인천] 인천시 "…"" → 지자체.
    "국세청, 서울시와 협력…"처럼 지자체가 제목 중간에 나오면 주체가 아니다."""
    t = _BRACKET_PREFIX_RE.sub("", title or "").strip()
    m = _LEAD_SUBJECT_RE.match(t)
    return m.group(1) if m and m.group(1) in LOCAL_GOV_NAMES else None


def is_local_gov_petition(title: str) -> bool:
    """제목 맨 앞 주체가 광역·기초 지자체면 동사와 상관없이 True.
    9/2 원안은 건의/촉구/요구/요청/요망이 붙은 기초지자체 기사만 잡았는데, 동사가
    목록에 없는 서울시 "친환경버스 부가세 면제 유지해 달라"(11/5) 등이 통과했다.
    2026-11-24 사용자 지시: 동사 목록을 늘리지 말고 주체로 판단할 것 — 지자체가
    주체로 내는 세제 기사는 건의·공동대응·자체 시책이고, 실제로 우리에게 적용되는
    법령·조례 개정은 공식(L1/L2) 소스로 들어온다(이 필터는 L3 전용)."""
    return local_gov_lead_subject(title) is not None


def apply_local_gov_petition_filter(items: list[dict]) -> tuple[list[dict], list[dict]]:
    """L3 전용(공식 소스가 "건의" 단계 뉴스를 낼 일은 없음)."""
    kept, excluded = [], []
    for it in items:
        if _l3_gate_exempt(it) or not is_local_gov_petition(it.get("title", "")):
            kept.append(it)
        else:
            excluded.append(dict(it, excluded_reason="excluded:local_gov_petition"))
    return kept, excluded


# ── 해외 전용 뉴스 제외 (2026-09-02 사용자 지시) ────────────────────────────
def _host_of(domain: str | None) -> str:
    """source.domain은 "https://brunch.co.kr"처럼 스킴·경로가 붙어 오기도 한다 — 호스트만."""
    u = (domain or "").strip()
    if "://" not in u:
        u = "//" + u
    host = (urlparse(u).hostname or "").lower()
    return host[4:] if host.startswith("www.") else host


def _domain_in(domain: str | None, domains: list[str]) -> bool:
    host = _host_of(domain)
    return bool(host) and any(host == d or host.endswith("." + d) for d in domains)


def _is_foreign_news_domain(domain: str | None) -> bool:
    # 2026-10-29: 예전엔 문자열 그대로 endswith로 봐서 "https://x.tradingview.com/경로"는 못 잡았다.
    if _domain_in(domain, FOREIGN_NEWS_DOMAINS):
        return True
    # 2026-10-29: 국가 도메인(.vn·.id·.jp …)은 목록 없이 해외 매체로 본다(`GENERIC_USE_CCTLDS` 제외).
    tld = _host_of(domain).rsplit(".", 1)[-1]
    return len(tld) == 2 and tld.isalpha() and tld not in GENERIC_USE_CCTLDS


def is_foreign_news_only(title: str, domain: str | None = None) -> bool:
    """해외 도메인이거나(예: fr.tradingview.com), 제목에 美/미국/EU/FASB/SEC가
    있으면서 국내 도입 맥락(APPLICABILITY.foreign_exception_context — 기존
    "해외기준" 게이트와 같은 목록 재사용)이 없으면 제외 대상.

    IASB는 트리거 목록(FOREIGN_NEWS_SIGNALS)에 없다 — ADDENDUM-7 §3(안 A)이
    IASB/ISSB를 doc_type="해외기준"으로 유지·분류하기로 이미 결정했고
    (`is_foreign_standard()` 참고), 여기서 완전 제외하면 그 결정과 충돌한다.
    실측: "서클 CEO 美 디지털자산 회계기준 개정"(국내 도입 언급 없음).

    2026-12-22: 주체 자리가 `FOREIGN_SUBJECT_COUNTRIES` 국가("스위스 의회, …")여도 해외로 본다
    (`is_foreign_subject()`). FOREIGN_NEWS_SIGNALS는 지금처럼 제목 어디든 본다. 국내 도입 맥락
    예외는 둘 다 똑같이 적용한다.
    """
    if _is_foreign_news_domain(domain):
        return True
    t = _match_text(title)
    if not (any(t.has(k) for k in FOREIGN_NEWS_SIGNALS) or is_foreign_subject(title)):
        return False
    return not any(t.has(k) for k in APPLICABILITY["foreign_exception_context"])


_FOREIGN_SUBJECT_SET = frozenset(FOREIGN_SUBJECT_COUNTRIES)


def is_foreign_subject(title: str) -> bool:
    """2026-12-22: "주체, …" 제목의 주체 첫 낱말이 `FOREIGN_SUBJECT_COUNTRIES`와 정확히 일치하면 True.

    주체 자리에서만 본다(`_config.FOREIGN_SUBJECT_COUNTRIES` 주석 — 제목 어디든 보면 "日은 …
    내놨다"·"대중국"·"中企"·"아시아경제"가 걸린다). 주체가 없는 제목은 국가명으로 시작해도 False.
    양자 조세조약 예외는 필요 없다 — "한-독일"·"한·독일"은 주체 정규식이 "-"·"·"를 받지 않아
    주체 첫 낱말이 될 수 없다."""
    subject = extract_actor_subject(title)
    return bool(subject) and subject.split()[0] in _FOREIGN_SUBJECT_SET


def is_foreign_tax_news(category: str, title: str) -> bool:
    """2026-11-20: tax 항목 중 외국 세제 기사(제목에 `FOREIGN_TAX_COUNTRIES` 국가·지역 이름).
    "국내 진출기업" 맥락이 있어도 제외한다(현지 세무는 현지 법인 업무). 한국과의 양자
    조세조약("한-베트남 …")은 예외. 해외 뉴스 필터(`is_foreign_news_only`)와는 별개다."""
    if category != "tax":
        return False
    t = title or ""
    tl = t.lower()
    for name in FOREIGN_TAX_COUNTRIES:
        start = tl.find(name.lower())
        while start != -1:
            before = t[max(0, start - 3):start]
            if not any(before.endswith(p) for p in FOREIGN_TAX_BILATERAL_PREFIXES):
                return True
            start = tl.find(name.lower(), start + 1)
    return False


def apply_foreign_tax_filter(items: list[dict]) -> tuple[list[dict], list[dict]]:
    """전 계층, tax만. `is_foreign_tax_news()` 참고."""
    kept, excluded = [], []
    for it in items:
        if not is_foreign_tax_news(it.get("category", ""), it.get("title", "")):
            kept.append(it)
        else:
            excluded.append(dict(it, excluded_reason="excluded:foreign_tax"))
    return kept, excluded


def is_other_industry_tax(title: str) -> bool:
    """2026-11-27: 당사 업종과 무관한 산업 전용 세제 기사("전기차 생산세액공제 …").
    제목에 `OTHER_INDUSTRY_TAX_INDUSTRIES` 산업명과 `OTHER_INDUSTRY_TAX_MEASURES` 세제 단어가
    같이 있으면 True. 업종 무관 세제(`OTHER_INDUSTRY_TAX_GENERAL_MEASURES`)나 당사 업종
    (`OUR_INDUSTRY_KEYWORDS`)이 제목에 있으면 False. 카테고리·계층 무관."""
    t = _match_text(title or "")
    if not any(t.has(k) for k in OTHER_INDUSTRY_TAX_INDUSTRIES):
        return False
    if not any(t.has(k) for k in OTHER_INDUSTRY_TAX_MEASURES):
        return False
    if any(t.has(k) for k in OTHER_INDUSTRY_TAX_GENERAL_MEASURES + OUR_INDUSTRY_KEYWORDS):
        return False
    return True


def is_industry_tax_program(title: str) -> bool:
    """2026-12-04: 특정 산업 전용 세제를 제도명으로 잡는다("국내생산세액공제" 등,
    `INDUSTRY_TAX_PROGRAMS`). 업종 규칙(`is_other_industry_tax`)과 예외는 같고, 조치 단어는
    요구하지 않는다(제도명 자체가 세제)."""
    t = _match_text(title or "")
    if not any(t.has(k) for k in INDUSTRY_TAX_PROGRAMS):
        return False
    if any(t.has(k) for k in OTHER_INDUSTRY_TAX_GENERAL_MEASURES + OUR_INDUSTRY_KEYWORDS):
        return False
    return True


def apply_industry_tax_program_filter(items: list[dict]) -> tuple[list[dict], list[dict]]:
    """전 계층. `is_industry_tax_program()` 참고. #2-2(업종) 다음에 돈다 — 둘 다 걸리는 기사는
    기존처럼 `other_industry_tax`로 남는다."""
    kept, excluded = [], []
    for it in items:
        if not is_industry_tax_program(it.get("title", "")):
            kept.append(it)
        else:
            excluded.append(dict(it, excluded_reason="excluded:industry_tax_program"))
    return kept, excluded


def apply_other_industry_tax_filter(items: list[dict]) -> tuple[list[dict], list[dict]]:
    """전 계층. `is_other_industry_tax()` 참고."""
    kept, excluded = [], []
    for it in items:
        if not is_other_industry_tax(it.get("title", "")):
            kept.append(it)
        else:
            excluded.append(dict(it, excluded_reason="excluded:other_industry_tax"))
    return kept, excluded


def apply_foreign_news_filter(items: list[dict]) -> tuple[list[dict], list[dict]]:
    """L3 전용 — 공식 소스(L1/L2)가 해외 도메인이거나 국내 도입 맥락 없이 미국/
    EU 규제만 다룰 일은 없다."""
    kept, excluded = [], []
    for it in items:
        domain = (it.get("source") or {}).get("domain")
        if _l3_gate_exempt(it) or not is_foreign_news_only(it.get("title", ""), domain):
            kept.append(it)
        else:
            excluded.append(dict(it, excluded_reason="excluded:foreign_news"))
    return kept, excluded


# ── 블로그·커뮤니티 도메인 제외 (2026-10-29 사용자 지시, `_config.BLOG_COMMUNITY_DOMAINS`) ─
def is_blog_community(domain: str | None) -> bool:
    return _domain_in(domain, BLOG_COMMUNITY_DOMAINS)


def apply_excluded_ids_filter(items: list[dict],
                              excluded_ids: dict[str, str] | None = None) -> tuple[list[dict], list[dict]]:
    """2026-10-30: `data/excluded_ids.yml`에 적힌 id를 전 계층에서 뺀다. 이유는 로그 비고 칸."""
    ids = EXCLUDED_IDS if excluded_ids is None else excluded_ids
    kept, excluded = [], []
    for it in items:
        if it.get("id") in ids:
            excluded.append(dict(it, excluded_reason="excluded:manual_id",
                                 excluded_note=ids[it["id"]] or None))
        else:
            kept.append(it)
    return kept, excluded


def apply_blog_community_filter(items: list[dict]) -> tuple[list[dict], list[dict]]:
    """L3 전용(tier 무관 — 블로그가 tier 1일 일은 없다). 중복 병합 전에 빼서 대표로 뽑히지 않게."""
    kept, excluded = [], []
    for it in items:
        domain = (it.get("source") or {}).get("domain")
        if layer_of(it) == "L3" and is_blog_community(domain):
            excluded.append(dict(it, excluded_reason="excluded:blog_community"))
        else:
            kept.append(it)
    return kept, excluded


# ── 자기 조직 내부 활동 제외 (2026-10-29 사용자 지시, `_config.INTERNAL_*`) ────────
def is_internal_activity(title: str) -> bool:
    """제목에 내부 인원(직원·공무원·임직원 …)과 교육·연수가 같이 있으면 그 조직 안의 일.
    주체(공적 기관/기업)는 따지지 않는다. 의무화·개정안·입법예고 등 제도 신호가 있으면 통과."""
    t = _match_text(title)
    if not any(t.has(k) for k in INTERNAL_AUDIENCE_KEYWORDS):
        return False
    if not any(t.has(k) for k in INTERNAL_TRAINING_KEYWORDS):
        return False
    return not any(t.has(k) for k in INTERNAL_ACTIVITY_OVERRIDE)


def apply_internal_activity_filter(items: list[dict]) -> tuple[list[dict], list[dict]]:
    """L3 전용 — `_l3_gate_exempt()`로 L1/L2·tier==1 뉴스는 면제."""
    kept, excluded = [], []
    for it in items:
        if _l3_gate_exempt(it) or not is_internal_activity(it.get("title", "")):
            kept.append(it)
        else:
            excluded.append(dict(it, excluded_reason="excluded:internal_activity"))
    return kept, excluded


def apply_company_event_filter(items: list[dict]) -> list[dict]:
    """ADDENDUM-7 §1. §5 처리순서 7번 — 규제성 게이트(6) 다음, 홍보성 제외(8) 이전에
    호출한다(main.py). `_l3_gate_exempt()`로 L1/L2·tier==1 뉴스는 그대로 면제한다.
    """
    return apply_company_event_filter_with_excluded(items)[0]


def apply_company_event_filter_with_excluded(items: list[dict]) -> tuple[list[dict], list[dict]]:
    """`apply_company_event_filter()`와 같지만 제외분도 돌려준다(2026-10-29, EXCLUDED_LOG용)."""
    kept, excluded = [], []
    for it in items:
        if _l3_gate_exempt(it) or not is_company_event(it["title"]):
            kept.append(it)
        else:
            excluded.append(dict(it, excluded_reason="excluded:company_event"))
    return kept, excluded


# ── 언론 발행일 상한 (2026-10-14 사용자 지시, `_config.NEWS_MAX_AGE_DAYS`) ─────
def apply_news_age_limit(items: list[dict], today: date | None = None) -> tuple[list[dict], list[dict]]:
    """L3 중 발행일이 `NEWS_MAX_AGE_DAYS`일보다 오래된 기사를 뺀다. 공식(L1/L2)은 대상 아님."""
    base = today or datetime.now(timezone(timedelta(hours=9))).date()
    kept, excluded = [], []
    for it in items:
        old = False
        if layer_of(it) == "L3":
            try:
                d = date.fromisoformat((it.get("published_at") or "")[:10])
                old = (base - d).days > NEWS_MAX_AGE_DAYS
            except ValueError:
                pass
        if old:
            excluded.append(dict(it, excluded_reason="excluded:news_too_old"))
        else:
            kept.append(it)
    return kept, excluded


# ── 기업이 주체인 자사 활동 소식 제외 (2026-10-14 사용자 지시) ─────────────
# `_config.SELF_ACTIVITY_*` 주석 참고. 주체 추출은 §5의 `extract_subject()`와 따로 둔다 —
# 두 어절("에머슨 일렉트릭")·한자("지역난방公")까지 잡고 구분자는 쉼표만 쓴다("·"는 "대출
# 인지세·전산용역…"처럼 나열에 쓰여 오탐). §5 중복 제거 동작은 바꾸지 않는다.
_ACTOR_SUBJECT_RE = re.compile(r"^([가-힣A-Za-z0-9一-龥&]{1,15}(?:\s[가-힣A-Za-z0-9一-龥&]{1,15})?)\s*,")
_PUBLIC_ABBREV_RE = re.compile(SELF_ACTIVITY_PUBLIC_ABBREV_RE)
_NON_ENTITY_RE = re.compile(SELF_ACTIVITY_NON_ENTITY_RE, re.IGNORECASE)


def extract_actor_subject(title: str) -> str | None:
    """"주체, …" 형태 제목의 주체. 없으면 None."""
    m = _ACTOR_SUBJECT_RE.match(clean_title_for_compare(title))
    return m.group(1) if m else None


def is_public_or_non_entity_subject(subject: str) -> bool:
    """공적 주체(기관·직함·지자체·위원회 약칭·정당), 업계 전체, 기관투자자·거버넌스 단체,
    또는 법령·기준명이면 True."""
    s = subject.replace(" ", "")
    return (s in SELF_ACTIVITY_STAKEHOLDERS
            or s.startswith(tuple(SELF_ACTIVITY_PARTY_PREFIXES))
            or s.endswith(tuple(SELF_ACTIVITY_COLLECTIVE_SUFFIXES))
            or s.endswith(tuple(SELF_ACTIVITY_PUBLIC_SUFFIXES))
            or bool(_PUBLIC_ABBREV_RE.match(s))
            or bool(_LOCAL_GOV_SUBJECT_RE.match(s))
            or bool(_NON_ENTITY_RE.search(s)))


_ABBREV_ANY_LEN_RE = re.compile(SELF_ACTIVITY_ABBREV_ANY_LEN_RE)
_POLITICAL_BLOC_RE = re.compile(SELF_ACTIVITY_POLITICAL_BLOC_RE)
_COUNTRY_NAMES = frozenset(FOREIGN_TAX_COUNTRIES) | frozenset(FOREIGN_NEWS_SIGNALS) | _FOREIGN_SUBJECT_SET


def _subject_is_not_company(title: str, subject: str) -> str | None:
    """2026-12-15(12-12 점검 E): 공적 주체 이름 목록에 없어도 기업이 아닌 주체. 해당하면 그 이유.

    `_config.SELF_ACTIVITY_ABBREV_ANY_LEN_RE` 주석 참고 — 이름을 더하지 않고 구조로 본다."""
    s = subject.replace(" ", "")
    first = subject.split()[0]
    if _ABBREV_ANY_LEN_RE.match(s):
        return "abbrev"          # 회계기준위·개인정보위·국민권익위
    if _POLITICAL_BLOC_RE.match(s):
        return "political_bloc"  # 당정·여야
    if first in LOCAL_GOV_NAMES:
        return "local_gov"       # 경기도(도 단위는 _LOCAL_GOV_SUBJECT_RE 밖)·"용인시 건의"
    if first in _COUNTRY_NAMES:
        return "country"         # EU·베트남·美
    if any(matched_keywords(subject, c) for c in CATEGORIES):
        return "topic"           # ESG 공시·공급망 실사지침·조특법 개정안
    if SELF_ACTIVITY_BILL_SIGNAL in title:
        return "bill"            # 김주영, … 개정안 발의
    return None


def is_company_self_activity(title: str) -> bool:
    subject = extract_actor_subject(title)
    if not subject or is_public_or_non_entity_subject(subject):
        return False
    if _subject_is_not_company(title, subject):
        return False
    # 강한 제도 신호 오버라이드는 두지 않는다(`_config.SELF_ACTIVITY_*` 주석 참고).
    t = _match_text(title)
    return not any(t.has(k) for k in MANUFACTURING_ACCOUNTING_CONTEXT)  # §1-2 예외와 동일


def apply_company_self_activity_filter(items: list[dict]) -> tuple[list[dict], list[dict]]:
    """L3 전용 — `_l3_gate_exempt()`로 L1/L2·tier==1 뉴스는 면제."""
    kept, excluded = [], []
    for it in items:
        if _l3_gate_exempt(it) or not is_company_self_activity(it.get("title", "")):
            kept.append(it)
        else:
            excluded.append(dict(it, excluded_reason="excluded:company_self_activity"))
    return kept, excluded


# ── 논평성 기사(칼럼·사설류) 제외 (2026-09-15 사용자 지시) ──────────────────
# 실측: "[시선] '세 번째 IPO 도전은 다르다'...빗썸, K-IFRS 전환·내부통제 정비".
# 이 기사는 개별 기업(빗썸)의 IPO 준비 소식을 다룬 논평인데도 `is_company_event()`를
# 통과했다 — "IPO"(COMPANY_EVENTS)가 있어 일단 개별 기업 이벤트로 걸렸지만,
# 같은 제목에 "K-IFRS"(COMPANY_EVENT_STRONG_SIGNALS)가 있어 "회계기준 해설/적용
# 기사"로 오인해 오버라이드가 발동, 결과적으로 통과했다(§1-2 제조업 예외와도
# 무관 — MANUFACTURING_ACCOUNTING_CONTEXT 미매칭). 개별 기업 필터는 회사명이
# 제목 어디에 있는지는 애초에 보지 않고 키워드 조합만 보는 구조라, "회사명이
# 중간에 있어서" 못 잡은 게 아니라 "IPO/전환 같은 이벤트 키워드가 K-IFRS 같은
# 정책 키워드와 함께 나오면" 못 잡는 구조적 사각지대다. 말머리 태그("[시선]" 등)로만
# 드러나는 논평/의견 기사는 이런 키워드 조합과 무관하게 별도 게이트로 걸러야
# 한다 — 그래서 회사명 위치나 키워드가 아니라 대괄호 말머리 자체를 본다.
def is_opinion_piece(title: str) -> bool:
    """제목 말머리 대괄호가 논평·의견 기사 표기(OPINION_PREFIX_KEYWORDS)인지 판정.
    사실 전달 기사가 아니라 개인 의견이라 우리 용도(정책 변화 추적)에 안 맞는다.
    """
    m = _BRACKET_PREFIX_RE.match(title or "")
    if not m:
        return False
    prefix = _match_text(m.group(0))
    return any(prefix.has(k) for k in OPINION_PREFIX_KEYWORDS)


def apply_opinion_piece_filter(items: list[dict]) -> tuple[list[dict], list[dict]]:
    """L3 전용(공식 소스가 논평·칼럼을 낼 일은 없음) — `_l3_gate_exempt()`로
    L1/L2·tier==1 뉴스는 면제."""
    kept, excluded = [], []
    for it in items:
        if _l3_gate_exempt(it) or not is_opinion_piece(it.get("title", "")):
            kept.append(it)
        else:
            excluded.append(dict(it, excluded_reason="excluded:opinion_piece"))
    return kept, excluded


# ── 독자 대상 도서·교육 상품·행사 안내 제외 (2026-11-05 사용자 지시, `_config.READER_*`) ──
def _alt(words: list[str]) -> str:
    # 한 글자 머리("책")는 앞에 한글이 붙으면 다른 낱말이다("정책").
    return "|".join((r"(?<![가-힣])" if len(w) == 1 else "") + re.escape(w)
                    for w in sorted(words, key=len, reverse=True))


_READER_HEAD_RE = re.compile(
    "(" + _alt(READER_EVENT_HEADS + READER_BOOK_HEADS + READER_EDU_HEADS) + ")"
    r"(?:\s*(?:" + _alt(READER_HEAD_TAILS) + "))?" r"[\s.…!]*$")
# 주최 주체: 제목 맨 앞부터 첫 쉼표까지(따옴표·말줄임표가 끼면 주체가 아님). "한국회계기준원-한국환경산업기술원"처럼
# 공동 주최는 나눠서 전부 공적이어야 한다.
_READER_HOST_RE = re.compile(r"^([^,…'\"‘’“”『』「」]{1,40}?)\s*,")


def _reader_host_is_public(title: str) -> bool:
    # 따옴표를 지우면 "'KSSB 공시 의무화 시대, 무엇을…' 세미나"의 행사명 앞부분이 주체로 읽힌다 — 말머리만 뗀다.
    m = _READER_HOST_RE.match(_BRACKET_PREFIX_RE.sub("", title or ""))
    if not m:
        return False
    parts = [p.strip() for p in re.split(r"[-·‧]", m.group(1)) if p.strip()]
    return bool(parts) and all(is_public_or_non_entity_subject(p) for p in parts)


def reader_content_kind(title: str) -> str | None:
    """독자에게 내놓는 상품·행사 안내면 그 종류("bracket"/"edu"/"event"/"book"), 아니면 None.

    제목 맨 앞 말머리(READER_BRACKET_LABELS) 또는 제목 머리(매체명 앞 마지막 어구)로 판정한다.
    행사·도서는 주최·발간 주체가 공적 기관이면 None(제도 내용을 알리는 자리) — 교육 상품과 말머리는 주체 무관.
    """
    m = _BRACKET_PREFIX_RE.match(title or "")
    if m and any(_match_text(m.group(0)).has(k) for k in READER_BRACKET_LABELS):
        return "bracket"
    h = _READER_HEAD_RE.search(clean_title_for_compare(title))
    if not h:
        return None
    head = h.group(1)
    if head in READER_EDU_HEADS:
        return "edu"
    if _reader_host_is_public(title):
        return None
    return "event" if head in READER_EVENT_HEADS else "book"


def apply_reader_content_filter(items: list[dict]) -> tuple[list[dict], list[dict]]:
    """L3 전용 — `_l3_gate_exempt()`로 L1/L2·tier==1 뉴스는 면제."""
    kept, excluded = [], []
    for it in items:
        kind = None if _l3_gate_exempt(it) else reader_content_kind(it.get("title", ""))
        if kind is None:
            kept.append(it)
        else:
            excluded.append(dict(it, excluded_reason="excluded:reader_content", excluded_note=kind))
    return kept, excluded


# ── 14-2) 공식 항목에 관련 뉴스 연결 (SPEC-ADDENDUM-4.md §4) ────────────────
_ORG_NAME_STOPWORDS = {
    "금융위원회", "국세청", "재정경제부", "기획재정부", "한국회계기준원", "금융감독원",
    "국가법령정보센터", "한국공인회계사회", "내부회계관리제도운영위원회",
}


def extract_core_phrase(title: str) -> str | None:
    """공식 제목에서 기관명을 지우고 남는 어절 중 앞쪽 2~4어절을 "핵심 명사구"
    후보로 삼는다(§4 "핵심 명사구 추출"). 형태소 분석 없는 실용적 근사치다.
    """
    words = [w for w in re.split(r"\s+", (title or "").strip()) if w and w not in _ORG_NAME_STOPWORDS]
    if len(words) < 2:
        return None
    return " ".join(words[:4])


def attach_related_news(items: list[dict]) -> list[dict]:
    """L1/L2 공식 항목에 관련 L3 기사를 최대 `RELATED_NEWS_MAX`건 붙이고
    (`related_news` 필드), 그렇게 붙은 L3 항목은 피드에서 중복 노출하지 않도록
    반환 리스트에서 뺀다(§4 "부수 효과"). `finalize_item()` 이전(= `layer` 필드가
    아직 남아있는) item 리스트를 받아야 한다.

    매칭 조건: 같은 카테고리 + published_at 차이 `RELATED_NEWS_DAY_WINDOW`일 이내 +
    (title_similarity >= `RELATED_NEWS_MIN_SIMILARITY` 또는 핵심 명사구 포함).
    """
    return attach_related_news_with_excluded(items)[0]


def attach_related_news_with_excluded(items: list[dict]) -> tuple[list[dict], list[dict]]:
    """`attach_related_news()`와 같지만 공식 카드로 흡수돼 피드에서 빠진 뉴스도 돌려준다
    (2026-10-29, EXCLUDED_LOG용 — `merged_into`는 붙은 공식 항목 제목)."""
    official = [it for it in items if layer_of(it) in ("L1", "L2", "L1_comprehensive")]
    news = [it for it in items if layer_of(it) == "L3"]

    used_ids: set[str] = set()
    attached_to: dict[str, str] = {}
    for off in official:
        core = extract_core_phrase(off["title"])
        candidates = []
        for n in news:
            if n["id"] in used_ids:
                continue
            if n["category"] != off["category"]:
                continue
            if not _within_days(off.get("published_at"), n.get("published_at"), RELATED_NEWS_DAY_WINDOW):
                continue
            sim = title_similarity(off["title"], n["title"])
            phrase_hit = bool(core) and _norm(core) in _norm(n["title"])
            if sim >= RELATED_NEWS_MIN_SIMILARITY or phrase_hit:
                candidates.append(n)
        candidates.sort(key=lambda n: -n.get("final_score", 0))
        top = candidates[:RELATED_NEWS_MAX]
        off["related_news"] = [
            {
                "title": n["title"],
                "source": n["source"]["name"],
                "url": n["urls"]["news"],
                "published_at": n["published_at"],
            }
            for n in top
        ]
        used_ids.update(n["id"] for n in top)
        attached_to.update((n["id"], off["title"]) for n in top)

    kept = [it for it in items if not (layer_of(it) == "L3" and it["id"] in used_ids)]
    excluded = [dict(it, excluded_reason="excluded:related_news_attached",
                     excluded_note=f"→ 관련 보도로 붙음: {attached_to[it['id']]}")
                for it in items if layer_of(it) == "L3" and it["id"] in used_ids]
    return kept, excluded


# ── 15) 최종 스키마 필드 화이트리스트 (SPEC.md §4 + ADDENDUM-2 stage + ADDENDUM §4-3 attachments
#         + ADDENDUM-4 §2 is_static/date_estimated, §3 duplicate_*, §4 related_news) ──────
# layer/is_noise/_body 등은 파이프라인 내부용이라 최종 JSON에는 안 나간다.
ITEM_FIELDS = [
    "id", "category", "doc_type", "stage", "title", "summary", "impact",
    "published_at", "collected_at", "effective_date", "source",
    "trust_score", "keyword_score", "final_score", "matched_keywords",
    "urls", "law_meta", "attachments",
    "is_static", "date_estimated", "duplicate_count", "duplicate_sources", "related_news",
    "is_meeting_schedule", "ai_generated", "revision_reason", "is_roadmap_estimate",
    "effective_date_note", "replied_at", "disclosed_at", "attachment_text", "hidden_reason",
    "first_seen_at",  # 2026-10-29: main.stamp_first_seen()이 채운다(finalize 시점엔 None)
]

# 2026-09-02 사용자 지시: KSSB 자발적용 기준서(doc_type="자발적용")는 자체
# 시행일이 없어 캘린더(schedules[])에 아예 안 떴다 — data/esg_roadmap.yml의
# 1차 마일스톤 날짜를 finalize_item()에서 채운다(단일 지점 원칙, 위
# 논의자료/해외기준 재분류와 같은 이유). 프로세스 수명 동안 재사용.
_ESG_ROADMAP = _esg_roadmap.load()

# 2026-09-02 사용자 지시: docs/EFFECTIVE_DATE_GAPS.md에 남아있던 FSS(금감원)
# 항목 중, 첨부파일(HWP/PDF)이라 자동 추출은 안 되지만 본문에 "OO.1.1일 이후
# 시작되는 사업연도부터 적용"류 문구가 있는 걸 원문에서 직접 확인한 것만
# 수동 등록한다. 당사가 12월 결산이라 "N년 개시 사업연도"를 "N-01-01"로
# 매핑했다 — 이건 특정 날짜가 아니라 회계연도 기준 근사치이므로,
# effective_date_note에 원문 표현을 그대로 남겨 캘린더에서 "확정 시행일"과
# 성격이 다르다는 걸 알 수 있게 한다(schedules.py의 _description_of() 참고).
# 본문에서 이 패턴을 못 찾은 항목(가이드라인 8d42db70, FAQ 6b80af08)은 그대로
# EFFECTIVE_DATE_GAPS.md에 남겨뒀다 — 억지로 끼워맞추지 않음.
_FISCAL_YEAR_EFFECTIVE_DATES = {
    "9204a2cb8d4f8a52": ("2024-01-01", "적용: 2024.1.1 이후 개시 사업연도부터"),
    "1a46fa331b9cd907": ("2024-01-01", "적용: 2024.1.1 이후 개시 사업연도부터"),
    "69c2d4668fe23175": ("2024-01-01", "적용: 2024.1.1 이후 개시 사업연도부터"),
    "2d985b567a9e6d86": ("2024-01-01", "적용: 2024.1.1 이후 개시 사업연도부터(24사업연도는 경과조치로 기존 제도 적용 가능)"),
}


def has_fiscal_year_override(item_id: str) -> bool:
    """이 id가 _FISCAL_YEAR_EFFECTIVE_DATES에 수동 등록돼 있는지. 어댑터(예:
    fss.py의 B2)가 수집 시점에 `_gap_log.record()`를 호출할지 판단할 때 쓴다 —
    이미 사람이 원문을 확인해 effective_date를 채운 항목까지 "검토 필요"
    목록에 계속 남으면 안 되므로(2026-09-02 실측: 안 걸러서 EFFECTIVE_DATE_
    GAPS.md가 그대로였던 버그), 여기서 한 번 걸러준다.
    """
    return item_id in _FISCAL_YEAR_EFFECTIVE_DATES


# 2026-10-20: 기본 노출 제외 사유 — 메일 신규(notify_mail)와 화면 기본 조회(app.js)가
# 같은 판정을 쓰도록 한 곳에서 정한다(전엔 메일·화면 규칙이 따로 놀아 "메일엔 왔는데 화면엔
# 없음"이 반복됐다). 메일은 사유가 있으면 항상 빼고, 화면은 사유별로 다시 보는 방법이 있다
# (static: 기간을 90일 넘게 넓히면, foreign: 문서종류 직접 선택 시, meeting: 화면도 항상 제외 — 10/29).
# 논의자료는 사유가 아니다 — 메일·화면 모두 보낸다/보인다(사용자 결정: 요약은 나중에 수동).
HIDDEN_REASONS = ("static", "foreign", "meeting")

# 2026-11-13 사용자 지시: 회의 안건 제목에 기준서 제·개정 문안이 걸려 있으면 회의 예정이어도
# 숨기지 않는다(예: "제11회 회계기준위원회(K-IFRS 제1119호 제정안 …)"). 제목만 본다 —
# 주요일정(C)은 첨부파일명을 수집하지 않는다(kasb.py 모듈 docstring, 2026-08-26 결정).
MEETING_UNHIDE_TITLE_KEYWORDS = ("제정안", "개정안", "공개초안")


def feed_hidden_reason(item: dict) -> str | None:
    if item.get("is_static"):
        return "static"
    if item.get("doc_type") == "해외기준":
        return "foreign"
    if item.get("is_meeting_schedule"):  # 위원회 회의 예정 공지 — 의결 자료가 나오면 그게 소식
        title = item.get("title") or ""
        if any(k in title for k in MEETING_UNHIDE_TITLE_KEYWORDS):
            return None
        return "meeting"
    return None


def finalize_item(item: dict) -> dict:
    """stage를 계산해 채우고, published_at 결측 시 collected_at 날짜로 대체하고
    (SPEC §4 필드 규칙), 신규 필드(is_static/date_estimated/duplicate_*/related_news)에
    기본값을 채운 뒤, 허용된 필드만 남겨 최종 스키마 모양으로 만든다.

    doc_type이 여기서 최종 확정된다 — `doc_type_of()`로 판정됐든 어댑터가
    하드코딩했든(예: kasb.py fetch_qna()의 "질의회신" 고정) 상관없이, 여기서
    한 번 더 `is_discussion_material()`을 걸어 "논의자료"로 재분류한다(2026-08-28
    사용자 피드백 — 모든 경로에 일관되게 적용하기 위한 단일 지점). ADDENDUM-7 §3
    (안 A)의 `is_foreign_standard()`도 같은 지점에서 "해외기준"으로 재분류한다 —
    두 조건이 동시에 걸리면(드묾) 해외기준 쪽을 최종값으로 둔다.
    """
    out = {k: item.get(k) for k in ITEM_FIELDS}
    doc_type = item.get("doc_type")
    if is_discussion_material(item.get("title", "")):
        doc_type = "논의자료"
    if is_foreign_standard(item.get("title", "")):
        doc_type = "해외기준"
    out["doc_type"] = doc_type
    out["stage"] = compute_stage(doc_type)
    if not out["published_at"]:
        out["published_at"] = item["collected_at"][:10]
    out["is_static"] = bool(item.get("is_static", False))
    out["date_estimated"] = bool(item.get("date_estimated", False))
    out["is_meeting_schedule"] = bool(item.get("is_meeting_schedule", False))
    out["ai_generated"] = bool(item.get("ai_generated", False))
    out["duplicate_count"] = int(item.get("duplicate_count") or 0)
    out["duplicate_sources"] = item.get("duplicate_sources") or []
    out["related_news"] = item.get("related_news") or []
    out["hidden_reason"] = feed_hidden_reason(out)
    # KSSB 자발적용 기준서에 로드맵 1차 마일스톤 날짜를 채운다. 이미 실제
    # effective_date가 있으면(향후 다른 소스가 채울 수도 있으니) 덮어쓰지
    # 않는다 — is_roadmap_estimate는 "이 effective_date가 확정이 아니라
    # 로드맵 추정"이라는 뜻이라, 실제 시행일이 생기면 이 플래그 없이 그
    # 값을 써야 한다.
    out["is_roadmap_estimate"] = False
    if doc_type == "자발적용" and not out.get("effective_date"):
        milestones = _ESG_ROADMAP.get("milestones") or []
        roadmap_date = milestones[0].get("date") if milestones else None
        if roadmap_date:
            out["effective_date"] = roadmap_date
            out["is_roadmap_estimate"] = True
    # 사업연도 기준 근사 시행일(위 _FISCAL_YEAR_EFFECTIVE_DATES 참고) — 이미
    # 실제 effective_date가 있으면 덮어쓰지 않는다(다른 소스가 정확한 날짜를
    # 채웠다면 그게 우선).
    out["effective_date_note"] = None
    fiscal = _FISCAL_YEAR_EFFECTIVE_DATES.get(item.get("id"))
    if fiscal and not out.get("effective_date"):
        out["effective_date"], out["effective_date_note"] = fiscal
    return out
