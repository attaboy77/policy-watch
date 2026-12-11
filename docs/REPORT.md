# 테스트 자동화 결정 사항 3가지 적용 (2026-12-11)

직전 보고(테스트 자동 실행 워크플로)는 19da834의 이 파일에 있다. 그 보고의 "판단해 주셔야 할 것" 3개를 결정대로 적용했다.

## 요약

- **[1]** `test_today_is_upcoming`의 "오늘"을 KST로 바꿨다. 워크플로에는 시간대를 지정하지 않았다(UTC 그대로).
  - 같은 원인으로 깨지는 테스트를 시간대를 바꿔 가며 찾았다. Playwright 화면 테스트 9개가 더 있어 함께 고쳤다.
  - 고친 뒤에는 KST·UTC·UTC−12·UTC+14 네 시간대 모두에서 전체 1,129개가 통과한다.
- **[2]** 실제 관심 의안 목록에 묶인 테스트를 **동작·형식 검사**로 바꿨다. 지시한 2개 외에 같은 성격 1개가 더 있어 함께 바꿨다.
  - 세법 대안 4건이 공포돼 닫힌 상황과, 대안 번호를 목록에 추가한 상황을 만들어 돌렸다. 고친 테스트는 둘 다 통과하고, 고치기 전 테스트는 실패한다.
- **[3]** Playwright 화면 테스트를 `tests.yml`의 별도 작업 `browser`로 돌린다. Playwright **1.66.0**으로 고정했다.
- **검증**: 임시 브랜치(`ci/tests-split`, 확인 뒤 삭제)에서 실제 Actions로 4회 돌렸다.
  - 정상 실행에서 두 작업이 각각 통과했다.
  - 한쪽을 일부러 실패시킨 3회 모두, 다른 쪽은 영향 없이 통과했다.
- `crawl.yml`, 수집 로직, 필터, 메일은 건드리지 않았다. 임시 브랜치 push에서 `crawl.yml`은 한 번도 돌지 않았다.

## 바꾼 파일

| 파일 | 바꾼 것 |
|---|---|
| `tests/test_schedules.py` | `TestStatusOf` 3개의 "오늘"을 KST로. 경계 테스트 1개 추가(KST 어제는 passed) |
| `tests/test_site_url_range.py` | 고정 시각에 KST 시간대 명시, 브라우저를 `timezone_id="Asia/Seoul"`로 |
| `tests/test_assembly.py` | `test_real_watchlist_file` → `test_real_watchlist_file_format`(형식·필수 항목) |
| `tests/test_assembly_pipeline.py` | 실제 목록 의존 2개 → 합성 데이터로 동작 검사 |
| `.github/workflows/tests.yml` | `browser` 작업 신설. `pytest` 작업은 브라우저 테스트 파일 제외 |
| `docs/NEXT.md`, `docs/REPORT.md` | 기록 |

## [1] "오늘"을 KST로

### 찾은 방법

- 전체 테스트를 시간대를 바꿔 가며 돌렸다(로컬, `TZ` 환경변수).
- 실제 Actions(UTC)에서 일어날 수 있는 경우는 "기계 날짜 = KST 날짜"(KST 09시 이후)와 "기계 날짜가 KST보다 하루 늦음"(KST 00~09시) 두 가지다. 뒤쪽은 UTC−12로 재현했다. 기계 날짜가 KST보다 하루 빠른 UTC+14도 덤으로 돌렸다.

| 시간대 | 고치기 전 | 고친 뒤 |
|---|---|---|
| KST | 1,128 통과 | 1,129 통과 |
| UTC(지금: 날짜 같음) | 1,128 통과 | 1,129 통과 |
| UTC−12(기계 날짜가 KST보다 하루 늦음 = Actions의 KST 00~09시) | **10 실패** | 1,129 통과 |
| UTC+14(기계 날짜가 KST보다 하루 빠름) | — | 1,129 통과 |

### 고친 것

1. **`test_schedules.py::TestStatusOf`**
   - "오늘"을 `date.today()`(기계 시간대)로 만들던 것을 KST 오늘로 바꿨다. 검사 대상 `schedules._status_of()`가 KST 오늘과 비교하기 때문이다.
   - 같은 클래스의 미래·과거 테스트도 같은 기준으로 맞췄다.
   - **"KST 어제는 passed"** 경계 테스트를 하나 더했다. 기준일 판정을 하루 단위로 확인하므로 검증이 약해지지 않고 오히려 촘촘해졌다.
   - "오늘"은 운영 코드의 함수를 쓰지 않고 테스트 안에서 따로 계산한다(같은 함수를 쓰면 자기 자신과 비교하게 된다).
2. **`test_site_url_range.py`(Playwright 9개)**
   - 페이지 시계를 시간대 없는 `2026-11-20 10:00`으로 고정하고 있었다. 이 시각을 파이썬은 `TZ` 환경변수로, 브라우저는 시스템 시간대로 읽어서 기계에 따라 "오늘"이 하루 어긋났다.
   - 시각에 KST를 명시하고, 브라우저도 `Asia/Seoul`로 띄운다. `app.js`는 브라우저 날짜를 "오늘"로 쓰고, 화면 사용자는 한국에 있다.
   - 검사하는 기대값(날짜·주소)은 그대로다.

- 워크플로에는 `TZ`를 주지 않았다. 수집 코드의 `date.today()` 사용처는 테스트가 UTC 그대로 본다. 대상은 `_utils.recency_score`, 구글·네이버 수집 기간, KASB 일정, `_sent_log.prune`이다.
- 이번에 이 사용처들에서 깨지는 테스트는 나오지 않았다. 이들은 코드와 테스트가 같은 `date.today()`를 써서 서로 맞는다.

## [2] 실제 데이터에 묶인 테스트 → 동작·형식 검사

| 고치기 전 | 고친 뒤 | 무엇을 검사하나 |
|---|---|---|
| `test_assembly.py::test_real_watchlist_file` — 의안번호 7개를 순서까지 고정 | `test_real_watchlist_file_format` | 실제 `data/bills_watch.yml`의 **형식만** 본다. `bills` 목록, `bill_no`는 숫자 문자열, 번호 중복 없음, category는 4종 중 하나, `why` 있음. `alternative_of`는 숫자 번호. `status`는 closed만. `record`는 닫힌 의안에만, 조회 필드 이름만. 로더가 빠뜨리는 항목 없음 |
| `test_assembly_pipeline.py::test_real_watchlist_has_no_closed_bills_yet` — "닫힌 의안이 없다" | `test_closed_bills_are_skipped_in_lookup` | 합성 목록(사람이 닫음 1, 공포로 닫힘 1, 열림 1)에서 **열린 의안만 조회**하는지 본다. 공포로 닫힌 의안은 기록으로 카드를 계속 만들고("법제처로 넘어감"), 사람이 닫은 의안은 카드도 없어야 한다 |
| `test_assembly_pipeline.py::test_real_watchlist_is_not_stale_today` — 실제 목록 + 의안번호 2223415(**지시 외 1개**) | `test_status_recent_change_no_alert` | 합성 목록에서 열린 의안 하나라도 90일 안에 움직였으면 낡음 알림이 없는지 본다. 닫힌 의안이 섞여도 마찬가지인지도 본다. 원래 테스트는 의안이 전부 닫히는 날 실패했다 |

- **업무 사건 재현**: 새 clone에서 실제 `bills_watch.yml`을 바꿔 관심 의안 테스트 48개를 돌렸다.

  | 상황 | 고치기 전 테스트 | 고친 테스트 |
  |---|---|---|
  | 세법 대안 4건 공포 → 봇이 닫음(`close_in_watchlist`로 실제와 같게 기록) | 1 실패(`…no_closed_bills_yet`) | 48 통과 |
  | 위 + ESG 대안 번호 추가(`alternative_of` 포함) | 2 실패(위 + `test_real_watchlist_file`) | 48 통과 |

- **형식 검사가 실제로 잡는지**: 잘못된 항목을 하나씩 넣어 `test_real_watchlist_file_format`을 돌렸다. 네 경우 모두 실패로 잡았다.
  - 의안번호 `"22A9"` → "의안번호는 숫자 문자열"
  - 번호 중복 → "의안번호 중복"
  - category `finance` → 실패
  - `status: open` → "status는 closed만 쓴다"
- 공포 시 닫기, 닫힌 의안 미조회, 기록으로 카드 만들기는 기존 테스트(`test_promulgation_closes_bill_and_stops_querying` 등)가 그대로 검사한다. 지운 검사는 없다.
- 남겨 둔 실제 데이터 의존:
  - `test_bill_cards_do_not_change_existing_items`는 실제 `data/source_cache.json`을 입력으로 쓴다. 그러나 "의안 카드를 섞어도 기존 항목이 같다"는 **불변 성질**을 보므로 캐시 내용이 바뀌어도 깨지지 않는다.
  - `test_config.py`·`test_fss_cases.py`는 실제 `source_toggles.yml`을 읽는다. 이것은 사람이 일부러 바꾸는 설정이라 이번 범위에 넣지 않았다.

## [3] Playwright를 별도 작업으로

- `tests.yml`에 작업이 두 개다. 서로 `needs`로 엮지 않았다. 한쪽이 실패해도 다른 쪽은 끝까지 돌고 결과도 따로 나온다.
  - **`pytest`**: `requirements.txt`만 설치하고 본 테스트를 전부 돌린다. 브라우저 테스트 파일은 `--ignore`로 뺐다(전에는 1건 건너뜀으로 나왔다).
  - **`browser`**: Playwright·Chromium을 설치하고 `tests/test_site_url_range.py`만 돌린다.
    - 설치 단계는 외부(다운로드 서버·apt)에 나간다. 테스트 단계는 본 작업과 같은 네트워크 차단 장치를 쓴다.
    - **건너뜀도 실패로 본다.** 이 테스트 파일은 Playwright나 Chromium이 없으면 조용히 건너뛰게 짜여 있다. 그대로 두면 브라우저가 깨져도 초록불이 된다.
- **버전 고정: `playwright==1.66.0`**(작업 env `PLAYWRIGHT_VERSION`). 이유:
  - 지난번 Actions 측정과 이번 실행에서 14개 통과를 확인한 버전이다. 함께 깔리는 브라우저는 Chromium build 1259(Chrome for Testing 160)다.
  - 고정하지 않으면 새 판이 나올 때마다 브라우저가 바뀌어, 코드가 그대로여도 결과가 달라질 수 있다.
  - 이 PC에는 1.63.0이 깔려 있고 거기서도 14개가 통과한다. 올릴 때는 env 값만 바꾸고 `browser` 작업 결과를 보면 된다.

## 검증 — 임시 브랜치에서 실제 Actions 4회

| 실행 | 바꾼 것 | `pytest` 작업 | `browser` 작업 | 실행 전체 |
|---|---|---|---|---|
| 정상 | 없음(main에 들어간 커밋 그대로) | ✅ 1,115 통과, 테스트 3.7초, 작업 20초 | ✅ 14 통과, 테스트 5.6초, Chromium 설치 28초, 작업 48초 | 51초 |
| 실험 A: 브라우저 설치 실패 | 설치 명령을 없는 브라우저 이름으로 | ✅ 1,115 통과 | ❌ Chromium 설치 단계 실패, 테스트 단계 건너뜀 | 15초 |
| 실험 A2: 설치는 됐지만 Chromium 없음 | Chromium 대신 Firefox 설치 | ✅ 1,115 통과 | ❌ 14 skipped → "건너뜀은 실패" 검사에서 실패 | 34초 |
| 실험 B: 본 테스트 실패 | 항상 실패하는 테스트 파일 1개 추가 | ❌ 1 실패, 1,115 통과 | ✅ 14 통과 | 41초 |

- 네 번 모두 두 작업 다 "외부 네트워크 접속 시도 없음"이었다.
- 실험 커밋 3개는 임시 브랜치에만 있었다. main에는 정상 커밋만 fast-forward로 넣었다. 임시 브랜치는 원격·로컬 모두 지웠다.
- 시간: `browser` 작업이 실행 전체 시간을 정한다(약 50초). 그 가운데 Chromium과 시스템 의존성 설치가 16~28초다. 본 테스트만 보면 작업 20초, 테스트 2~4초다.
- 확인 못 한 것: main 첫 push(이 커밋)에서 두 작업이 다 도는지(NEXT.md).
