# -*- coding: utf-8 -*-
"""같은 기사가 id만 달라 메일에 두 번 나가는 것 막기 (2026-12-09).

실측 사례(docs/REPORT.md 2026-12-09)를 그대로 쓴다: 더퍼블릭(일반판 ↔ AMP, 같은 메일),
직썰(구글 AMP → 다음 날 네이버 일반판, 네이버 제목 잘림 유사도 0.83), 머니투데이(날짜 경로 변경),
한경(magazine. ↔ www., 제목 한 단어 수정 0.82). 그리고 묶이면 안 되는 것: 일간NTN [국세 예규]
연재 회차들, 회계사회 2분기 ↔ 3분기 안내(0.70), 다른 매체의 같은 제목, 창(7일) 밖.
"""
import json
from datetime import date, datetime

import pytest

from sources import _sent_log as sl
from sources import notify_mail as nm


def _news(i, title, url, domain=None, published_at="2026-12-08"):
    return {"id": i, "category": "esg", "title": title, "summary": [], "impact": None,
            "published_at": published_at, "urls": {"news": url, "official": None},
            "source": {"name": "x", "type": "news", "tier": 5, "domain": domain or url}}


def _key(date_s, url, title, domain=None):
    it = _news("k", title, url, domain)
    return {"date": date_s, "domain": sl.article_domain(it), "title": title}


TODAY = date(2026, 12, 9)


class TestDomain:
    @pytest.mark.parametrize("host,expected", [
        ("www.mk.co.kr", "mk.co.kr"), ("stock.mk.co.kr", "mk.co.kr"),
        ("magazine.hankyung.com", "hankyung.com"), ("www.hankyung.com", "hankyung.com"),
        ("thepublic.kr", "thepublic.kr"), ("www.thepublic.kr", "thepublic.kr"),
        ("mobile.newsis.com", "newsis.com"), ("WWW.INTN.CO.KR", "intn.co.kr"), ("", ""),
    ])
    def test_registrable_domain(self, host, expected):
        assert sl.registrable_domain(host) == expected

    def test_google_rss_link_falls_back_to_source_domain(self):
        it = _news("g", "t", "https://news.google.com/rss/articles/CBMi...?oc=5", domain="https://www.thepublic.kr")
        assert sl.article_domain(it) == "thepublic.kr"

    def test_bare_source_domain(self):
        it = {"urls": {"news": None}, "source": {"domain": "news.bizwatch.co.kr"}}
        assert sl.article_domain(it) == "bizwatch.co.kr"


class TestRealDuplicatesCaught:
    def test_thepublic_amp_vs_normal(self):
        keys = {"6dc3cff86e6ce170": _key("2026-12-08", "https://www.thepublic.kr/news/articleView.html?idxno=330282",
                                         "금융사 해킹 땐 매출 3% 과징금…ESG 공시도 의무화")}
        amp = _news("8bd3a1bb11d416af", "금융사 해킹 땐 매출 3% 과징금…ESG 공시도 의무화 - 더퍼블릭",
                    "https://www.thepublic.kr/news/articleViewAmp.html?idxno=330282")
        assert sl.find_mailed_duplicate(amp, keys, TODAY) == "6dc3cff86e6ce170"

    def test_ziksir_truncated_naver_title(self):
        keys = {"4ddb3b66b99fdd14": _key("2026-11-30", "https://www.ziksir.com/news/articleViewAmp.html?idxno=155212",
                                         "2028년 ESG 공시 의무화···대한상의 “제도 연착륙 위해 정책적 지원 뒷받침 필요” - 직썰")}
        naver = _news("c130aaab8a9d78d1", '2028년 ESG 공시 의무화···대한상의 "제도 연착륙 위해 정책적 지원 ...',
                      "https://www.ziksir.com/news/articleView.html?idxno=155212")
        assert sl.find_mailed_duplicate(naver, keys, date(2026, 12, 1)) == "4ddb3b66b99fdd14"

    def test_mt_date_path_changed(self):
        keys = {"4c5a265a462842a1": _key("2026-11-22", "https://www.mt.co.kr/stock/2026/11/22/2026111915244321777",
                                         "ESG 공시 의무화 국회서 '제동'…291개사 깜깜이")}
        it = _news("f11fbb59bf16c4b5", "ESG 공시 의무화 국회서 '제동'…291개사 깜깜이",
                   "https://www.mt.co.kr/stock/2026/11/23/2026111915244321777")
        assert sl.find_mailed_duplicate(it, keys, date(2026, 11, 23)) == "4c5a265a462842a1"

    def test_hankyung_magazine_vs_www_edited_title(self):
        keys = {"e60a974dec6e9ef3": _key("2026-12-08", "https://www.hankyung.com/article/202612086730b",
                                         "ESG 공시 의무화법 국회 첫 문턱 넘어…인증기관 지정제 도입 - 한국경제")}
        it = _news("8117f639dbea1667", "ESG 공시 의무화법 국회 첫 문턱 넘어…인증기관 등록제 도입 - 한경매거진",
                   "https://magazine.hankyung.com/business/article/202612086730b")
        assert sl.find_mailed_duplicate(it, keys, TODAY) == "e60a974dec6e9ef3"


class TestNotMerged:
    # 일간NTN [국세 예규] 연재 — 이력에 나온 회차 제목 전부(네이버 잘림 그대로). 2051869/2053355는
    # 같은 기사의 재게재(본문·예규번호 동일, 원문 확인)라 같은 제목이 두 번 나온다 — 여기선 회차가 다른 것만.
    SERIES = [
        '[국세 예규] 거래 단계별 총액 세금계산서 각각 발급·수취?...."사실판단...',
        '[국세 예규] 상시 주거용 임대 오피스텔 양도 때 부가세는? "사실판단 해...',
        '[국세 예규] 유한책임사원 출자지분 증여, 가업승계 증여세 과특 적용 ...',
        '[국세 예규] 임원·종업원 계열의료기관 비과세 초과 할인금액...."근로...',
        '[국세 예규] 출연재산 매각대금 사용인 인건비로 지출했다면? 공익목적...',
    ]

    def test_intn_series_episodes_not_merged(self):
        for i, sent_title in enumerate(self.SERIES):
            keys = {"sent": _key("2026-12-08", f"http://www.intn.co.kr/news/articleView.html?idxno={i}", sent_title)}
            for j, title in enumerate(self.SERIES):
                if i != j:
                    it = _news(f"n{j}", title, f"http://www.intn.co.kr/news/articleView.html?idxno=9{j}")
                    assert sl.find_mailed_duplicate(it, keys, TODAY) is None, (sent_title, title)

    def test_kicpa_quarterly_notices_not_merged(self):
        keys = {"q2": _key("2026-12-05", "https://news.kicpa.or.kr/news/articleView.html?idxno=4000",
                           "한국공인회계사회, 올해 2분기 재무제표 회계투명성ㆍ감사품질 강화 유의사항 안내 - CPA뉴스")}
        it = _news("q3", "한국공인회계사회, 3분기 재무제표 회계투명성·감사품질 강화 유의사항 안내 - CPA뉴스",
                   "https://news.kicpa.or.kr/news/articleView.html?idxno=4048")
        assert sl.find_mailed_duplicate(it, keys, TODAY) is None

    def test_same_title_other_outlet_not_merged(self):
        keys = {"a": _key("2026-12-08", "https://www.yna.co.kr/view/AKR1", "금감원, 회계감리 지적사례 11건 공개")}
        it = _news("b", "금감원, 회계감리 지적사례 11건 공개", "https://www.newsis.com/view/NISX1")
        assert sl.find_mailed_duplicate(it, keys, TODAY) is None

    def test_outside_window_not_merged(self):
        keys = {"a": _key("2026-12-01", "https://www.mt.co.kr/a/1", "같은 제목 기사")}
        it = _news("b", "같은 제목 기사", "https://www.mt.co.kr/a/2")
        assert sl.find_mailed_duplicate(it, keys, date(2026, 12, 8)) == "a"   # 7일 = 창 안
        assert sl.find_mailed_duplicate(it, keys, date(2026, 12, 9)) is None  # 8일 = 창 밖

    def test_same_id_ignored(self):
        keys = {"a": _key("2026-12-08", "https://www.mt.co.kr/a/1", "제목")}
        assert sl.find_mailed_duplicate(_news("a", "제목", "https://www.mt.co.kr/a/1"), keys, TODAY) is None


class TestDropAlreadyMailed:
    def test_within_same_mail_keeps_first(self):
        held = _news("6dc3", "금융사 해킹 땐 매출 3% 과징금…ESG 공시도 의무화",
                     "https://www.thepublic.kr/news/articleView.html?idxno=330282")
        amp = _news("8bd3", "금융사 해킹 땐 매출 3% 과징금…ESG 공시도 의무화 - 더퍼블릭",
                    "https://www.thepublic.kr/news/articleViewAmp.html?idxno=330282")
        other = _news("zz", "정의선 회장 세액공제 도입 감사", "https://biz.sbs.co.kr/article/1")
        kept, dropped = nm.drop_already_mailed_news([held, amp, other], {}, TODAY)
        assert [k["id"] for k in kept] == ["6dc3", "zz"]
        assert [d[0]["id"] for d in dropped] == ["8bd3"]


class TestRunIntegration:
    """_run() 전체: 발송 키 파일은 SENT_LOG_PATH 옆(sent_keys.json)에 생긴다."""

    @pytest.fixture
    def env(self, monkeypatch, tmp_path):
        calls = []
        monkeypatch.setattr(nm, "send_via_gmail", lambda *a, **k: calls.append(a))
        now = datetime(2026, 12, 9, 9, 0, tzinfo=nm._KST)
        monkeypatch.setattr(nm, "_now_kst", lambda: now)

        # 12-08 발송 재현이라 날짜를 고정한다. 90일 정리(_sent_log.prune·prune_keys)가 읽는 date.today()도
        # 같은 날로 맞춘다 — 안 그러면 실제 날짜로 2027-03 이후 12-08 발송분이 정리돼 깨진다.
        class _Fixed(date):
            @classmethod
            def today(cls):
                return now.date()
        monkeypatch.setattr(sl, "date", _Fixed)
        for k, v in {"SENT_LOG_PATH": "sent_log.json", "OPS_STATE_PATH": "ops_state.json",
                     "SOURCE_HEALTH_PATH": "source_health.json", "CURRENT_DATA_JSON": "cur.json",
                     "PREV_DATA_JSON": "prev.json"}.items():
            monkeypatch.setenv(k, str(tmp_path / v))
        monkeypatch.setenv("GMAIL_USER", "u@gmail.com")
        monkeypatch.setenv("GMAIL_APP_PASSWORD", "pw")
        monkeypatch.setenv("MAIL_TO", "a@x.com")
        monkeypatch.delenv("MAIL_TO_ADMIN", raising=False)
        monkeypatch.delenv("FORCE_MAIL", raising=False)
        (tmp_path / "prev.json").write_text(json.dumps({"items": [], "meta": {}}), encoding="utf-8")
        return tmp_path, calls

    @staticmethod
    def _write(tmp, items):
        (tmp / "cur.json").write_text(json.dumps({"items": items, "meta": {"generated_at": "2026-12-09T09:00:00+09:00"}}),
                                      encoding="utf-8")

    @staticmethod
    def _main(calls):
        return [c for c in calls if not c[0].startswith(nm.OPS_SUBJECT_PREFIX)]

    def test_hankyung_magazine_not_resent(self, env):
        tmp, calls = env
        (tmp / "sent_log.json").write_text(json.dumps({"e60a": "2026-12-08"}), encoding="utf-8")
        (tmp / "sent_keys.json").write_text(json.dumps({"e60a": {
            "date": "2026-12-08", "domain": "hankyung.com",
            "title": "ESG 공시 의무화법 국회 첫 문턱 넘어…인증기관 지정제 도입 - 한국경제"}}), encoding="utf-8")
        self._write(tmp, [_news("8117", "ESG 공시 의무화법 국회 첫 문턱 넘어…인증기관 등록제 도입 - 한경매거진",
                                "https://magazine.hankyung.com/business/article/202612086730b")])
        nm._run()
        assert self._main(calls) == []
        assert "8117" not in json.loads((tmp / "sent_log.json").read_text(encoding="utf-8"))

    def test_sent_news_keys_recorded_and_duplicate_in_same_mail_dropped(self, env):
        tmp, calls = env
        a = _news("a1", "금융사 해킹 땐 매출 3% 과징금…ESG 공시도 의무화",
                  "https://www.thepublic.kr/news/articleView.html?idxno=330282")
        b = _news("b1", "금융사 해킹 땐 매출 3% 과징금…ESG 공시도 의무화 - 더퍼블릭",
                  "https://www.thepublic.kr/news/articleViewAmp.html?idxno=330282")
        off = {"id": "o1", "category": "kifrs", "title": "공식 자료", "summary": ["요약"], "impact": "영향",
               "published_at": "2026-12-08", "source": {"type": "official", "domain": "fss.or.kr"},
               "urls": {"official": "https://www.fss.or.kr/x"}}
        self._write(tmp, [a, b, off])
        nm._run()
        mails = self._main(calls)
        assert len(mails) == 1 and mails[0][0].startswith("[Policy Watch] 신규 2건")
        assert set(json.loads((tmp / "sent_log.json").read_text(encoding="utf-8"))) == {"a1", "o1"}
        keys = json.loads((tmp / "sent_keys.json").read_text(encoding="utf-8"))
        assert set(keys) == {"a1"}  # 공식 항목은 키를 남기지 않는다
        assert keys["a1"] == {"date": "2026-12-09", "domain": "thepublic.kr",
                              "title": "금융사 해킹 땐 매출 3% 과징금…ESG 공시도 의무화"}
