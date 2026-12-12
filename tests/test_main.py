# -*- coding: utf-8 -*-
"""sources/main.py collect_all() 단위 테스트 (2026-09-07 신설).

배경: 국세청(nts.go.kr) 접속 타임아웃으로 그 소스 항목이 하루 통째로 사라졌다가
복귀하면서 notify_mail이 "신규 30건"으로 오판한 사고(docs/NEXT.md 2026-09-07
세션 참고) — collect_all()이 실패한 소스를 0건으로 두는 대신 캐시된 전일
데이터를 쓰는지, 연속 실패 횟수가 올바르게 늘어나는지 검증한다.

실제 네트워크 호출은 절대 하지 않는다 — OFFICIAL_SOURCES/NEWS_SOURCES를
가짜 fetch 함수로 통째로 교체하고, 캐시/헬스 파일 경로도 tmp_path로 돌린다.
"""
import time

from sources import main, _source_health as sh


def _isolate_cache_health(monkeypatch, tmp_path):
    monkeypatch.setattr(sh, "CACHE_PATH", str(tmp_path / "source_cache.json"))
    monkeypatch.setattr(sh, "HEALTH_PATH", str(tmp_path / "source_health.json"))


class TestCollectAllOfficialFallback:
    def test_success_populates_cache(self, monkeypatch, tmp_path):
        _isolate_cache_health(monkeypatch, tmp_path)
        monkeypatch.setattr(main, "OFFICIAL_SOURCES", [("nts", lambda: [{"id": "n1"}])])
        monkeypatch.setattr(main, "NEWS_SOURCES", [])
        items, ok, failed = main.collect_all()
        assert items == [{"id": "n1"}]
        assert ok == ["nts"]
        assert failed == []
        assert sh.load_cache() == {"nts": [{"id": "n1"}]}

    def test_empty_result_treated_as_failure_and_falls_back(self, monkeypatch, tmp_path):
        """2026-09-09: 예외 없이 빈 리스트를 반환해도 성공으로 보지 않는다 —
        전엔 이 가드가 NEWS_SOURCES에만 있어서, 프록시 전환 직후 nts가 예외
        없이 0건을 반환한 게 "성공"으로 기록돼 캐시가 빈 값으로 덮어써졌고,
        다음에 nts가 진짜 성공하니 과거분 10건 전체가 "신규"로 오판된 사고가
        실측으로 확인됐다(docs/NEXT.md 참고)."""
        _isolate_cache_health(monkeypatch, tmp_path)
        sh.save_cache({"nts": [{"id": "n1"}, {"id": "n2"}]})
        monkeypatch.setattr(main, "OFFICIAL_SOURCES", [("nts", lambda: [])])
        monkeypatch.setattr(main, "NEWS_SOURCES", [])
        items, ok, failed = main.collect_all()
        assert items == [{"id": "n1"}, {"id": "n2"}]  # 전일 캐시로 대체
        assert ok == []
        assert failed[0]["name"] == "nts"
        assert failed[0]["reason"] == "결과 0건(응답 없음 또는 파싱 실패)"
        assert failed[0]["used_fallback"] is True
        assert failed[0]["fallback_count"] == 2
        # 캐시가 빈 값으로 덮어써지지 않고 기존 2건이 그대로 남아있어야 한다.
        assert sh.load_cache()["nts"] == [{"id": "n1"}, {"id": "n2"}]

    def test_empty_result_with_no_prior_cache_yields_zero_items(self, monkeypatch, tmp_path):
        _isolate_cache_health(monkeypatch, tmp_path)
        monkeypatch.setattr(main, "OFFICIAL_SOURCES", [("nts", lambda: [])])
        monkeypatch.setattr(main, "NEWS_SOURCES", [])
        items, ok, failed = main.collect_all()
        assert items == []
        assert ok == []
        assert failed[0]["name"] == "nts"
        assert failed[0]["used_fallback"] is False

    def test_allow_empty_source_zero_items_is_success(self, monkeypatch, tmp_path):
        """2026-10-01: moef/fsc/policy_briefing/lawmaking은 관련 항목이 없는 날 0건이
        정상이다 — 실패로 기록하거나 전일 캐시로 채우지 않는다."""
        _isolate_cache_health(monkeypatch, tmp_path)
        sh.save_cache({"moef": [{"id": "m1"}]})
        monkeypatch.setattr(main, "OFFICIAL_SOURCES", [("moef", lambda: [])])
        monkeypatch.setattr(main, "NEWS_SOURCES", [])
        items, ok, failed = main.collect_all()
        assert items == []
        assert ok == ["moef"]
        assert failed == []
        assert sh.load_cache()["moef"] == []
        assert sh.load_health()["moef"]["consecutive_failures"] == 0

    def test_allow_empty_source_exception_still_falls_back(self, monkeypatch, tmp_path):
        """목록 행을 하나도 못 읽으면 어댑터가 예외를 올린다 — 그건 여전히 실패."""
        _isolate_cache_health(monkeypatch, tmp_path)
        sh.save_cache({"lawmaking": [{"id": "l1"}]})

        def boom():
            raise RuntimeError("입법예고 검색 전부 실패")

        monkeypatch.setattr(main, "OFFICIAL_SOURCES", [("lawmaking", boom)])
        monkeypatch.setattr(main, "NEWS_SOURCES", [])
        items, ok, failed = main.collect_all()
        assert items == [{"id": "l1"}]
        assert failed[0]["name"] == "lawmaking" and failed[0]["used_fallback"] is True

    def test_allow_empty_sources_are_registered(self):
        names = {name for name, _ in main.OFFICIAL_SOURCES}
        assert main.ALLOW_EMPTY_SOURCES <= names
        assert "lawmaking" in names

    def test_failure_with_no_prior_cache_yields_zero_items(self, monkeypatch, tmp_path):
        _isolate_cache_health(monkeypatch, tmp_path)

        def boom():
            raise RuntimeError("connect timeout")

        monkeypatch.setattr(main, "OFFICIAL_SOURCES", [("nts", boom)])
        monkeypatch.setattr(main, "NEWS_SOURCES", [])
        items, ok, failed = main.collect_all()
        assert items == []
        assert ok == []
        assert failed == [{"name": "nts", "reason": "connect timeout",
                            "consecutive_failures": 1, "failing_since": main._now_kst_iso()[:10],
                            "used_fallback": False}]

    def test_failure_with_prior_cache_falls_back_to_it(self, monkeypatch, tmp_path):
        _isolate_cache_health(monkeypatch, tmp_path)
        sh.save_cache({"nts": [{"id": "n1"}, {"id": "n2"}]})

        def boom():
            raise RuntimeError("connect timeout")

        monkeypatch.setattr(main, "OFFICIAL_SOURCES", [("nts", boom)])
        monkeypatch.setattr(main, "NEWS_SOURCES", [])
        items, ok, failed = main.collect_all()
        assert items == [{"id": "n1"}, {"id": "n2"}]
        assert ok == []
        assert failed == [{"name": "nts", "reason": "connect timeout",
                            "consecutive_failures": 1, "failing_since": main._now_kst_iso()[:10],
                            "used_fallback": True, "fallback_count": 2}]

    def test_consecutive_failures_increment_across_runs(self, monkeypatch, tmp_path):
        _isolate_cache_health(monkeypatch, tmp_path)
        sh.save_cache({"nts": [{"id": "n1"}]})

        def boom():
            raise RuntimeError("timeout")

        monkeypatch.setattr(main, "OFFICIAL_SOURCES", [("nts", boom)])
        monkeypatch.setattr(main, "NEWS_SOURCES", [])
        _, _, failed1 = main.collect_all()
        _, _, failed2 = main.collect_all()
        _, _, failed3 = main.collect_all()
        assert [f["consecutive_failures"] for f in (failed1[0], failed2[0], failed3[0])] == [1, 2, 3]

    def test_recovery_resets_consecutive_failures_and_refreshes_cache(self, monkeypatch, tmp_path):
        _isolate_cache_health(monkeypatch, tmp_path)

        def boom():
            raise RuntimeError("timeout")

        monkeypatch.setattr(main, "OFFICIAL_SOURCES", [("nts", boom)])
        monkeypatch.setattr(main, "NEWS_SOURCES", [])
        sh.save_cache({"nts": [{"id": "old"}]})
        main.collect_all()  # 1일째 실패, "old"로 폴백
        main.collect_all()  # 2일째 실패, 여전히 "old"로 폴백

        monkeypatch.setattr(main, "OFFICIAL_SOURCES", [("nts", lambda: [{"id": "fresh"}])])
        items, ok, failed = main.collect_all()  # 3일째 복구
        assert items == [{"id": "fresh"}]
        assert ok == ["nts"]
        assert failed == []
        assert sh.load_health()["nts"]["consecutive_failures"] == 0
        assert sh.load_cache()["nts"] == [{"id": "fresh"}]


class TestCollectAllSourceTimeout:
    """2026-09-08: GitHub Actions에서 kasb.or.kr이 응답을 안 줘서 크롤링 전체가
    12분+ 멈춘 사고 대응 — 소스 하나가 SOURCE_TIMEOUT_SECONDS를 넘기면
    실패로 간주하고 전일 캐시로 넘어가야 한다. 실제로 60초를 기다리지 않도록
    매 테스트에서 SOURCE_TIMEOUT_SECONDS를 아주 짧게 monkeypatch한다."""

    def test_official_source_exceeding_timeout_falls_back(self, monkeypatch, tmp_path):
        _isolate_cache_health(monkeypatch, tmp_path)
        sh.save_cache({"nts": [{"id": "old"}]})
        monkeypatch.setattr(main, "SOURCE_TIMEOUT_SECONDS", 0.05)

        def hangs():
            time.sleep(1)
            return [{"id": "too_late"}]

        monkeypatch.setattr(main, "OFFICIAL_SOURCES", [("nts", hangs)])
        monkeypatch.setattr(main, "NEWS_SOURCES", [])

        items, ok, failed = main.collect_all()

        assert items == [{"id": "old"}]  # 전일 캐시로 대체
        assert ok == []
        assert failed[0]["name"] == "nts"
        assert failed[0]["reason"] == "0.05초 초과(응답 없음)"
        assert failed[0]["used_fallback"] is True

    def test_news_source_exceeding_timeout_falls_back(self, monkeypatch, tmp_path):
        _isolate_cache_health(monkeypatch, tmp_path)
        sh.save_cache({"google_news": [{"id": "g1", "category": "kifrs"}]})
        monkeypatch.setattr(main, "SOURCE_TIMEOUT_SECONDS", 0.05)

        def hangs():
            time.sleep(1)
            return {}

        monkeypatch.setattr(main, "OFFICIAL_SOURCES", [])
        monkeypatch.setattr(main, "NEWS_SOURCES", [("google_news", hangs, "news")])

        items, ok, failed = main.collect_all()

        assert items == [{"id": "g1", "category": "kifrs"}]
        assert failed[0]["reason"] == "0.05초 초과(응답 없음)"
        assert failed[0]["used_fallback"] is True

    def test_slow_source_does_not_block_later_sources(self, monkeypatch, tmp_path):
        """느린 소스 하나 때문에 뒤 소스들이 전부 밀리지 않는지 확인 — 실행
        시간 자체를 재서 '기다리지 않고 다음으로 넘어갔는지' 검증한다."""
        _isolate_cache_health(monkeypatch, tmp_path)
        monkeypatch.setattr(main, "SOURCE_TIMEOUT_SECONDS", 0.05)

        def hangs():
            time.sleep(1)
            return [{"id": "slow"}]

        monkeypatch.setattr(main, "OFFICIAL_SOURCES", [
            ("kasb", hangs),
            ("fss", lambda: [{"id": "fast"}]),
        ])
        monkeypatch.setattr(main, "NEWS_SOURCES", [])

        t0 = time.time()
        items, ok, failed = main.collect_all()
        elapsed = time.time() - t0

        assert items == [{"id": "fast"}]
        assert ok == ["fss"]
        assert elapsed < 0.9  # hangs()의 1초 sleep을 기다리지 않고 넘어갔다

    def test_success_within_timeout_unaffected(self, monkeypatch, tmp_path):
        _isolate_cache_health(monkeypatch, tmp_path)
        monkeypatch.setattr(main, "SOURCE_TIMEOUT_SECONDS", 5)
        monkeypatch.setattr(main, "OFFICIAL_SOURCES", [("nts", lambda: [{"id": "n1"}])])
        monkeypatch.setattr(main, "NEWS_SOURCES", [])

        items, ok, failed = main.collect_all()

        assert items == [{"id": "n1"}]
        assert ok == ["nts"]
        assert failed == []

    def test_per_source_timeout_override_applies(self, monkeypatch, tmp_path):
        """2026-09-09: law_api만 이틀 연속 60초 초과로 실패해 임시로 120초로
        올렸다 — SOURCE_TIMEOUT_OVERRIDES에 있는 소스는 SOURCE_TIMEOUT_SECONDS가
        아니라 그 값을 쓰는지 확인한다."""
        _isolate_cache_health(monkeypatch, tmp_path)
        monkeypatch.setattr(main, "SOURCE_TIMEOUT_SECONDS", 0.05)
        monkeypatch.setattr(main, "SOURCE_TIMEOUT_OVERRIDES", {"law_api": 1})

        def slow_but_within_override():
            time.sleep(0.2)  # 기본 상한(0.05초)은 넘지만 override(1초)는 안 넘음
            return [{"id": "ok"}]

        monkeypatch.setattr(main, "OFFICIAL_SOURCES", [("law_api", slow_but_within_override)])
        monkeypatch.setattr(main, "NEWS_SOURCES", [])

        items, ok, failed = main.collect_all()

        assert items == [{"id": "ok"}]
        assert ok == ["law_api"]
        assert failed == []

    def test_source_without_override_still_uses_default_timeout(self, monkeypatch, tmp_path):
        _isolate_cache_health(monkeypatch, tmp_path)
        monkeypatch.setattr(main, "SOURCE_TIMEOUT_SECONDS", 0.05)
        monkeypatch.setattr(main, "SOURCE_TIMEOUT_OVERRIDES", {"law_api": 1})

        def hangs():
            time.sleep(0.2)
            return [{"id": "too_late"}]

        monkeypatch.setattr(main, "OFFICIAL_SOURCES", [("nts", hangs)])
        monkeypatch.setattr(main, "NEWS_SOURCES", [])

        items, ok, failed = main.collect_all()

        assert ok == []
        assert failed[0]["name"] == "nts"
        assert failed[0]["reason"] == "0.05초 초과(응답 없음)"

    def test_logs_which_source_is_being_attempted(self, monkeypatch, tmp_path, capsys):
        _isolate_cache_health(monkeypatch, tmp_path)
        monkeypatch.setattr(main, "OFFICIAL_SOURCES", [("nts", lambda: [{"id": "n1"}])])
        monkeypatch.setattr(main, "NEWS_SOURCES", [("google_news", lambda: {}, "news")])

        main.collect_all()

        out = capsys.readouterr().out
        assert "수집 시도: 국세청(nts)" in out
        assert "수집 시도: 구글 뉴스(google_news)" in out


class TestCollectAllNewsFallback:
    def test_empty_result_treated_as_failure_and_falls_back(self, monkeypatch, tmp_path):
        _isolate_cache_health(monkeypatch, tmp_path)
        sh.save_cache({"google_news": [{"id": "g1", "category": "kifrs"}]})
        monkeypatch.setattr(main, "OFFICIAL_SOURCES", [])
        monkeypatch.setattr(main, "NEWS_SOURCES", [("google_news", lambda: {}, "news")])
        items, ok, failed = main.collect_all()
        assert items == [{"id": "g1", "category": "kifrs"}]
        assert ok == []
        assert failed[0]["name"] == "google_news"
        assert failed[0]["used_fallback"] is True
        assert failed[0]["fallback_count"] == 1

    def test_exception_falls_back_same_as_empty_result(self, monkeypatch, tmp_path):
        _isolate_cache_health(monkeypatch, tmp_path)
        sh.save_cache({"google_news": [{"id": "g1", "category": "kifrs"}]})

        def boom():
            raise RuntimeError("rss down")

        monkeypatch.setattr(main, "OFFICIAL_SOURCES", [])
        monkeypatch.setattr(main, "NEWS_SOURCES", [("google_news", boom, "news")])
        items, ok, failed = main.collect_all()
        assert items == [{"id": "g1", "category": "kifrs"}]
        assert failed[0]["reason"] == "rss down"
        assert failed[0]["used_fallback"] is True

    def test_success_caches_normalized_items_not_raw(self, monkeypatch, tmp_path):
        _isolate_cache_health(monkeypatch, tmp_path)
        raw = {"kifrs": [{
            "id": "g1", "category": "kifrs", "title": "제목", "url": "https://x.example/1",
            "published": None, "source_name": "예시신문", "source_domain": "x.example",
            "trust_tier": 4, "trust_score": 50, "keyword_score": 3, "matched_keywords": ["기준"],
            "is_noise": False,
        }]}
        monkeypatch.setattr(main, "OFFICIAL_SOURCES", [])
        monkeypatch.setattr(main, "NEWS_SOURCES", [("google_news", lambda: raw, "news")])
        items, ok, failed = main.collect_all()
        assert ok == ["google_news"]
        assert failed == []
        cached = sh.load_cache()["google_news"]
        assert cached[0]["id"] == "g1"
        assert cached[0]["urls"] == {"news": "https://x.example/1", "official": None}


class TestCollectAllDisabledSources:
    """2026-09-09: moef/fsc/policy_briefing이 프록시 경유 시 0건을 반환하는데
    캐시도 없어 폴백할 데가 없어서, 매 실행 로그·메일에 실패 경고만 계속
    쌓였다. `data/source_toggles.yml`(DISABLED_SOURCES)에 있는 소스는 시도
    자체를 건너뛰어 sources_ok/sources_failed 어디에도 안 잡히는지, 나머지
    소스는 평소대로 도는지 확인한다."""

    def test_disabled_official_source_is_skipped_entirely(self, monkeypatch, tmp_path, capsys):
        _isolate_cache_health(monkeypatch, tmp_path)
        monkeypatch.setattr(main, "DISABLED_SOURCES", {"moef": "테스트 사유"})
        monkeypatch.setattr(main, "OFFICIAL_SOURCES", [("moef", lambda: [{"id": "m1"}])])
        monkeypatch.setattr(main, "NEWS_SOURCES", [])

        items, ok, failed = main.collect_all()

        assert items == []
        assert ok == []
        assert failed == []
        out = capsys.readouterr().out
        assert "수집 시도" not in out  # 시도 자체를 안 함

    def test_disabled_official_source_does_not_touch_health_or_cache(self, monkeypatch, tmp_path):
        _isolate_cache_health(monkeypatch, tmp_path)
        monkeypatch.setattr(main, "DISABLED_SOURCES", {"moef": ""})
        monkeypatch.setattr(main, "OFFICIAL_SOURCES", [("moef", lambda: [{"id": "m1"}])])
        monkeypatch.setattr(main, "NEWS_SOURCES", [])

        main.collect_all()
        main.collect_all()  # 두 번 돌려도 연속 실패 카운트가 안 생겨야 함

        assert sh.load_health() == {}
        assert sh.load_cache() == {}

    def test_disabled_news_source_is_also_skipped(self, monkeypatch, tmp_path):
        _isolate_cache_health(monkeypatch, tmp_path)
        monkeypatch.setattr(main, "DISABLED_SOURCES", {"naver_news": ""})
        monkeypatch.setattr(main, "OFFICIAL_SOURCES", [])
        monkeypatch.setattr(main, "NEWS_SOURCES", [("naver_news", lambda: {}, "news")])

        items, ok, failed = main.collect_all()

        assert items == [] and ok == [] and failed == []

    def test_non_disabled_sources_still_run_normally(self, monkeypatch, tmp_path):
        _isolate_cache_health(monkeypatch, tmp_path)
        monkeypatch.setattr(main, "DISABLED_SOURCES", {"moef": ""})
        monkeypatch.setattr(main, "OFFICIAL_SOURCES", [
            ("moef", lambda: [{"id": "m1"}]),
            ("nts", lambda: [{"id": "n1"}]),
        ])
        monkeypatch.setattr(main, "NEWS_SOURCES", [])

        items, ok, failed = main.collect_all()

        assert items == [{"id": "n1"}]
        assert ok == ["nts"]
        assert failed == []


class TestCollectAllPartialFallback:
    """2026-10-14: fss B2만 실패하면 B2 부분만 전일 캐시로 채운다(10/9~10/10 사고)."""

    @staticmethod
    def _part_of(it):
        return "b3" if it["id"].startswith("k") else "b2"

    def _partial(self, items, failed):
        def fetch():
            raise sh.PartialFetch(items, failed, self._part_of)
        return fetch

    def test_failed_part_filled_from_cache(self, monkeypatch, tmp_path):
        _isolate_cache_health(monkeypatch, tmp_path)
        sh.save_cache({"fss": [{"id": "f1"}, {"id": "f2"}, {"id": "k_old"}]})
        monkeypatch.setattr(main, "OFFICIAL_SOURCES",
                            [("fss", self._partial([{"id": "k_new"}], {"b2": "타임아웃"}))])
        monkeypatch.setattr(main, "NEWS_SOURCES", [])
        items, ok, failed = main.collect_all()
        assert items == [{"id": "k_new"}, {"id": "f1"}, {"id": "f2"}]  # B3 전일분(k_old)은 안 씀
        assert ok == ["fss"]
        assert failed == [{"name": "fss_b2", "reason": "타임아웃", "consecutive_failures": 1,
                           "failing_since": main._now_kst_iso()[:10],
                           "used_fallback": True, "fallback_count": 2}]
        assert sh.load_cache()["fss"] == items  # 다음 날도 B2 전일분이 남아 있게
        health = sh.load_health()
        assert health["fss"]["consecutive_failures"] == 0
        assert health["fss_b2"]["consecutive_failures"] == 1
        assert health["fss_b3"]["consecutive_failures"] == 0

    def test_consecutive_part_failures_keep_cached_part(self, monkeypatch, tmp_path):
        _isolate_cache_health(monkeypatch, tmp_path)
        sh.save_cache({"fss": [{"id": "f1"}, {"id": "k1"}]})
        monkeypatch.setattr(main, "OFFICIAL_SOURCES",
                            [("fss", self._partial([{"id": "k1"}], {"b2": "0건"}))])
        monkeypatch.setattr(main, "NEWS_SOURCES", [])
        main.collect_all()
        items, _, failed = main.collect_all()
        assert {"id": "f1"} in items
        assert failed[0]["consecutive_failures"] == 2

    def test_partially_parsed_part_fills_only_missing_ids(self, monkeypatch, tmp_path):
        # 2026-11-13: 행 일부만 해석 실패한 부분은 이번 수집분 + 전일 캐시 중 이번에 없는 id만.
        _isolate_cache_health(monkeypatch, tmp_path)
        sh.save_cache({"fss": [{"id": "f1", "v": "old"}, {"id": "f2"}, {"id": "k1"}]})
        monkeypatch.setattr(main, "OFFICIAL_SOURCES",
                            [("fss", self._partial([{"id": "f1", "v": "new"}, {"id": "k1"}],
                                                   {"b2": "행 1개 해석 실패"}))])
        monkeypatch.setattr(main, "NEWS_SOURCES", [])
        items, _, failed = main.collect_all()
        assert items == [{"id": "f1", "v": "new"}, {"id": "k1"}, {"id": "f2"}]
        assert failed[0]["name"] == "fss_b2" and failed[0]["fallback_count"] == 1

    def test_full_success_resets_part_health(self, monkeypatch, tmp_path):
        _isolate_cache_health(monkeypatch, tmp_path)
        sh.save_health({"fss_b2": {"consecutive_failures": 3, "last_success_at": None}})
        monkeypatch.setattr(main, "OFFICIAL_SOURCES", [("fss", lambda: [{"id": "f1"}])])
        monkeypatch.setattr(main, "NEWS_SOURCES", [])
        main.collect_all()
        assert sh.load_health()["fss_b2"]["consecutive_failures"] == 0

    def test_part_labels_registered(self):
        for name, parts in main.SUB_SOURCES.items():
            for part in parts:
                assert f"{name}_{part}" in main.SOURCE_LABELS


class TestLawApiPartialFailure:
    """2026-12-12(위험 3번): 실제 law_api.fetch()로 법인세법 검색만 실패 → 복구까지."""

    ROOTS = ["법인세법", "소득세법"]

    def _search(self, fail_root):
        from sources import law_api

        def fake_search_law(root_name, *, oc=None, wanted=None):
            if root_name == fail_root:
                raise RuntimeError("HTTP 502 Bad Gateway")
            return [{"법령명한글": n, "법령ID": n, "법령일련번호": f"{len(n)}{ord(n[0])}",
                     "공포일자": "20260101", "제개정구분명": "일부개정", "소관부처명": "재정경제부",
                     "시행일자": "20260101"}
                    for n in (root_name, f"{root_name} 시행령")]
        return fake_search_law

    def _run(self, monkeypatch, fail_root):
        from sources import law_api
        monkeypatch.setattr(law_api, "search_law", self._search(fail_root))
        monkeypatch.setattr(law_api, "revision_reason", lambda *a, **kw: None)
        monkeypatch.setattr(law_api, "_configured_law_names",
                            lambda: [n for r in self.ROOTS for n in (r, f"{r} 시행령")])
        monkeypatch.setattr(time, "sleep", lambda s: None)
        monkeypatch.setattr(main, "OFFICIAL_SOURCES", [("law_api", law_api.fetch)])
        monkeypatch.setattr(main, "NEWS_SOURCES", [])
        monkeypatch.setitem(main.SUB_SOURCES, "law_api", tuple(self.ROOTS))
        return main.collect_all()

    def test_one_law_fails_then_recovers_without_resend(self, monkeypatch, tmp_path):
        from sources import notify_mail
        _isolate_cache_health(monkeypatch, tmp_path)
        day0, _, f0 = self._run(monkeypatch, None)
        assert len(day0) == 4 and f0 == []

        day1, ok1, f1 = self._run(monkeypatch, "법인세법")
        assert ok1 == ["law_api"]
        assert [f["name"] for f in f1] == ["law_api_법인세법"]
        assert f1[0]["used_fallback"] and f1[0]["fallback_count"] == 2
        assert "HTTP 502" in f1[0]["reason"]
        assert sorted(it["id"] for it in day1) == sorted(it["id"] for it in day0)  # 전일분으로 메워짐
        health = sh.load_health()
        assert health["law_api"]["consecutive_failures"] == 0
        assert health["law_api_법인세법"]["consecutive_failures"] == 1
        assert "HTTP 502" in health["law_api_법인세법"]["last_failure_reason"]
        assert health["law_api_소득세법"]["consecutive_failures"] == 0
        lines = notify_mail.fallback_notice_lines({"sources_failed": f1})
        assert lines and lines[0].startswith("법제처(법인세법) 수집 실패로 전일 데이터 사용")

        day2, _, f2 = self._run(monkeypatch, None)  # 복구
        assert f2 == []
        assert notify_mail.find_new_items(day1, day2) == []  # 빠졌던 건이 신규로 다시 안 나감
        assert sh.load_health()["law_api_법인세법"]["consecutive_failures"] == 0

    def test_labels_for_configured_law_roots(self):
        from sources import law_api
        for root in law_api.search_roots():
            assert main.SOURCE_LABELS[f"law_api_{root}"] == f"법제처({root})"
