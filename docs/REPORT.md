# 12-02 예약 실행 상태 (2026-12-02 16:55 KST 확인)

직전 보고(증권발행공시규정 고시 필터 탈락 조사 + 덧붙임)는 029d4f9의 이 파일에 있다.

확인만 했다. 수동 실행하지 않았고 코드·설정은 고치지 않았다. 모든 사실은 `gh`로 확인했다. 시각은 KST다.

## 요약

- **12-02 예약 실행은 확인 시점(16:55)까지 하나도 생성되지 않았다.** 06:37·10:37·14:37 세 개 모두 없다. 대기·진행 중인 실행도 없다.
- 12-01 19:09 실행(`ref: main` 적용 후 첫 예약 실행)의 checkout은 **정상**이었다. 그 실행은 커밋·push까지 성공했다.
- `ref: main`은 잡 안의 checkout 단계 설정이다. 실행이 생성되지 않는 것과 이어지는 경로는 찾지 못했다. b40faaa 뒤에도 예약 실행 1건이 생성됐다(12-01 19:09).
- cron 세 줄은 기본 브랜치(main)의 YAML에 있고 워크플로는 `active`다. 하지만 **GitHub 쪽 예약 등록 여부는 확인할 방법이 없었다.** REST API와 `gh workflow view`는 등록된 schedule을 보여 주지 않는다.
- **원인은 모른다.**

## 1. 12-01 19:13 이후 실행

`gh run list --limit 15` 실행 결과다. 12-01 19:13 이후 **생성**된 실행은 0건이다. 기준점 앞뒤를 보이려고 최근 3건을 함께 적는다.

| run id | 이벤트 | 상태 | 결론 | 생성 | 종료 | head |
|---|---|---|---|---|---|---|
| 46623760890 | schedule | completed | success | 12-01 19:09:39 | 12-01 19:13:52 | c4f0b0d |
| 46602081822 | workflow_dispatch | completed | success | 12-01 16:53:16 | 12-01 16:58:30 | 3a30d8a |
| 46382232254 | push | completed | success | 11-30 17:30:06 | 11-30 17:34:09 | 14cc35b |

- 교차 확인: `gh api "repos/{owner}/{repo}/actions/runs?created=>=2026-12-01T10:00:00Z"` 결과는 `total_count` **1**(46623760890)이다.
- `gh run list --status`로 queued·in_progress·waiting·requested·pending을 각각 조회했다. 모두 **0건**이다.
- 오늘 push 3건(d4a6942 08:52, 99bb460 13:08, 029d4f9 13:28)은 실행을 만들지 않았다. 셋 다 `docs/`·`sources/`만 바꿨다. push 트리거는 `paths: site/**, data/**`(crawl.yml 42–46행)라서 정상 동작이다.

## 2. 오늘 cron 세 개

| cron (UTC) | KST | 생성 여부 | 확인 시점까지 경과 |
|---|---|---|---|
| `37 21 * * *` | 06:37 | **생성 안 됨** | 10시간 18분 |
| `37 1 * * *` | 10:37 | **생성 안 됨** | 6시간 18분 |
| `37 5 * * *` | 14:37 | **생성 안 됨** | 2시간 18분 |

- 실패한 실행이 없으므로 `--log-failed`로 볼 것이 없다. 성공했는데 커밋이 없는 실행도 없다.
- 지연인지 누락인지는 아직 단정할 수 없다. 최근 예약 실행은 cron보다 4~8시간 늦게 생성되곤 했다(12-01 기록). 그 기준으로 10:37·14:37은 아직 지연 범위 안이다. 06:37은 10시간이 넘었고, 12-01 06:37 누락 때와 같은 양상이다.
- 12-01 19:09 실행이 세 cron 중 어느 것에서 나왔는지는 **확인 불가**다. 실행 객체와 로그에 어느 cron인지 나오지 않는다.
  - 3회 cron(23d51a4)의 push는 12-01 17:06이고, 14:37 KST(05:37 UTC) 슬롯보다 뒤다.
  - 그래서 이 실행이 새 14:37 cron의 지연분인지, 다른 슬롯인지 모른다.

## 3. `ref: main`(b40faaa)의 영향 — 12-01 19:09 실행 crawl 잡

- 잡 결과: crawl·build·deploy 모두 success, detect는 skipped(push 전용)다. crawl의 스텝 1~8과 post 스텝도 전부 success다.
- checkout 로그(발췌, 그대로):

```
##[group]Run actions/checkout@v4
  ref: main
[command]/usr/bin/git -c protocol.version=2 fetch --no-tags --prune --no-recurse-submodules --depth=1 origin +refs/heads/main*:refs/remotes/origin/main* +refs/tags/main*:refs/tags/main*
##[group]Checking out the ref
[command]/usr/bin/git checkout --progress --force -B main refs/remotes/origin/main
[command]/usr/bin/git log -1 --format=%H
c4f0b0d4bc52cfdbfebb3ac5176e20a524097a9c
```

- 받은 SHA `c4f0b0d`는 그때의 main 끝이자 이 실행의 head SHA다.
- 커밋 단계 로그:

```
[main 1f41b5a] chore: 정책 데이터 갱신 2026-12-01
   c4f0b0d..1f41b5a  main -> main
```

- 경고는 Node.js 20 deprecated 안내뿐이었다. 이전 실행에도 있던 것이다.
- **판단**: checkout은 정상이었다. `ref`는 실행이 생성된 뒤 잡 안에서만 쓰이는 값이다. 실행 생성 단계에 영향을 주는 경로는 찾지 못했다. 근거는 b40faaa 뒤에 예약 실행 1건이 실제로 생성·성공했다는 점이다. 다만 생성되지 않은 실행에는 로그가 없다. 그래서 "관계없다"를 로그로 증명할 수는 없다.

## 4. cron 등록 여부

- `gh workflow view crawl.yml --yaml --ref main`: 기본 브랜치 YAML에 cron 세 줄이 있다(`37 21`·`37 1`·`37 5`).
- `gh api .../actions/workflows/306938921`: `state: active`, `path: .github/workflows/crawl.yml`이다.
- 저장소: `default_branch: main`, `archived: false`, `disabled: false`, 마지막 push 2026-12-02T04:28:40Z.
- Actions 권한: `enabled: true`, `allowed_actions: all`.
- **GitHub 쪽에 schedule이 실제로 등록돼 있는지는 확인 불가다.**
  - REST API의 workflow 객체에는 schedule 정보가 없다. `gh workflow view` 출력에도 없다(최근 실행 목록만 나온다).
  - Actions 웹 페이지는 이번에 열어 보지 않았다.
  - 등록이 됐는지 간접 판단할 유일한 근거는 실행이 생성되는지다. 오늘은 그것이 0건이다.
- YAML 문법 오류였다면 push 때 실패 실행(잡 0개)이 남았을 것이다. 그런 실행은 없다. b40faaa 뒤 예약 실행이 실제로 돌았으므로 YAML은 파싱됐다.

## 모르는 것

- 오늘 예약 실행이 하나도 생성되지 않은 원인
- 세 cron이 GitHub 스케줄러에 등록돼 있는지
- 12-01 19:09 실행이 어느 cron에서 나왔는지

## 다음에 볼 것(제안, 미실행)

- 오늘 밤 또는 내일 아침에 `gh run list`를 다시 본다. 10:37·14:37분이 늦게라도 생성되는지 확인한다(지연인지 누락인지 가르기).
- Actions 웹 페이지에서 이 워크플로의 schedule 표시와 "disabled" 배너 여부를 사람이 직접 본다.
- 수동 실행(workflow_dispatch)은 원인 확인 뒤에 할지 정하신다. 이번에는 하지 않았다.
