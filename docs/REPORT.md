# crawl 잡 checkout에 ref: main (2026-12-01)

직전 보고(cron 3회화)는 23d51a4의 이 파일에 있다. 그중 "2. 동시 실행 방지"의 구멍을 막는 후속 조치다. 워크플로 변경은 b40faaa다.

## 바꾼 것

`.github/workflows/crawl.yml`의 crawl 잡 첫 단계만 바꿨다.

```yaml
      # 2026-12-01: ref 없으면 실행 생성 시점 SHA를 받아, concurrency로 대기하던 실행이 앞 실행의 push(data/·site/)를 못 보고 돌다 rebase 충돌한다(11-27 run 45952748962, site/data.json 등 6파일).
      - uses: actions/checkout@v4
        with:
          ref: main
```

- 바꾸지 않은 것:
  - fetch-depth를 포함한 다른 설정, detect·build·deploy 잡
  - cron, 수집 로직·필터·메일 내용
  - `RUN_GAP_WARN_HOURS = 30`
- `docs/NEXT.md`의 "2026-12-01 기록" 절에 후속 항목을 추가했다.

## 확인 1. `ref: main`으로 깨지는 데가 있는가 → 찾지 못했다

먼저 동작을 확인했다. `ref`를 주면 checkout은 이벤트 SHA가 아니라 **체크아웃 시점의 `refs/heads/main`**을 받는다. build 잡(이미 `ref: main`)의 run 46343832071 로그가 근거다.

```
fetch ... origin +refs/heads/main*:refs/remotes/origin/main* ...
git checkout --progress --force -B main refs/remotes/origin/main
git log -1 --format=%H  →  1d63ebf…   (이 실행의 이벤트 SHA는 4e8bda4)
```

로컬 브랜치는 전과 똑같이 `main`(origin/main 추적)이다. ref 없던 crawl 잡도 `-B main refs/remotes/origin/main`이었고, 차이는 받아 오는 커밋뿐이다.

| 단계 | 전제 | 영향 |
|---|---|---|
| **이전 data.json 백업** (`cp site/data.json /tmp/pw_prev_data.json`) | 체크아웃된 `site/data.json`이 "지난번에 반영·발송까지 끝난 상태"라는 것 | **오히려 전제에 맞게 된다.** 전에는 대기 실행이 앞 실행 이전의 data.json을 기준으로 삼았다. 그러면 앞 실행이 이미 메일로 보낸 항목을 다시 신규로 볼 수 있었다(sent_log도 같이 낡았으므로). 이제 기준점이 최신이다. |
| **`git pull --rebase origin main` → push** | 로컬이 `main` 브랜치이고 origin/main 위에 커밋 하나를 올린다는 것 | 그대로 성립한다. 실행 도중(수집 3~4분)에 사용자가 push하는 경우는 전처럼 이 단계가 받는다. 사용자가 같은 데이터 파일을 건드리면 여전히 충돌할 수 있지만, 이번 변경과는 무관하다. |
| detect 잡 | `github.event.before/after`로 diff | 자기 checkout(fetch-depth 0)을 따로 쓰므로 영향 없다. |
| push 트리거 crawl (summary_cache 변경 시) | push된 요약 캐시를 읽는다 | 최신 main에는 그 push가 이미 들어 있으므로 영향 없다. |
| 메일·first_seen·sent_log | 최신 이력을 읽는다 | 대기 실행에서도 최신을 읽는다. 이 부분이 고치려던 것이다. |

변경으로 달라지는 점(깨짐은 아님):

- **워크플로 정의와 코드 버전이 어긋날 수 있다.** 워크플로 YAML은 여전히 이벤트 SHA 기준으로 읽힌다. 코드(`sources/`)는 체크아웃 시점의 main이다. 실행 생성과 시작 사이에 crawl.yml 자체가 바뀌면 옛 YAML로 새 코드를 돌린다. 지금 구조에서 문제가 될 조합은 찾지 못했다.
- **main 이외 브랜치에서 workflow_dispatch를 하면 이제도 main 코드로 수집한다.** 커밋·push는 원래부터 `origin main` 고정이었다. 지금 그렇게 쓰는 경우는 없다.

## 확인 2. 11-27 중복 메일이 실제로 나갔는가 → 나가지 않았다(로그로 확인)

run 45952748962(`gh run view --log`)에서 본 것:

- crawl 체크아웃: `fetch ... +99389f9…:refs/remotes/origin/main` → `git log -1` = **99389f9**. 이벤트 SHA다.
- 메일 단계 출력 전체(설정 로그 제외):
  ```
  [tax] 활성 세목 6개: ...
  [main] 개별 제외 id 2개(설정 파일)
  [notify_mail] 신규 항목이 없어 메일을 보내지 않습니다.
  ```
- 커밋 단계: `pull --rebase` 시점에 origin/main은 `99389f9..85c873c`였다. 앞 실행(45952476291)의 봇 커밋 85c873c를 놓친 것이다. 충돌한 파일은 6개다: `ops_state.json`, `source_cache.json`, `source_health.json`, `EFFECTIVE_DATE_GAPS.md`, `EXCLUDED_LOG.md`, `site/data.json`.

`sent_log.json`의 11-27 기록 대조(`git log -- data/sent_log.json`):

| 커밋 | 시각(KST) | 내용 |
|---|---|---|
| 53cc876 | 12:49 | 그날 예약 실행 봇 커밋 |
| e6588f9 | 14:23 | 감리지적사례 56건 "처리됨" 수동 기록 |

- 둘 다 45952748962가 받은 99389f9에 이미 들어 있었다. 놓친 85c873c는 `sent_log.json`을 바꾸지 않았다(위 6파일에 없다).
- 따라서 이 실행의 sent_log는 낡지 않았다. 메일 판정 결과도 신규 0건이라 발송하지 않았다.
- **한계**: 받은편지함은 보지 않았다. "나가지 않았다"는 근거는 실행 로그와 sent_log 이력이다.

## 검증

- `python -m pytest -q` → **998 passed**(28.3s).
- YAML 파싱: crawl 첫 단계가 `{'uses': 'actions/checkout@v4', 'with': {'ref': 'main'}}`다. detect는 `fetch-depth: 0` 그대로, schedule 3개도 그대로다.
- 이 push는 `.github/`·`docs/`만 바꾸므로 push 트리거 실행이 생기지 않는다. 수동 실행도 하지 않았다.

## 미검증 (다음 실행 후 확인)

- 다음 예약 실행 crawl 잡 로그의 `fetch`가 `+refs/heads/main*`이고, `git log -1`이 이벤트 SHA가 아니라 최신 main인지.
- 두 실행이 실제로 줄 섰을 때 뒤 실행이 충돌 없이 성공하는지. 자연 발생을 기다려야 한다.
- 직전 보고의 미검증 항목(cron 3개 생성, 하루 커밋 수, `RUN_GAP_WARN_HOURS` 재산정)은 그대로 남아 있다.
