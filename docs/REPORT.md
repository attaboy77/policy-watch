# 테스트 자동 실행 워크플로 (2026-12-11)

직전 보고(국회 관심 의안 2단계 — 수집 파이프라인 연결)는 98a5d10의 이 파일에 있다.

## 요약

- `.github/workflows/tests.yml`을 새로 만들었다. push와 pull request에서 테스트가 돈다.
  - `crawl.yml`은 건드리지 않았다. 두 워크플로는 서로 엮이지 않는다(needs·트리거·concurrency 그룹 모두 따로).
  - 테스트가 실패해도 수집은 평소대로 돈다.
- 시크릿은 하나도 넘기지 않는다. 테스트 중 외부 네트워크 접속은 차단 장치(`.github/ci/nonet/sitecustomize.py`)로 막고, 시도가 있으면 실패로 끝낸다.
  - 지금 테스트 중 **외부로 나가는 테스트는 없다**. 로컬 전체 실행과 Actions 실행 모두 접속 시도 0건이었다.
- 봇의 데이터 갱신 커밋에서는 돌지 않게 경로 조건을 걸었다.
- 실제 Actions에서 확인했다. 임시 브랜치에 올려 2회 돌렸고 둘 다 통과했다(1,114 통과, 1 건너뜀).
  - 테스트는 3~4초, 실행 전체는 17~19초 걸렸다.
- 다만 **00~09시(KST)에 push하면 실패할 테스트가 1개 있다.** 그리고 관심 의안 목록이 바뀌면 실패할 테스트가 2개 있다. 테스트는 고치지 않았다. 아래에 보고한다.

## 바꾼 파일

| 파일 | 내용 |
|---|---|
| `.github/workflows/tests.yml` | 신규. 테스트 워크플로 |
| `.github/ci/nonet/sitecustomize.py` | 신규. 테스트 중 외부 네트워크 차단 + 시도 기록 |
| `docs/NEXT.md`, `docs/REPORT.md` | 기록 |

테스트 내용, `crawl.yml`, 수집 로직, 필터, 메일은 건드리지 않았다.

## 워크플로 설계

- **트리거**: `push`(모든 브랜치), `pull_request`, 수동 실행.
- **분리**:
  - 별도 파일이다. `crawl.yml`이 이 워크플로를 기다리지 않는다.
  - concurrency 그룹은 `tests-<브랜치>`로, `crawl.yml`의 `pages` 그룹과 다르다. 같은 브랜치에 연달아 push하면 앞 테스트 실행만 취소된다.
- **권한·시크릿**:
  - `permissions: contents: read`이고 checkout은 `persist-credentials: false`이다.
  - `env`에 `secrets.*`가 하나도 없다.
- **환경**: ubuntu-latest, Python 3.12(`crawl.yml`과 같음), `requirements.txt`만 설치한다. 시간대는 러너 기본값(UTC) 그대로다.
- **외부 네트워크 차단**:
  - 테스트 단계에서 `PYTHONPATH`로 `sitecustomize.py`를 읽힌다. 이 파일이 localhost 밖으로의 접속과 이름 풀이를 막고 `NONET_LOG`에 기록한다.
  - 코드가 예외를 삼켜 테스트가 그냥 통과할 수도 있다. 그래서 pytest 뒤 단계가 기록이 있으면 실패시킨다.
  - 그보다 앞에 차단 장치가 실제로 켜졌는지 확인하는 단계가 있다. Actions 로그: `차단 장치 동작: [nonet] … getaddrinfo example.com`.
- **봇 커밋 제외(경로 조건)**:
  - 봇의 "chore: 정책 데이터 갱신" 커밋이 고치는 파일을 전부 뺐다. `site/data.json`, `data/*.json`(source_cache·source_health·sent_log·sent_keys·first_seen·ops_state), `docs/**`(EXCLUDED_LOG·EFFECTIVE_DATE_GAPS)이다. 문서만 바뀐 커밋(`**.md`)도 뺐다.
  - `data/*.yml`(tax_subjects·excluded_ids·source_toggles·bills_watch 등)은 테스트가 읽는 설정이라 남겼다.
  - 그래서 봇이 의안 공포 때 `bills_watch.yml`을 닫는 날(드묾)에는 테스트가 돈다. 그날 실패할 테스트가 있다(아래 1-c).
  - 실제로 거르는지는 다음 봇 커밋에서 확인한다(NEXT.md 미검증 2).

## 1. 로컬에서만 통과하고 Actions에서 실패할 테스트

로컬 PC에 WSL·Docker가 없어 리눅스를 직접 띄우지 못했다. 그래서 두 가지로 확인했다.
- 로컬에서 Actions 조건을 하나씩 흉내 냈다: 새 clone, 네트워크 차단, `TZ`로 시간대 변경.
- 워크플로를 임시 브랜치(`ci/tests-workflow`, 확인 뒤 삭제)에 올려 **실제 Actions에서 돌렸다**. 이 브랜치 push에 `crawl.yml`은 돌지 않았다(main 전용 트리거).

| 조건 | 결과 |
|---|---|
| 로컬 Windows, KST, Python 3.14, 네트워크 차단 | 1,128 통과(Playwright 14개 포함), 접속 시도 0건 |
| 새 clone, `TZ=UTC`(지금 시각: UTC 날짜 = KST 날짜) | 1,128 통과 |
| 새 clone, `TZ`=UTC−12(로컬 날짜가 KST 날짜보다 하루 늦음) | **10 실패**: `test_schedules` 1개 + Playwright 9개 |
| 로컬, `test_site_url_range.py` 제외, UTC, 네트워크 차단 | 1,114 통과 |
| **Actions** ubuntu, Python 3.12.16, UTC 06:57(KST 15:57), 2회 | **1,114 통과, 1 건너뜀**(Playwright 모듈), 접속 시도 0건 |
| **Actions** Playwright+Chromium 설치 후 `test_site_url_range.py`만 | 14 통과 |

### 1-a. 시간대: 00~09시(KST)에 돌면 실패 — `tests/test_schedules.py::TestStatusOf::test_today_is_upcoming`

- 테스트는 "오늘"을 `date.today()`(기계의 시간대)로 만든다. 검사 대상 `schedules._status_of()`는 KST 오늘과 비교한다.
- Actions 러너는 UTC라 KST 00:00~08:59(UTC 전날 15:00~23:59)에는 `date.today()`가 KST보다 하루 이르다. 그래서 오늘이 "지남(passed)"으로 판정돼 실패한다.
- 로컬에서 로컬 날짜를 KST보다 하루 늦게 만들자 실제로 실패했다. Actions 2회는 KST 15시대라 통과했다.
- 코드가 아니라 테스트의 문제다. 운영 코드는 KST로 맞게 판정한다.
- 고치는 방법은 두 가지다. 정해 주십시오.
  - 테스트의 "오늘"을 KST로 바꾼다(권장).
  - `tests.yml`에 `TZ: Asia/Seoul`을 준다. 이 방법은 수집(UTC에서 돎) 코드의 `date.today()` 사용(`_utils.recency_score`, 구글·네이버 수집 기간, KASB 일정 등)이 UTC에서 어떻게 도는지를 테스트가 못 보게 가린다.

### 1-b. Playwright 9개 실패(UTC−12)는 Actions와 무관

- 이 테스트들은 페이지 시계를 `2026-11-20 10:00`(시간대 없는 시각)으로 고정한다. 그 시각을 브라우저의 시간대로 읽는다.
- UTC−12에서는 KST로 다음 날이 되어 실패했다. Actions(UTC)에서는 KST 19시, 같은 날이라 통과한다. 실제 Actions에서도 14개 모두 통과했다.
- 시계를 고정하므로 언제 돌려도 결과가 같다.

### 1-c. 실제 데이터 파일을 고정해 둔 테스트 2개 — 데이터가 바뀌면 실패

- `tests/test_assembly_pipeline.py::test_real_watchlist_has_no_closed_bills_yet`: "닫힌 관심 의안이 없다"를 확인한다. 세법 대안이 공포돼 봇이 `bills_watch.yml`을 닫으면 실패한다. 그 봇 커밋은 경로 조건상 테스트를 돌리므로 그날 빨간불이 뜬다. 직전 작업에서 제가 넣은 테스트이고, 그때 고쳐야 한다.
- `tests/test_assembly.py::test_real_watchlist_file`: 의안번호 목록 7개를 그대로 비교한다. 대안 번호를 추가하는 등 목록을 고치면 실패한다.

### 1-d. 그 밖에 확인한 것

- **네트워크**: 차단 상태로 로컬 전체(1,128개)와 Actions 전체를 돌렸다. 외부 접속 시도는 0건이다. 네트워크를 쓰는 코드는 전부 모킹돼 있다.
- **파일 경로·OS**: 리눅스(대소문자 구분 파일 시스템, UTF-8 기본)에서 통과했다. 경로 대소문자나 인코딩 문제는 없었다.
- **Python 버전**: 로컬 3.14, Actions 3.12.16 모두 통과했다.
- **환경변수**: 로컬에도 메일·API 시크릿 환경변수가 없다. 시크릿이 없는 Actions와 조건이 같다.
- **바로잡을 점**: 지시서에는 "Playwright 테스트가 로컬에서도 건너뜀"이라고 돼 있다. 이 PC에는 Playwright와 Chromium이 설치돼 있어 14개가 **실제로 돌고 통과한다**. 로컬 전체 실행 30초 가운데 약 21초가 이 14개다.

## 2. 걸리는 시간

| 실행 | 테스트 | 작업(job) 전체 | 실행 전체(대기 포함) |
|---|---|---|---|
| Actions 1회차 | 3.03초 | 16초 | 19초 |
| Actions 2회차(차단 확인 단계 추가) | 3.72초 | 13초 | 17초 |
| 로컬(Playwright 포함) | 29~33초 | — | — |
| 로컬(Playwright 제외) | 7.9초 | — | — |

가장 느린 테스트는 `test_bill_cards_do_not_change_existing_items`(0.35초)이다. 의존성 설치는 pip 캐시로 2~6초 걸렸다.

## 3. Playwright를 Actions에서 돌릴지 — 의견만(결정 안 함)

- 임시 측정 워크플로를 따로 만들어 브랜치에서만 한 번 돌렸다. main에는 없다.

  | 단계 | 시간 |
  |---|---|
  | `pip install playwright` | 2초 |
  | `playwright install --with-deps chromium`(131 MiB) | 16초 |
  | 테스트 14개 | 5.1초(전부 통과) |
  | 작업 전체 | 29초 |

- **의견: 생각보다 가벼우니 돌리는 쪽을 권한다. 단, 본 테스트와 다른 작업(job)으로 둔다.**
  - 같은 워크플로 안의 병렬 작업이면 전체 대기 시간은 약 30초 남짓으로 거의 늘지 않는다.
  - 이 14개는 `site/app.js`의 주소(기간 필터) 동작을 검증하는 유일한 테스트다. 화면 코드는 다른 테스트가 전혀 보지 않는다.
  - 따로 두면 브라우저 설치가 실패해도(Playwright 다운로드 서버 장애 등) 본 테스트 결과는 영향받지 않는다.
- 주의할 점:
  - 브라우저 설치 단계는 외부(Playwright 다운로드 서버, apt)에 나간다. 테스트 자체는 `file://`로 화면을 열어 외부에 안 나간다.
  - Playwright 버전을 고정하지 않으면 어느 날 브라우저 버전이 바뀌어 결과가 달라질 수 있다. 돌린다면 버전 고정을 권한다.
  - 건너뛰기를 고른다면 지금 상태(importorskip으로 1건 건너뜀) 그대로 두면 된다.

## 판단해 주셔야 할 것

1. 1-a(`test_today_is_upcoming`)를 테스트 수정과 `TZ` 지정 중 어느 쪽으로 할지 정해 주십시오. 고치기 전에는 00~09시(KST) push에서 빨간불이 뜹니다.
2. 1-c 두 테스트를 지금 고칠지, 데이터가 바뀔 때 고칠지 정해 주십시오.
3. Playwright를 Actions에서 돌릴지(위 3번 의견) 정해 주십시오.
