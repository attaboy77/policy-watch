# 접속 식별자(User-Agent)에서 개인 메일 주소 제거 (2026-12-09)

직전 보고(국회 의안정보시스템 조사)는 7a17905의 이 파일에 있다.

## 바꾼 곳 — 3곳(파일 3개, 각 1줄)

연락처 자리의 개인 메일 주소를 공개 저장소 주소 `+https://github.com/attaboy77/policy-watch`로 바꿨다. 봇·브라우저 식별 부분은 그대로 뒀다.

| 위치 | 전 | 후 |
|---|---|---|
| `sources/_http.py:15` `USER_AGENT`(모든 소스 기본 UA) | `PolicyWatchBot/1.0 (+https://github.com/; contact: <개인 메일>)` | `PolicyWatchBot/1.0 (+https://github.com/attaboy77/policy-watch)` |
| `sources/official/fss.py:39` `FSS_UA`(금감원 전용 브라우저형 UA) | `… Safari/537.36 (contact: <개인 메일>, project: policy-watch)` | `… Safari/537.36 (+https://github.com/attaboy77/policy-watch)` |
| `docs/SOURCE_PROBE.md:49` 금감원 조사 기록에 적힌 같은 UA | 위와 같음 | 위와 같음 |

- 금감원 UA는 브라우저형 문자열을 그대로 뒀다. 그 사이트에서 사용자가 확인해 정한 형식이라서다(SOURCE_PROBE 금감원 절). 괄호 안 연락처만 바꿨다.
- `fss.py`와 `SOURCE_PROBE.md` 두 곳은 개인정보 보호 훅이 Claude의 편집을 막았다. 그래서 사용자가 치환 스크립트를 직접 실행했다(각 1건 치환). 스크립트는 그 괄호 구간만 정규식으로 바꿨고 메일 주소 문자열은 들어 있지 않았다.

## 확인

- **테스트**: `python -m pytest -q`가 **1,080 통과**다. UA 문자열을 검사하는 테스트는 없었다(`tests/`에서 `USER_AGENT`·`FSS_UA`·`PolicyWatchBot`·`User-Agent`·`contact:` 0건). 그래서 고친 테스트는 없다.
- **재검사**: 추적 파일 전체에서 그 메일 주소는 **0건**이다.

## 저장소 전체 개인 식별 정보 점검

`git ls-files` 전체(코드·문서·설정·테스트·데이터)를 메일 주소 형식과 전화번호 형식(휴대전화·지역번호)으로 훑었다.

| 찾은 것 | 위치 | 판단 |
|---|---|---|
| 개인 메일 주소 | 위 3곳 | **바꿈** |
| `u@gmail.com`, `a@x.com`, `b@x.com`, `c@x.com`, `o@x.com` | `tests/test_notify_mail.py` 등 테스트 4개(80여 곳) | 테스트용 가짜 주소. 그대로 둠 |
| `user@gmail.com` | `sources/notify_mail.py:672` 주석 | 형식 예시. 그대로 둠 |
| 금감원 공식 문의 주소(`…@fss.or.kr`) | `data/summary_cache.json`, `site/data.json` | 공공기관 공개 주소(설명회 신청처). 그대로 둠 |
| 봇 커밋용 `…@users.noreply.github.com` | `.github/workflows/crawl.yml:143` `git config user.email` | 커밋 작성자 정보라 **건드리지 않음**(지시대로) |
| `attaboy77` | `sources/notify_mail.py:80`·`crawl.yml:132`(대시보드 주소), `docs/NEXT.md` 2곳, 이번 UA 3곳 | 공개 저장소 소유 계정. 그대로 둠 |
| 전화번호 | 없음 | - |
| 로컬 경로(`C:\Users\…`)·실명 | 없음 | - |

## 남은 것

- **git 이력에는 주소가 남아 있다.** 이전 커밋의 `_http.py`·`fss.py`·`SOURCE_PROBE.md`다. 지우려면 이력 재작성과 강제 push가 필요하다. 지시 범위가 아니어서 하지 않았다.
- 커밋 작성자 정보(로컬 `git config`, 각 커밋의 author)는 별건이라 손대지 않았다.
