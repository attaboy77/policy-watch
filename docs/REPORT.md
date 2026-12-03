# 소스 실패 경고 "(연속 N일째)"를 날짜로 셈 (2026-12-03 KST)

직전 보고(신규 항목 메일 하루 한 통)는 c1848c2의 이 파일에 있다.

메일 하루 한 통 규칙·cron·수집 로직·필터·경고를 띄우는 조건(`used_fallback`)은 그대로다. **표시되는 숫자만** 바꿨다.
바꾼 파일: `sources/_source_health.py`, `sources/main.py`, `sources/notify_mail.py`.
테스트: `tests/test_failing_since.py`(신규 10개). 기존 8개는 옛 의미(N=횟수)를 검사하고 있어서 기대값만 새 의미로 고쳤다(`tests/test_main.py` 3개, `tests/test_notify_mail.py` 5개).
**1022개 통과.**

## 무엇을 바꿨나

- `source_health`의 소스별 항목에 `failing_since`(이번 연속 실패가 시작된 KST 날짜, "YYYY-MM-DD")를 추가했다.
  - 연속 실패가 0이던 상태에서 처음 실패하면 그 실행 날짜를 넣는다. 같은 날 여러 번, 다음 날 실패해도 그대로 둔다.
  - 성공하면(`record_success`) 지운다.
- `main.py`는 `meta.sources_failed` 항목에 `failing_since`를 함께 싣는다.
- `notify_mail.fallback_notice_lines()`의 N = 오늘(KST) − `failing_since` + 1. 같은 날이면 1일째다.
- `main.py` 로그의 "(연속 N일째 실패)"도 같은 오해를 낳는 문구였다. 그래서 숫자 계산은 그대로 두고 단위만 "(연속 N**회째** 실패)"로 바꿨다. 이 로그는 실행 횟수를 세는 게 맞다.

## 1. consecutive_failures를 다른 데서도 쓰나 — 표시용으로만 쓴다. 동작은 그대로

쓰는 곳(`grep` 전수):

- `_source_health.record_failure()`: 증가시키고 반환한다. `record_success()`: 0으로 리셋한다.
- `main._use_fallback()`: 반환값을 로그와 `meta.sources_failed[].consecutive_failures`에 싣는다.
- `notify_mail.fallback_notice_lines()`: 경고 문구의 N으로 썼다. → 이번에 `failing_since`로 교체했다.
- 화면(`site/app.js`)은 쓰지 않는다.

복구 판정·폴백 여부·조용함 알림은 이 값을 읽지 않는다. 폴백은 캐시 유무로, 경고 여부는 `used_fallback`으로, 조용함 알림은 `last_success_at`으로 정한다.
`consecutive_failures`의 증가·리셋과 `meta`의 필드는 그대로 남겼다. 문구 계산만 분리했다. 테스트 `test_consecutive_failures_increment_across_runs`(1·2·3)는 고치지 않고 그대로 통과한다.

## 2. 새 필드가 없을 때 — "(연속 실패 — 시작일 기록 없음)"으로 표시한다

- 날짜가 없거나 `null`이거나 깨져 있으면 N을 쓰지 않는다. `consecutive_failures`로 추정하지 않는다.
  - 경고 문구: "OO 수집 실패로 전일 데이터 사용 (연속 실패 — 시작일 기록 없음)".
- 어떤 경우에 생기나:
  - (a) 필드 도입 전의 `meta.sources_failed`(예: 12-02 data.json).
  - (b) 도입 전부터 이어진 연속 실패. 기록 시점에 `consecutive_failures > 0`인데 필드가 없는 경우다. 이때 `failing_since: null`로 두고, 성공해서 리셋될 때까지 계속 "기록 없음"으로 표시한다. 오늘 날짜를 넣으면 실제보다 짧게 표시되기 때문이다.
- 지금 `data/source_health.json`에는 실패 중인 소스가 없다(모두 `consecutive_failures: 0`). 그래서 (b)는 실제로 나오지 않는다. 다음 실패부터는 날짜가 정상적으로 찍힌다.
- [점검] 하루 한 번 중복 방지 키는 " (연속 " 앞까지라, 날짜 문구와 "기록 없음" 문구가 같은 경고로 묶인다(테스트로 확인).
- 테스트: `test_entry_from_old_file_without_failures_starts_fresh`, `test_streak_older_than_field_is_unknown_not_estimated`, `test_missing_field_shows_unknown_not_run_count`, `test_null_field_shows_unknown`, `test_unknown_suffix_still_dedupes_with_dated_suffix`.

## 3. 12-02 fss 사례 재현

실제 기록(ff20c01): fss는 12-01 19:09에 성공했고, 12-02 17:02에 실패했다(60초 초과, 전일 캐시 83건 사용). 12-03에 회복했다. 표시명은 "k-icfr.org(내부회계 모범규준)"이다.

| 상황 | 예전 문구(N=횟수) | 새 문구(N=날짜) |
|---|---|---|
| 실제: 12-02 실행은 17:06 한 번, 그 실행에서 실패 | (연속 1일째) | (연속 1일째) |
| 가정: 같은 날 06:37·10:37·14:37 세 번 실패 | (연속 3일째) | (연속 1일째) |
| 가정: 이어서 12-03 02:03에도 실패 | (연속 4일째) | (연속 2일째) |

- 실제 12-02 메일의 "1일째"는 그날 예약 실행이 한 번뿐이어서 우연히 맞은 값이다. 세 슬롯이 모두 돌았다면 "3일째"였을 것이다.
- 테스트 `test_reproduce_12_02_fss_case`가 위 세 줄을 그대로 검사한다.

## 미검증

- 실제 운영에서 소스가 실패해야 `failing_since`가 찍히고 문구가 나온다. 다음 실패 때 [점검] 메일의 "(연속 N일째)"와 `data/source_health.json`의 `failing_since`를 확인한다.
