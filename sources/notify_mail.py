# -*- coding: utf-8 -*-
"""신규 항목 메일 알림 (GitHub Actions 수집 후 실행, 2026-09-02 사용자 요청).

실행: python -m sources.notify_mail

환경변수:
  CURRENT_DATA_JSON   현재 site/data.json 경로 (기본 "site/data.json")
  PREV_DATA_JSON      수집 실행 "전"에 백업해둔 이전 data.json 경로(신규 판정
                       기준점). 워크플로가 채워준다 — 없으면 신규 판정을 못 해
                       스킵(단, FORCE_MAIL이면 "신규 0건"으로 간주하고 진행).
  FORCE_MAIL          "true"면 신규가 없어도 발송(테스트용).
                       workflow_dispatch 입력값을 워크플로가 여기로 전달한다.
  GMAIL_USER          발신 Gmail 계정
  GMAIL_APP_PASSWORD  Gmail 앱 비밀번호
  MAIL_TO             수신자. 쉼표로 구분하면 여러 명(향후 확장 대비, 2026-09-02 지시)
  MAIL_TO_ADMIN       운영 알림([점검] 메일) 수신자, 쉼표 구분. 비어 있으면 MAIL_TO의
                       첫 번째 주소(2026-11-24 지시, `admin_recipients()`)
  DASHBOARD_URL       메일 하단 링크(기본값 있음)

2026-11-24 사용자 지시 — 운영 알림은 관리자에게만: 소스 실패·부분 실패·구글 URL
복원 실패율 경고는 신규 항목 메일 하단에서 빼고, 제목이 "[Policy Watch][점검] …"인
별도 메일로 MAIL_TO_ADMIN에게만 보낸다(`send_ops_alert()`). 신규 항목이 없는 날에도
경고가 있으면 보낸다. 신규 항목 메일은 지금처럼 MAIL_TO 전원에게.
같은 [점검] 메일에 (1) 조용함 알림 — 마지막 신규 항목 메일 후 QUIET_ALERT_DAYS(3)일이
지나면 공백 구간당 한 통, 제목 "최근 3일간 새 항목 없음 - YYYY.MM.DD" — 과 (2) 수집
건너뜀 경고 — 직전 실행과 RUN_GAP_WARN_HOURS(22)시간 이상 벌어짐 — 를 모은다.
실행 이력은 data/ops_state.json(OPS_STATE_PATH)에 30일치 남긴다(crawl.yml이 커밋).

시크릿(GMAIL_USER/GMAIL_APP_PASSWORD/MAIL_TO) 중 하나라도 없으면 조용히 스킵
하고 종료한다 — 수집·배포 파이프라인은 메일 기능과 무관하게 계속 진행돼야
하므로, 이 모듈은 무슨 일이 있어도(발송 실패 포함) exit 0으로 끝난다
(main()이 전체를 try/except로 감쌈).

발송 조건(2026-09-02 사용자 지시 — 최초안은 "공식만"이었으나 뉴스도 매일
들어오는 게 아니라 도배 걱정 없다고 판단해 변경): 신규 공식(L1/L2) 항목이나
신규 언론(L3) 항목 중 하나라도 있으면 발송. 본문은 공식 기관 발표(제목+요약+
링크) 섹션이 위, 언론 보도(제목+링크만) 섹션이 아래 — 한쪽이 0건이면 그
섹션 자체를 뺀다. 제목의 "신규 N건"은 공식+언론 합계.

2026-09-10 사용자 지시 — 언론(L3) 발행일 필터: 구글 뉴스가 오래된 기사를
뒤늦게 결과에 포함시키는 경우가 있어(id가 처음 보이면 "신규"로 잡힘), 그게
메일에 나가는 걸 원치 않는다. 발행일이 어제·오늘(KST)이 아닌 언론 기사는
"신규"로 잡혀도 메일 본문에서 뺀다(`is_recent_enough_for_mail()` 참고) —
사이트(site/data.json, 대시보드)에는 그대로 실린다, 메일만 뺀다. **공식
(L1/L2) 항목은 면제** — 발표일이 지나도 챙겨야 하는 자료라 이 필터 대상이
아니다. 발행일을 파싱 못 하는 항목(형식이 깨졌거나 결측)은 보수적으로
포함시킨다 — `finalize_item()`이 이미 published_at 결측 시 collected_at
(오늘 날짜)으로 채워두므로 실제로는 이 경우가 사실상 없다(정책적 선택이라기
보다 안전장치).

2026-12-03 사용자 지시 — 신규 항목 메일은 하루(KST) 한 통: cron 3회화(12-01) 뒤 하루 두 통씩
오던 것을 막는다. 수집 횟수는 그대로. 규칙(`mail_hold_reason()`):
  - 08:00(MAIL_EARLIEST_HOUR_KST) 전 실행, 또는 그날 이미 신규 항목 메일을 보낸 뒤의 실행은
    보내지 않고 이번 신규를 data/ops_state.json의 `mail_pending`에 쌓아 둔다.
  - 08:00 이후이고 오늘 아직 안 보냈으면 `mail_pending` + 이번 신규를 한 통으로 보낸다.
    (08:00 이후 첫 실행에 신규가 0건이면 그날 다음 실행이 보낼 수 있다 — 하루 한 통은 그대로.)
  - 보낸 날짜는 ops_state의 `last_mail_date`. 없으면 sent_log의 마지막 날짜로 대신한다.
**왜 `mail_pending`이 필요한가**: 신규 판정은 "직전 실행의 data.json(PREV_DATA_JSON)에 없던 id"라서,
보류한 실행 다음 실행에선 그 항목이 이미 직전 data.json에 있어 신규로 다시 안 잡힌다. sent_log만
안 쓰면 그 항목은 영영 메일로 안 나간다 — 그래서 보류분을 따로 들고 있는다.
sent_log는 여전히 "실제로 메일에 실린 id"만, 발송 성공 뒤에만 기록한다(보류 실행은 안 쓴다).
first_seen.json(화면 '신규' 표시)은 sources.main이 수집 때 따로 쓰므로 이 규칙과 무관하다.
"""
from __future__ import annotations

import html
import json
import os
import smtplib
from datetime import datetime, timezone, timedelta
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.utils import formataddr

from . import _sent_log, _source_health, assembly, policy_briefing
from ._config import CATEGORIES, MAIL_MAX_ITEMS, SOURCE_LABELS
from ._utils import feed_hidden_reason
from .official import fss

_KST = timezone(timedelta(hours=9))
DEFAULT_DASHBOARD_URL = "https://attaboy77.github.io/policy-watch/"


def _now_kst() -> datetime:
    """현재 KST 시각(테스트가 시각을 고정할 수 있게 한 곳으로 모음)."""
    return datetime.now(_KST)


def _now_kst_date_str() -> str:
    return _now_kst().strftime("%Y.%m.%d")


def _now_kst_date_iso() -> str:
    """`_sent_log`가 쓰는 "YYYY-MM-DD" 형식(`_sent_log.DATE_FMT`)."""
    return _now_kst().strftime(_sent_log.DATE_FMT)


def load_items(path: str | None) -> list[dict]:
    """path가 없거나 못 읽으면 빈 리스트. 신규 판정에서 "이전이 통째로 없음"과
    "이전엔 0건이었음"을 구분해야 하므로, 호출부(main)가 파일 존재 여부를
    먼저 확인하고 이 함수는 안전한 로딩만 담당한다.
    2026-12-29: 옛 주소로 저장된 정책브리핑 항목은 새 id로 바꿔 읽는다(직전 data.json과 비교되게)."""
    if not path or not os.path.exists(path):
        return []
    try:
        with open(path, encoding="utf-8") as f:
            return [policy_briefing.relink_item(it) for it in json.load(f).get("items", [])]
    except (OSError, json.JSONDecodeError) as exc:
        print(f"[notify_mail] {path} 읽기 실패: {exc}")
        return []


def load_meta(path: str | None) -> dict:
    """load_items()와 짝 — 같은 파일에서 meta만 뽑아온다(sources_failed 확인용)."""
    if not path or not os.path.exists(path):
        return {}
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f).get("meta", {})
    except (OSError, json.JSONDecodeError) as exc:
        print(f"[notify_mail] {path} 읽기 실패: {exc}")
        return {}


# 2026-09-08: 구글 뉴스 URL 복원 실패율이 이 값을 넘으면 메일 하단에 경고를
# 띄운다 — 사용자 지시("실패율이 높아지면 알 수 있게"). 시도 건수가 너무
# 적으면(예: 1건 중 1건 실패=100%) 노이즈가 크므로 최소 시도 건수도 같이 본다.
DECODE_FAIL_RATE_THRESHOLD = 0.3
DECODE_MIN_ATTEMPTS_FOR_WARNING = 5


def decode_notice_lines(meta: dict) -> list[str]:
    """meta.google_decode_stats를 보고 구글 뉴스 URL 복원 실패율이 높으면
    경고 한 줄을 만든다(임계값 미만이거나 시도 건수가 적으면 빈 리스트)."""
    stats = meta.get("google_decode_stats") or {}
    attempted = stats.get("attempted") or 0
    success = stats.get("success") or 0
    if attempted < DECODE_MIN_ATTEMPTS_FOR_WARNING:
        return []
    failed = attempted - success
    fail_rate = failed / attempted
    if fail_rate <= DECODE_FAIL_RATE_THRESHOLD:
        return []
    pct = round(fail_rate * 100)
    # 2026-11-05: 실패분은 전날 원문 URL을 재사용하거나 빠진다 — 구글 링크로 남는 건 없다.
    # 2026-12-21 사용자 지시: 문구만 바꿨다(판정 기준은 그대로). 0건일 때 "0건은 … 제외"가 뭔가
    # 빠진 것처럼 읽혔다. 빠진 기사는 data.json에 안 남아 다음 실행에서 신규로 다시 잡힌다 —
    # 이력에서 빠졌던 15건이 전부 그 뒤 화면에 나타났다. 영구 손실이 아님을 문장에 드러낸다.
    reused = stats.get("reused") or 0
    unresolved = stats.get("unresolved") or 0
    if unresolved:
        tail = f"새 기사 {unresolved}건은 원문 주소를 못 찾아 이번엔 빠졌고, 다음 실행에서 다시 수집된다"
    else:
        tail = "빠진 기사 없음"
    detail = f" — 전날 원문 URL 재사용 {reused}건, {tail}"
    return [f"구글 뉴스 URL 복원 실패율 높음: {failed}/{attempted}건 실패({pct}%){detail}"]


FAILING_SINCE_UNKNOWN = " (연속 실패 — 시작일 기록 없음)"


_BLANKED_FIELD_LABELS = {"summary": "요약", "impact": "실무영향"}


def blanked_notice_lines(meta: dict) -> list[str]:
    """2027-01-02: 스키마에 안 맞아 비운 칸(meta.blanked_fields, `_schema.blank_invalid_text`)을 한 줄씩."""
    return [f"{_BLANKED_FIELD_LABELS.get(b.get('field'), b.get('field'))} 칸을 비움 — "
            f"「{b.get('title')}」: {b.get('reason')}"
            for b in meta.get("blanked_fields") or []]


def failing_days(failing_since: str | None, today) -> int | None:
    """실패 시작 날짜부터 오늘까지 며칠째인지(같은 날이면 1). 날짜가 없거나 깨졌으면 None."""
    start = _parse_date_str(failing_since)
    if start is None:
        return None
    return max((today - start).days, 0) + 1


def fallback_notice_lines(meta: dict, today=None) -> list[str]:
    """2026-09-07: meta.sources_failed 중 전일 캐시로 대체된(used_fallback) 소스를
    "OO 수집 실패로 전일 데이터 사용" 한 줄씩으로 뽑는다. 연속 실패 중이면
    "(연속 N일째)"를 붙여 며칠째 안 고쳐지고 있는지 바로 보이게 한다.

    2026-12-03: N은 실패 시작 날짜(`failing_since`, `_source_health.record_failure`)부터 오늘(KST)까지
    일수다. 예전엔 consecutive_failures(실행 횟수)를 그대로 써서 하루 3회 실행이면 하루 만에 "3일째"가
    됐다. failing_since가 없으면(필드 도입 전 데이터·도입 전부터 이어진 실패) 횟수로 추정하지 않고
    FAILING_SINCE_UNKNOWN을 붙인다."""
    today = today or _now_kst().date()
    lines = []
    for src in meta.get("sources_failed") or []:
        if not src.get("used_fallback"):
            continue
        label = SOURCE_LABELS.get(src.get("name"), src.get("name"))
        days = failing_days(src.get("failing_since"), today)
        streak = f" (연속 {days}일째)" if days else FAILING_SINCE_UNKNOWN
        lines.append(f"{label} 수집 실패로 전일 데이터 사용{streak}")
    return lines


def find_new_items(prev_items: list[dict], current_items: list[dict],
                    sent_ids: set[str] | None = None) -> list[dict]:
    """id 기준 신규 항목만 추출.

    2026-09-10: `sent_ids`(과거에 실제로 메일 발송된 id, `_sent_log` 참고)가
    주어지면 그것도 함께 제외한다 — 구글 뉴스 RSS 결과가 매일 달라져 어제
    빠졌던 기사가 오늘 PREV_DATA_JSON 비교만으로는 "신규"로 재판정되는 걸
    막기 위함(PREV_DATA_JSON 비교를 대체하는 게 아니라 그 위에 얹는 추가
    필터 — 인자를 안 주면 기존 동작 그대로)."""
    prev_ids = {it.get("id") for it in prev_items}
    excluded_ids = prev_ids | (sent_ids or set())
    return [it for it in current_items if it.get("id") not in excluded_ids]


def seed_fss_aux(ops_state: dict, current_items: list[dict], meta: dict, today) -> set[str]:
    """2026-12-29: 금감원 보조 분류(`fss.aux_category`)를 넣은 뒤 첫 실행에서, 이미 게시돼 있던 자료를
    메일 없이 넘긴다. 넘긴 id 집합을 돌려준다(신규 판정에서 뺀다).

    첫 실행에 있던 id를 ops_state["fss_aux_seed"]에 적고 done으로 닫는다. 그 뒤 처음 보는 id는 평소처럼
    메일로 나간다. 메일에 실린 적이 없으므로 sent_log에는 쓰지 않는다. 첫 실행에서 보도자료 게시판을
    못 읽었으면 닫지 않고 다음 실행으로 미룬다(안 그러면 복구된 날 한꺼번에 나간다)."""
    seed = ops_state.setdefault("fss_aux_seed", {"done": None, "ids": []})
    if not seed["done"]:
        aux = [it for it in current_items if fss.is_aux_item(it)]
        seed["ids"] = sorted(set(seed["ids"]) | {it["id"] for it in aux})
        failed = {f.get("name") for f in meta.get("sources_failed") or []}
        press_read = ("fss" in (meta.get("sources_ok") or []) and "fss_press" not in failed)
        # 옛 캐시에는 보조 분류 자료가 없다 — 하나라도 있으면 게시판을 실제로 읽은 것이다.
        if press_read or any(fss.part_of(it) == "press" for it in aux):
            seed["done"] = today.isoformat()
            print(f"[notify_mail] 금감원 보조 분류 첫 실행 — 이미 게시된 {len(seed['ids'])}건은 메일 없이 화면에만 둡니다.")
    return set(seed["ids"])


_HIDDEN_REASON_LABELS = {"static": "상설 자료", "foreign": "해외기준", "meeting": "위원회 회의 예정"}


def exclude_bill_progress(items: list[dict]) -> tuple[list[dict], int]:
    """2026-12-11: 국회 관심 의안 카드 중 메일 단계(본회의 의결·공포)가 아닌 것을 뺀다.
    접수~법사위 단계 카드(`bill.mail` False)는 화면에만 둔다 — 의안을 목록에 새로 적은 날에도
    메일이 나가지 않게(사용자 결정: 새 항목은 본회의 의결과 공포 두 가지만)."""
    kept = [it for it in items if (it.get("bill") or {}).get("mail", True)]
    return kept, len(items) - len(kept)


def bills_watch_alert_lines(current_items: list[dict], ops_state: dict, today,
                            watch_path: str | None = None) -> list[str]:
    """2026-12-11: 국회 관심 의안 목록이 낡았을 때의 [점검] 한 줄(`assembly.watch_status_lines`).

    같은 날 반복은 기존 ops_alert_sent가 막는다. 그 장치는 하루 단위라 그것만으로는 상태가 이어지는
    동안 매일 [점검]이 나가므로, 같은 문구(= 같은 상태: 건수·마지막 날짜가 같음)는 한 번 보낸 뒤
    다시 넣지 않는다(`ops_state["bills_watch_alert_for"]`). 목록이 갱신돼 조건이 풀리면 기록을 지워,
    다음에 다시 낡으면 또 알린다."""
    path = watch_path or os.environ.get("BILLS_WATCH_PATH", assembly.WATCH_PATH)
    try:
        watch = assembly.load_watchlist(path)
    except (OSError, ValueError) as exc:
        return [f"국회 관심 의안 목록({path})을 읽지 못했습니다: {type(exc).__name__}"]
    except Exception as exc:  # noqa: BLE001 - yaml 오류 등
        return [f"국회 관심 의안 목록({path})을 읽지 못했습니다: {type(exc).__name__}"]
    cards = [it for it in current_items if it.get("bill")]
    lines = assembly.watch_status_lines(watch, cards, today)
    if not lines:
        ops_state.pop("bills_watch_alert_for", None)
        return []
    return [ln for ln in lines if ln != ops_state.get("bills_watch_alert_for")]


def mark_bills_watch_alert_sent(sent_lines: list[str], ops_state: dict) -> None:
    for ln in sent_lines:
        if ln.startswith("국회 관심 의안 목록을 갱신할 때입니다"):
            ops_state["bills_watch_alert_for"] = ln


def exclude_hidden_items(items: list[dict]) -> tuple[list[dict], dict[str, int]]:
    """화면 기본 조회와 같은 제외 사유(`_utils.feed_hidden_reason`)가 있는 항목을 뺀다.

    2026-10-14 상설 자료(옛 기준 문서가 수집 누락 후 복귀하며 재발송되던 것)에서 시작해,
    2026-10-20 해외기준·위원회 회의 예정까지 화면과 같은 판정으로 맞췄다.
    (남은 항목, 사유별 제외 건수)를 돌려준다."""
    kept, dropped = [], {}
    for it in items:
        reason = feed_hidden_reason(it)
        if reason:
            dropped[reason] = dropped.get(reason, 0) + 1
        else:
            kept.append(it)
    return kept, dropped


# 2026-09-10: "어제·오늘"의 "어제"만큼 며칠 전까지 허용할지. 0=오늘만,
# 1=어제·오늘(현재 사용자 요청 범위).
MAIL_NEWS_RECENCY_DAYS = 1


def _parse_date_str(s: str | None):
    """"YYYY-MM-DD"(또는 그 앞부분이 그 형식인) 문자열을 date로. 실패하면 None."""
    if not s:
        return None
    try:
        return datetime.strptime(s[:10], "%Y-%m-%d").date()
    except ValueError:
        return None


def is_recent_enough_for_mail(published_at: str | None, today: object | None = None) -> bool:
    """L3(언론) 항목의 발행일이 메일에 실을 만큼 최근(어제·오늘, KST)인지.

    날짜를 파싱 못 하면(결측/형식 오류) 보수적으로 True(포함) — 위 모듈
    docstring 참고. `today`는 테스트에서 기준일을 고정하기 위한 것으로,
    `datetime.date` 인스턴스를 받는다(생략하면 오늘 KST 날짜).
    """
    base = today or _now_kst().date()
    d = _parse_date_str(published_at)
    if d is None:
        return True
    return 0 <= (base - d).days <= MAIL_NEWS_RECENCY_DAYS


def is_official(item: dict) -> bool:
    """L1/L2(공식 소스) 여부. 뉴스 어댑터(google_news/naver_news)는 항상
    source.type == "news"로 표시된다(sources/main.py의 NEWS_SOURCES 참고,
    공식 어댑터는 전부 source.type == "official")."""
    return (item.get("source") or {}).get("type") == "official"


def group_by_category(items: list[dict]) -> list[tuple[str, list[dict]]]:
    """CATEGORIES 선언 순서(K-IFRS→세법→내부회계→ESG) 그대로 그룹핑하고, 그룹
    내에서는 최신순(published_at 내림차순)으로 정렬한다."""
    by_cat: dict[str, list[dict]] = {}
    for it in items:
        by_cat.setdefault(it.get("category"), []).append(it)
    ordered = []
    for key, meta in CATEGORIES.items():
        group_items = by_cat.get(key)
        if group_items:
            group_items = sorted(group_items, key=lambda x: x.get("published_at") or "", reverse=True)
            ordered.append((meta["label"], group_items))
    return ordered


def cap_mail_items(new_official: list[dict], new_news: list[dict],
                   limit: int = MAIL_MAX_ITEMS) -> tuple[list[dict], list[dict], int]:
    """2026-11-27: 메일 하루 신규 건수 상한. 메일 본문의 표시 순서(`_sections`: 공식 → 언론,
    각 섹션 안은 `group_by_category` 순서)로 펼쳐 앞에서 `limit`건만 남긴다 — 새 정렬 기준은
    만들지 않는다. 공식이 먼저 오므로 언론 때문에 공식이 잘리는 일은 없다.
    (남긴 공식, 남긴 언론, 잘린 건수)를 돌려준다. `limit`이 None이면 자르지 않는다."""
    ordered = ([it for _, g in group_by_category(new_official) for it in g]
               + [it for _, g in group_by_category(new_news) for it in g])
    if limit is None or len(ordered) <= limit:
        return new_official, new_news, 0
    keep = {id(it) for it in ordered[:limit]}
    return ([it for it in new_official if id(it) in keep],
            [it for it in new_news if id(it) in keep],
            len(ordered) - limit)


def cap_notice_line(total: int, limit: int = MAIL_MAX_ITEMS) -> str:
    """메일 맨 위 한 줄(상한에 걸린 날만)."""
    return f"신규 {total}건 — 많아서 {limit}건만 싣습니다"


def omitted_line(omitted: int) -> str:
    """본문 목록 끝 한 줄(잘린 항목 묶음)."""
    return f"외 {omitted}건 — 대시보드에서 확인"


def parse_recipients(mail_to: str | None) -> list[str]:
    """쉼표로 구분된 수신자 목록 → 공백 제거 + 빈 항목 제외 리스트."""
    if not mail_to:
        return []
    return [addr.strip() for addr in mail_to.split(",") if addr.strip()]


def admin_recipients(mail_to_admin: str | None, mail_to: str | None) -> list[str]:
    """운영 알림 수신자(2026-11-24). MAIL_TO_ADMIN이 비어 있으면 MAIL_TO의 첫 주소 —
    새 시크릿을 등록하지 않아도 관리자(첫 수신자)에게만 가도록."""
    return parse_recipients(mail_to_admin) or parse_recipients(mail_to)[:1]


def _item_link(item: dict) -> str:
    urls = item.get("urls") or {}
    return urls.get("official") or urls.get("news") or ""


def build_subject(count: int, date_str: str | None = None) -> str:
    return f"[Policy Watch] 신규 {count}건 - {date_str or _now_kst_date_str()}"


_FOOTER_NOTE = "이 메일은 신규 항목이 있을 때만 발송됩니다."

# 2026-11-24: 운영 알림(관리자 전용)은 제목 머리로 신규 항목 메일과 구분한다.
OPS_SUBJECT_PREFIX = "[Policy Watch][점검]"
_OPS_FOOTER_NOTE = "운영 알림입니다 — 관리자(MAIL_TO_ADMIN, 없으면 MAIL_TO 첫 주소)에게만 발송됩니다."


def build_ops_subject(summary: str) -> str:
    """예: "[Policy Watch][점검] 최근 3일간 새 항목 없음"."""
    return f"{OPS_SUBJECT_PREFIX} {summary}"


def ops_alert_summary(lines: list[str], date_str: str | None = None) -> str:
    """소스 실패·부분 실패·URL 복원 경고 메일의 제목 요약."""
    return f"수집 경고 {len(lines)}건 - {date_str or _now_kst_date_str()}"


def build_ops_body_text(lines: list[str], dashboard_url: str) -> str:
    out = [f"⚠ {line}" for line in lines]
    out += ["", f"대시보드: {dashboard_url}", _OPS_FOOTER_NOTE]
    return "\n".join(out)


def build_ops_body_html(lines: list[str], dashboard_url: str) -> str:
    parts = ['<div style="font-family:Arial, Helvetica, sans-serif; font-size:14px; '
             'color:#111111; line-height:1.6;">']
    for line in lines:
        parts.append(f'<p style="color:#b45309; margin:0 0 6px;">⚠ {_esc(line)}</p>')
    parts.append('<hr style="border:none; border-top:1px solid #e2e8f0; margin:16px 0;">')
    parts.append(f'<p style="margin:0 0 8px;"><a href="{_esc(dashboard_url)}" style="color:#1a73e8;">'
                 f'대시보드: {_esc(dashboard_url)}</a></p>')
    parts.append(f'<p style="color:#888888; font-size:12px; margin:0;">{_esc(_OPS_FOOTER_NOTE)}</p>')
    parts.append("</div>")
    return "".join(parts)


def send_ops_alert(summary: str, lines: list[str], *, user: str, app_password: str,
                   recipients: list[str], dashboard_url: str) -> bool:
    """운영 알림을 관리자에게만 보낸다(앞으로 생길 다른 운영 알림도 이 함수를 쓴다).
    실패해도 예외를 올리지 않는다 — 뒤이은 신규 항목 메일을 막으면 안 된다."""
    if not (lines and recipients):
        return False
    try:
        send_via_gmail(build_ops_subject(summary), build_ops_body_text(lines, dashboard_url),
                       build_ops_body_html(lines, dashboard_url), recipients, user, app_password)
    except Exception as exc:  # noqa: BLE001
        print(f"[notify_mail] 운영 알림 발송 실패(무시하고 계속): {exc}")
        return False
    print(f"[notify_mail] 운영 알림 발송: {summary} → 관리자 {len(recipients)}명")
    return True


# ── 조용함 알림 · 수집 건너뜀 경고 (2026-11-24 사용자 지시) ─────────────────
# 조용함: 마지막 신규 항목 메일 후 이 일수가 지나면 [점검] 메일 한 통(공식·뉴스 구분 없음).
QUIET_ALERT_DAYS = 3
# 수집 건너뜀: 이번 실행과 직전 실행(이전 data.json의 meta.generated_at) 사이가 이 시간 이상.
# 실측(9/1~11/24 실행 125회): 평소 간격 22~25시간, 월요일 지연이 최대 26.8시간,
# 11/24(예약 실행 8시간 지연 + 수동 실행)가 27.3시간 — 30시간 미만이라 이 값으로는 안 걸린다
# (docs/REPORT.md). 예약 실행이 하루 통째로 빠지면 약 48시간이라 걸린다.
# 2026-12-08 30 → 22: 12-01에 cron을 하루 3회(06:37·10:37·14:37 KST)로 늘린 뒤
# 실측 간격(12-05~12-08, 표본 9개)은 최소 5.0h·중앙 7.1h·최대 16.2h. 하루치 실행이
# 빠지면 약 24h가 되는데 30h로는 못 잡는다. 표본이 9개뿐이라 관측 최대(16.2h)에
# 여유를 크게 두고 24h보다는 낮은 22h로 보수적으로 골랐다. 2026년 12월 말에
# 3~4주치 이력으로 다시 잰다(docs/NEXT.md). 전체 이력 적용 결과는 docs/REPORT.md.
RUN_GAP_WARN_HOURS = 22
# 수집 실행 이력(조용함 알림 본문의 "그 기간 수집 실행 횟수"용). crawl.yml이 커밋한다.
OPS_STATE_PATH = "data/ops_state.json"
OPS_STATE_KEEP_DAYS = 30


def load_ops_state(path: str = OPS_STATE_PATH) -> dict:
    """{"runs": [수집 실행 시각 ISO, ...], "quiet_alert_for": 조용함 알림을 보낸 기준 마지막 메일일}."""
    state = _source_health._load(path)
    return state if isinstance(state, dict) else {}


def save_ops_state(state: dict, path: str = OPS_STATE_PATH) -> None:
    _source_health._save(path, state)


def record_run(state: dict, run_iso: str, now: datetime) -> None:
    """이번 실행 시각을 이력에 추가(중복 제외)하고 OPS_STATE_KEEP_DAYS일보다 오래된 건 버린다."""
    cutoff = now - timedelta(days=OPS_STATE_KEEP_DAYS)
    runs = [r for r in (state.get("runs") or []) + [run_iso] if _parse_iso(r) and _parse_iso(r) >= cutoff]
    state["runs"] = sorted(set(runs), key=_parse_iso)


def _parse_iso(s: str | None) -> datetime | None:
    try:
        d = datetime.fromisoformat(s) if s else None
    except ValueError:
        return None
    if d is not None and d.tzinfo is None:
        d = d.replace(tzinfo=_KST)
    return d


def _fmt_kst(d: datetime) -> str:
    d = d.astimezone(_KST)
    return f"{d.month}/{d.day} {d:%H:%M}"


def run_gap_line(prev_iso: str | None, current_iso: str | None,
                 threshold_hours: float = RUN_GAP_WARN_HOURS) -> str | None:
    """직전 수집과 RUN_GAP_WARN_HOURS시간 이상 벌어졌으면 경고 한 줄. 수동 실행 등으로
    간격이 짧으면 None."""
    prev, cur = _parse_iso(prev_iso), _parse_iso(current_iso)
    if not (prev and cur):
        return None
    hours = (cur - prev).total_seconds() / 3600
    if hours < threshold_hours:
        return None
    return f"직전 수집이 {_fmt_kst(prev)}이었습니다 — 약 {round(hours)}시간 걸렀습니다"


def last_mail_date(sent_log: dict[str, str]):
    """발송 이력에서 마지막 신규 항목 메일 날짜(date). 이력이 없으면 None."""
    dates = []
    for v in sent_log.values():
        try:
            dates.append(datetime.strptime(v, _sent_log.DATE_FMT).date())
        except (TypeError, ValueError):
            continue
    return max(dates) if dates else None


def oldest_source_success(health: dict) -> tuple[str, datetime] | None:
    """source_health의 소스별 last_success_at 중 가장 오래된 것 (라벨, 시각)."""
    found = [(name, _parse_iso(h.get("last_success_at"))) for name, h in (health or {}).items()
             if isinstance(h, dict)]
    found = [(n, d) for n, d in found if d]
    if not found:
        return None
    name, when = min(found, key=lambda x: x[1])
    return SOURCE_LABELS.get(name, name), when


def quiet_alert_lines(last_mail, today, runs: list[str], health: dict) -> list[str]:
    """조용함 알림 본문: 기간, 그 기간 수집 실행 횟수, 가장 오래된 소스 마지막 성공 시각."""
    start = last_mail + timedelta(days=1)
    n_runs = sum(1 for r in runs if (d := _parse_iso(r)) and last_mail < d.astimezone(_KST).date() <= today)
    lines = [
        f"마지막 신규 항목 메일: {last_mail:%Y.%m.%d} — 이후 {(today - last_mail).days}일간 새 항목이 없습니다",
        f"그 기간({start.month}/{start.day}~{today.month}/{today.day}) 수집 실행: {n_runs}회",
    ]
    oldest = oldest_source_success(health)
    if oldest:
        lines.append(f"소스별 마지막 성공 시각 중 가장 오래된 것: {oldest[0]} {_fmt_kst(oldest[1])}")
    else:
        lines.append("소스별 마지막 성공 시각: 기록 없음")
    return lines


# ── 신규 항목 메일 하루 한 통 (2026-12-03 사용자 지시, 모듈 docstring 참고) ─────
MAIL_EARLIEST_HOUR_KST = 8
# 보류분(mail_pending)을 이보다 오래 들고 있지 않는다 — 08:00 이후 실행이 며칠 연속 없을 때의 안전장치.
MAIL_PENDING_KEEP_DAYS = 7


def mail_sent_date(ops_state: dict, sent_log: dict[str, str]):
    """마지막 신규 항목 메일 날짜(date). ops_state의 last_mail_date와 sent_log 마지막 날짜 중 늦은 것
    (last_mail_date가 아직 없던 배포 첫날에도 그날 이미 보낸 걸 알아보도록)."""
    dates = [d for d in [_parse_date_str(ops_state.get("last_mail_date")), last_mail_date(sent_log)] if d]
    return max(dates) if dates else None


def mail_hold_reason(now: datetime, ops_state: dict, sent_log: dict[str, str]) -> str | None:
    """이번 실행에서 신규 항목 메일을 보류할 이유. 보내도 되면 None."""
    now = now.astimezone(_KST)
    if now.hour < MAIL_EARLIEST_HOUR_KST:
        return f"{MAIL_EARLIEST_HOUR_KST:02d}:00 전 실행"
    if mail_sent_date(ops_state, sent_log) == now.date():
        return "오늘 이미 신규 항목 메일을 보냄"
    return None


def relink_pending(ops_state: dict) -> None:
    """2026-12-29: 보류분의 정책브리핑 항목을 새 id로 바꾼다(제자리 수정). 같은 자료가 옛 id 여러 개로
    쌓여 있으면 한 건으로 모으고 먼저 보류한 것(held_on)을 남긴다."""
    out: dict[str, dict] = {}
    for item_id, entry in (ops_state.get("mail_pending") or {}).items():
        item = (entry or {}).get("item")
        if item:
            relinked = policy_briefing.relink_item(item)
            if relinked is not item:
                item_id, entry = relinked["id"], {**entry, "item": relinked}
        other = out.get(item_id)
        if other is None or (entry.get("held_on") or "") < (other.get("held_on") or ""):
            out[item_id] = entry
    ops_state["mail_pending"] = out


def merge_pending(ops_state: dict, new_items: list[dict], current_items: list[dict],
                  sent_ids: set[str], today) -> list[dict]:
    """보류분 + 이번 신규를 id 기준으로 합친다(보류분 먼저). 현재 data.json에 같은 id가 있으면 그 최신본을
    쓰고, 없으면(뉴스가 결과에서 빠진 경우 등) 보류할 때의 사본을 쓴다. 이미 발송된 id와
    MAIL_PENDING_KEEP_DAYS일보다 오래 보류된 건 버린다. ops_state["mail_pending"]도 이 결과로 바꾼다."""
    current_by_id = {it.get("id"): it for it in current_items}
    cutoff = today - timedelta(days=MAIL_PENDING_KEEP_DAYS)
    pending: dict[str, dict] = {}
    for item_id, entry in (ops_state.get("mail_pending") or {}).items():
        held = _parse_date_str((entry or {}).get("held_on"))
        if item_id in sent_ids or (held and held < cutoff) or not (entry or {}).get("item"):
            continue
        pending[item_id] = {"held_on": entry["held_on"], "item": current_by_id.get(item_id, entry["item"])}
    for it in new_items:
        item_id = it.get("id")
        if item_id and item_id not in sent_ids and item_id not in pending:
            pending[item_id] = {"held_on": today.isoformat(), "item": it}
    ops_state["mail_pending"] = pending
    return [e["item"] for e in pending.values()]


def drop_already_mailed_news(news: list[dict], sent_keys: dict[str, dict], today
                             ) -> tuple[list[dict], list[tuple[dict, dict]]]:
    """2026-12-09: 언론 기사 중 이미 메일로 보낸 기사와 같은 기사(같은 등록도메인 + 제목 유사도
    ≥ `_sent_log.DUP_TITLE_THRESHOLD`, 최근 `_sent_log.DUP_WINDOW_DAYS`일)를 뺀다. 이번 메일 안에서
    서로 같은 기사인 것도 앞의 것(보류분이 먼저)만 남긴다 — 12-08 더퍼블릭처럼 보류분 사본과 새 대표가
    한 통에 같이 실리는 경우. (남긴 항목, [(뺀 항목, 대응하는 발송 키)])를 돌려준다.
    공식 항목엔 쓰지 않는다 — 같은 제목의 다른 문서(시행령 판본, 감리지적사례 번호)가 흔하다."""
    batch: dict[str, dict] = {}
    kept, dropped = [], []
    for it in news:
        other = (_sent_log.find_mailed_duplicate(it, sent_keys, today)
                 or _sent_log.find_mailed_duplicate(it, batch, today))
        if other:
            dropped.append((it, sent_keys.get(other) or {"title": batch[other]["title"]}))
            continue
        kept.append(it)
        if it.get("id") and it.get("title"):
            batch[it["id"]] = {"date": today.isoformat(), "domain": _sent_log.article_domain(it),
                               "title": it["title"]}
    return kept, dropped


def drop_same_official(items: list[dict]) -> tuple[list[dict], list[tuple[dict, dict]]]:
    """2026-12-29: 메일 한 통 안에서 출처·제목·발행일이 모두 같은 공식 자료는 앞의 1건만 남긴다(id가
    또 갈라졌을 때의 안전장치). 발행일이 다르면 별개다("소득세법 시행령"처럼 제목이 같은 다른 개정).
    셋 중 하나라도 비어 있으면 같다고 보지 않는다. (남긴 항목, [(뺀 항목, 남긴 항목)])."""
    first: dict[tuple, dict] = {}
    kept, dropped = [], []
    for it in items:
        key = ((it.get("source") or {}).get("name"), " ".join((it.get("title") or "").split()),
               (it.get("published_at") or "")[:10])
        if all(key) and key in first:
            dropped.append((it, first[key]))
            continue
        first[key] = it
        kept.append(it)
    return kept, dropped


def _ops_alert_key(line: str) -> str:
    """같은 날 같은 경고를 거듭 보내지 않기 위한 키 — 실행마다 바뀌는 숫자(연속 횟수·실패 건수)는 뺀다."""
    if line.startswith("구글 뉴스 URL 복원"):
        return "decode"
    if line.startswith("직전 수집이"):
        return "gap"
    return line.split(" (연속 ")[0]


def new_ops_alert_keys(lines: list[str], ops_state: dict, today) -> set[str]:
    """오늘 [점검] 메일로 아직 안 보낸 경고 키(2026-12-03: 하루 3회 실행에서 같은 소스 실패 경고가
    세 번 가지 않게)."""
    sent = ops_state.get("ops_alert_sent") or {}
    already = set(sent.get("keys") or []) if sent.get("date") == today.isoformat() else set()
    return {_ops_alert_key(line) for line in lines} - already


def mark_ops_alert_sent(lines: list[str], ops_state: dict, today) -> None:
    sent = ops_state.get("ops_alert_sent") or {}
    keys = set(sent.get("keys") or []) if sent.get("date") == today.isoformat() else set()
    keys |= {_ops_alert_key(line) for line in lines}
    ops_state["ops_alert_sent"] = {"date": today.isoformat(), "keys": sorted(keys)}


def _sections(new_official: list[dict], new_news: list[dict]):
    """텍스트/HTML 두 렌더러가 같은 구조를 공유하도록 공통 추출.
    (섹션 제목, 카테고리별 그룹 목록, 요약 표시 여부) 튜플의 리스트.
    공식은 요약/실무영향까지, 언론은 제목+링크만(요약 없음, 2026-09-02 지시)."""
    out = []
    if new_official:
        out.append(("공식 기관 발표", group_by_category(new_official), True))
    if new_news:
        out.append(("언론 보도", group_by_category(new_news), False))
    return out


def build_body_text(new_official: list[dict], new_news: list[dict], dashboard_url: str, forced: bool = False,
                     fallback_lines: list[str] | None = None, total: int | None = None,
                     omitted: int = 0) -> str:
    """HTML을 못 읽는 클라이언트용 대체본. 링크를 제목에 걸 수 없으니 원문
    그대로("링크: URL") 표시한다 — HTML 버전과 달리 이건 정상(주 경로가 아님).
    `omitted` > 0이면(2026-11-27 상한) 맨 위에 `cap_notice_line(total)`, 목록 끝에
    `omitted_line(omitted)`을 붙인다."""
    lines = []
    if omitted:
        lines.append(cap_notice_line(total))
        lines.append("")
    if forced and not new_official and not new_news:
        lines.append("신규 항목이 없습니다. (workflow_dispatch의 force_mail 옵션으로 강제 발송된 테스트 메일입니다.)")
        lines.append("")
    for section_title, groups, show_summary in _sections(new_official, new_news):
        lines.append(f"■ {section_title}")
        lines.append("")
        for label, group_items in groups:
            lines.append(f"[{label}] ({len(group_items)}건)")
            for it in group_items:
                lines.append(f"- {it.get('title', '')}")
                if show_summary:
                    for s in (it.get("summary") or []):
                        lines.append(f"    · {s}")
                    if it.get("impact"):
                        lines.append(f"    실무영향: {it['impact']}")
                link = _item_link(it)
                if link:
                    lines.append(f"    링크: {link}")
            lines.append("")
    if omitted:
        lines.append(f"{omitted_line(omitted)}: {dashboard_url}")
        lines.append("")
    lines.append("──────────")
    for note in (fallback_lines or []):
        lines.append(f"⚠ {note}")
    if fallback_lines:
        lines.append("")
    lines.append(f"대시보드: {dashboard_url}")
    lines.append(_FOOTER_NOTE)
    return "\n".join(lines)


def _esc(s) -> str:
    return html.escape(str(s or ""))


# 2026-09-02 사용자 지시: 구글 뉴스 RSS 링크가 200자를 넘어가서 본문에 URL을
# 그대로 노출하면(위 build_body_text 방식) 메일이 안 읽힌다 — HTML로 보내
# 제목 자체에 링크를 걸고(<a href>), URL 문자열은 화면에 아예 안 보이게 한다.
# 아웃룩(Word 렌더링 엔진)에서 깨지지 않도록 <div>/<p>/<a>/<b>/<hr> 같은 기본
# 태그 + 인라인 style만 쓰고, flexbox/grid/외부 CSS/이미지는 쓰지 않는다.
def build_body_html(new_official: list[dict], new_news: list[dict], dashboard_url: str, forced: bool = False,
                     fallback_lines: list[str] | None = None, total: int | None = None,
                     omitted: int = 0) -> str:
    parts = ['<div style="font-family:Arial, Helvetica, sans-serif; font-size:14px; '
             'color:#111111; line-height:1.6;">']
    if omitted:
        parts.append(f'<p style="color:#b45309; font-weight:bold; margin:0 0 16px;">'
                     f'{_esc(cap_notice_line(total))}</p>')
    if forced and not new_official and not new_news:
        parts.append(
            '<p style="color:#b45309; margin:0 0 16px;">신규 항목이 없습니다. '
            '(workflow_dispatch의 force_mail 옵션으로 강제 발송된 테스트 메일입니다.)</p>'
        )
    for section_title, groups, show_summary in _sections(new_official, new_news):
        parts.append(f'<h2 style="font-size:16px; margin:20px 0 8px;">■ {_esc(section_title)}</h2>')
        for label, group_items in groups:
            parts.append(
                f'<h3 style="font-size:14px; color:#1e3a8a; margin:14px 0 6px;">'
                f'[{_esc(label)}] ({len(group_items)}건)</h3>'
            )
            for it in group_items:
                title = _esc(it.get("title", ""))
                link = _item_link(it)
                title_html = (
                    f'<a href="{_esc(link)}" style="color:#1a73e8; text-decoration:none; font-weight:bold;">{title}</a>'
                    if link else f'<b>{title}</b>'
                )
                parts.append(f'<p style="margin:0 0 10px;">{title_html}')
                if show_summary:
                    for s in (it.get("summary") or []):
                        parts.append(f'<br><span style="color:#555555;">· {_esc(s)}</span>')
                    if it.get("impact"):
                        parts.append(f'<br><span style="color:#333333;">실무영향: {_esc(it["impact"])}</span>')
                parts.append("</p>")
    if omitted:
        parts.append(f'<p style="margin:16px 0 0;"><a href="{_esc(dashboard_url)}" style="color:#1a73e8;">'
                     f'{_esc(omitted_line(omitted))}</a></p>')
    parts.append('<hr style="border:none; border-top:1px solid #e2e8f0; margin:20px 0;">')
    for note in (fallback_lines or []):
        parts.append(f'<p style="color:#b45309; font-size:12px; margin:0 0 4px;">⚠ {_esc(note)}</p>')
    parts.append(
        f'<p style="margin:0 0 8px;"><a href="{_esc(dashboard_url)}" style="color:#1a73e8;">'
        f'대시보드: {_esc(dashboard_url)}</a></p>'
    )
    parts.append(f'<p style="color:#888888; font-size:12px; margin:0;">{_esc(_FOOTER_NOTE)}</p>')
    parts.append("</div>")
    return "".join(parts)


def send_via_gmail(subject: str, text_body: str, html_body: str, recipients: list[str],
                    user: str, app_password: str) -> None:
    # 2026-09-02 사용자 지시: 발신자 표시 이름을 "Policy Watch"로 — formataddr가
    # "Policy Watch <user@gmail.com>" 형식을 만들어준다(RFC 2822 준수, 특수문자
    # 이스케이프까지 알아서 처리).
    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"] = formataddr(("Policy Watch", user))
    msg["To"] = ", ".join(recipients)
    # alternative 컨테이너는 "단순한 것부터" 순서로 붙인다 — 클라이언트가 이해하는
    # 마지막 파트를 렌더링하므로(RFC 2046), text/plain을 먼저·text/html을 나중에
    # 붙여야 HTML을 지원하는 클라이언트는 HTML을, 아니면 plain text를 보여준다.
    msg.attach(MIMEText(text_body, "plain", "utf-8"))
    msg.attach(MIMEText(html_body, "html", "utf-8"))
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(user, app_password)
        server.sendmail(user, recipients, msg.as_string())


def _run() -> None:
    gmail_user = os.environ.get("GMAIL_USER")
    gmail_password = os.environ.get("GMAIL_APP_PASSWORD")
    mail_to = os.environ.get("MAIL_TO")
    if not (gmail_user and gmail_password and mail_to):
        print("[notify_mail] GMAIL_USER/GMAIL_APP_PASSWORD/MAIL_TO 중 미설정 항목이 있어 메일 단계를 건너뜁니다.")
        return
    recipients = parse_recipients(mail_to)
    if not recipients:
        print("[notify_mail] MAIL_TO에 유효한 수신자가 없어 건너뜁니다.")
        return
    admins = admin_recipients(os.environ.get("MAIL_TO_ADMIN"), mail_to)
    dashboard_url = os.environ.get("DASHBOARD_URL", DEFAULT_DASHBOARD_URL)

    forced = os.environ.get("FORCE_MAIL", "").strip().lower() == "true"
    current_path = os.environ.get("CURRENT_DATA_JSON", "site/data.json")
    prev_path = os.environ.get("PREV_DATA_JSON")
    sent_log_path = os.environ.get("SENT_LOG_PATH", _sent_log.PATH)

    current_items = load_items(current_path)
    if not current_items and not forced:
        print(f"[notify_mail] {current_path}를 읽을 수 없어 건너뜁니다.")
        return

    # 2026-09-10: 90일 지난 항목을 정리한 상태를 먼저 저장해둔다 — 발송 여부와
    # 무관하게(신규가 없어 메일을 안 보내는 날에도) 이 파일은 계속 정리·유지돼야
    # 한다("매일 수집 결과와 무관하게 계속 쌓이게"라는 요구사항의 반대편:
    # 안 쌓이는 부분인 90일 정리도 매일 반영).
    sent_log = _sent_log.prune(_sent_log.load(sent_log_path))
    ops_state_path = os.environ.get("OPS_STATE_PATH", OPS_STATE_PATH)
    ops_state = load_ops_state(ops_state_path)
    # 2026-12-29: 정책브리핑 id가 newsId 기준으로 바뀌었다 — 보류분과 발송 이력의 옛 id를 새 id로 잇는다.
    relink_pending(ops_state)
    linked = policy_briefing.link_sent_log(
        sent_log, current_items + [e["item"] for e in ops_state["mail_pending"].values() if (e or {}).get("item")],
        _now_kst().date())
    if linked:
        print(f"[notify_mail] 정책브리핑 옛 id로 이미 보낸 자료 {linked}건의 새 id를 발송 이력에 이었습니다.")
    _sent_log.save(sent_log, sent_log_path)

    # 2026-11-24: 운영 상태(수집 실행 이력·조용함 알림 발송 기록). 이번 실행을 먼저 기록한다.
    current_meta = load_meta(current_path)
    prev_meta = load_meta(prev_path) if prev_path else {}
    prev_run_iso = prev_meta.get("generated_at") or ((ops_state.get("runs") or [None])[-1])
    now = _now_kst()
    record_run(ops_state, current_meta.get("generated_at") or now.isoformat(timespec="seconds"), now)

    # 2026-12-03: 하루 한 통. 강제 발송(테스트)은 이 규칙을 건너뛴다.
    hold_reason = None if forced else mail_hold_reason(now, ops_state, sent_log)
    silent_ids = seed_fss_aux(ops_state, current_items, current_meta, now.date())
    try:
        sent_count = _send_new_items_mail(
            current_items=current_items, prev_path=prev_path, sent_log=sent_log, sent_log_path=sent_log_path,
            forced=forced, recipients=recipients, gmail_user=gmail_user, gmail_password=gmail_password,
            dashboard_url=dashboard_url, ops_state=ops_state, hold_reason=hold_reason, today=now.date(),
            silent_ids=silent_ids)
    except Exception as exc:  # noqa: BLE001 - 신규 메일이 실패해도 운영 알림은 보낸다
        print(f"[notify_mail] 신규 항목 메일 발송 실패: {exc}")
        sent_count = 0

    # 2026-11-24: 운영 알림은 관리자에게만, [점검] 메일 한 통으로 모아서.
    #  - 조용함: 마지막 신규 메일 후 QUIET_ALERT_DAYS일 지남(공백 구간당 한 번)
    #  - 수집 건너뜀: 직전 실행과 RUN_GAP_WARN_HOURS시간 이상 벌어짐
    #  - 소스 실패·부분 실패·구글 URL 복원 경고(전엔 신규 메일 하단에만 붙어 조용한 날엔 안 나갔다)
    warn_lines = [line for line in [run_gap_line(prev_run_iso, current_meta.get("generated_at"))] if line]
    warn_lines += fallback_notice_lines(current_meta) + decode_notice_lines(current_meta)
    warn_lines += blanked_notice_lines(current_meta)  # 2027-01-02
    warn_lines += bills_watch_alert_lines(current_items, ops_state, now.date())  # 2026-12-11
    last_mail = last_mail_date(sent_log)
    today = now.date()
    # 2026-12-03: 보류 중인 신규가 있으면 "새 항목 없음"이 아니다.
    quiet = (not sent_count and last_mail is not None and not ops_state.get("mail_pending")
             and (today - last_mail).days >= QUIET_ALERT_DAYS
             and ops_state.get("quiet_alert_for") != last_mail.isoformat())
    if quiet:
        days = (today - last_mail).days
        health = _source_health._load(os.environ.get("SOURCE_HEALTH_PATH", _source_health.HEALTH_PATH))
        lines = quiet_alert_lines(last_mail, today, ops_state.get("runs") or [], health) + warn_lines
        if send_ops_alert(f"최근 {days}일간 새 항목 없음 - {_now_kst_date_str()}", lines, user=gmail_user,
                          app_password=gmail_password, recipients=admins, dashboard_url=dashboard_url):
            ops_state["quiet_alert_for"] = last_mail.isoformat()
            mark_ops_alert_sent(warn_lines, ops_state, today)
            mark_bills_watch_alert_sent(warn_lines, ops_state)
    elif warn_lines and not new_ops_alert_keys(warn_lines, ops_state, today):
        # 2026-12-03: 하루 3회 실행 — 같은 경고(예: 같은 소스 실패)는 그날 한 번만. 새 경고가 섞이면 전부 다시 보낸다.
        print("[notify_mail] 오늘 이미 보낸 운영 경고뿐이라 [점검] 메일을 다시 보내지 않습니다.")
    elif warn_lines:
        if send_ops_alert(ops_alert_summary(warn_lines), warn_lines, user=gmail_user, app_password=gmail_password,
                          recipients=admins, dashboard_url=dashboard_url):
            mark_ops_alert_sent(warn_lines, ops_state, today)
            mark_bills_watch_alert_sent(warn_lines, ops_state)
    save_ops_state(ops_state, ops_state_path)


def _send_new_items_mail(*, current_items: list[dict], prev_path: str | None, sent_log: dict,
                         sent_log_path: str, forced: bool, recipients: list[str], gmail_user: str,
                         gmail_password: str, dashboard_url: str, ops_state: dict | None = None,
                         hold_reason: str | None = None, today=None,
                         silent_ids: set[str] | None = None) -> int:
    """신규 항목 메일(MAIL_TO 전원). 메일에 실린 항목 수를 돌려준다(안 보냈으면 0).

    2026-12-03: `hold_reason`이 있으면 보내지 않고 후보를 ops_state["mail_pending"]에 쌓아 둔다
    (sent_log는 안 쓴다). 보내는 실행은 보류분까지 합쳐 한 통으로 보낸다."""
    ops_state = {} if ops_state is None else ops_state
    today = today or _now_kst().date()
    skip_ids = set(sent_log) | (silent_ids or set())  # 보낸 것 + 메일 없이 넘긴 것(seed_fss_aux)
    if prev_path and os.path.exists(prev_path):
        new_items = find_new_items(load_items(prev_path), current_items, sent_ids=skip_ids)
    else:
        print("[notify_mail] 이전 data.json 백업이 없어 신규 판정을 못 합니다"
              + ("(강제 발송이라 신규 0건으로 진행)" if forced else " — 보류분만 봅니다."))
        new_items = []

    # 2026-10-14 상설 기준 문서, 2026-10-20 해외기준·회의 예정 — 화면 기본 조회와 같은
    # 판정(`_utils.feed_hidden_reason`)으로 메일 신규에서 뺀다.
    new_items, dropped = exclude_hidden_items(new_items)
    for reason, n in dropped.items():
        print(f"[notify_mail] {_HIDDEN_REASON_LABELS.get(reason, reason)} {n}건 메일에서 제외")
    new_items, n_progress = exclude_bill_progress(new_items)
    if n_progress:
        print(f"[notify_mail] 국회 의안 진행 단계 카드(본회의 의결 전) {n_progress}건 메일에서 제외")

    # 2026-12-03: 보류분과 합친다. 보류 실행이면 여기서 끝 — 발송도 sent_log 기록도 없다.
    # 언론 발행일 필터는 보내는 실행에서 적용한다(그날 기준 어제·오늘).
    new_items = merge_pending(ops_state, new_items, current_items, skip_ids, today)
    if hold_reason:
        print(f"[notify_mail] 메일 보류({hold_reason}) — 신규 후보 {len(new_items)}건은 다음 발송 때 함께 보냅니다.")
        return 0

    new_official = [it for it in new_items if is_official(it)]
    new_news = [it for it in new_items if not is_official(it)]

    # 2026-12-29: 출처·제목·발행일이 모두 같은 공식 자료는 한 통에 1건만.
    new_official, dup_official = drop_same_official(new_official)
    for it, rep in dup_official:
        print(f"[notify_mail] 같은 공식 자료라 메일에서 1건만: {it.get('title')!r} "
              f"(id {it.get('id')} = {rep.get('id')})")

    # 2026-09-10: 언론(L3)만 발행일 어제·오늘 필터 — 공식(L1/L2)은 면제.
    # site/data.json(대시보드)엔 이미 반영돼 있으므로 여기서 빼도 대시보드는
    # 그대로다 — 메일 본문에서만 뺀다.
    # 2026-12-03: 보류됐던 기사는 "처음 잡힌 날(held_on)" 기준으로 본다 — 잡힐 땐 어제·오늘 기사였는데
    # 하루 넘겨 보낸다는 이유로 빠지면 안 된다(이력 재현: 11-30 17:33 잡힌 11-29 기사).
    pending = ops_state.get("mail_pending") or {}

    def _detected_on(it):
        return _parse_date_str((pending.get(it.get("id")) or {}).get("held_on")) or today

    recent_news = [it for it in new_news
                   if is_recent_enough_for_mail(it.get("published_at"), today=_detected_on(it))]
    stale_count = len(new_news) - len(recent_news)
    if stale_count:
        print(f"[notify_mail] 발행일이 오래된 언론 기사 {stale_count}건 메일에서 제외")
    new_news = recent_news

    # 2026-12-09: 같은 기사인데 id만 다른 언론 기사(대표 교체·AMP/일반판 등)를 다시 보내지 않는다.
    # 최근 DUP_WINDOW_DAYS일 안에 보낸 기사, 그리고 이번 메일에 먼저 실린 기사와 비교한다.
    sent_keys = _sent_log.prune_keys(_sent_log.load_keys(_sent_log.keys_path_for(sent_log_path)))
    new_news, dup_news = drop_already_mailed_news(new_news, sent_keys, today)
    for it, other in dup_news:
        print(f"[notify_mail] 이미 보낸 기사와 같은 기사라 메일에서 제외: {it.get('title')!r} "
              f"(id {it.get('id')} ≈ {other.get('date', '이번 메일')} {other.get('title')!r})")

    if not new_official and not new_news and not forced:
        # 남은 후보는 발행일 지난 언론뿐 — 앞으로도 실릴 일이 없으니 보류분을 비운다.
        ops_state["mail_pending"] = {}
        print("[notify_mail] 신규 항목이 없어 메일을 보내지 않습니다.")
        return 0

    # 2026-11-27: 하루 신규 건수 상한(MAIL_MAX_ITEMS). 제목은 실제 신규 건수 그대로 둔다.
    total = len(new_official) + len(new_news)
    new_official, new_news, omitted = cap_mail_items(new_official, new_news)
    if omitted:
        print(f"[notify_mail] 신규 {total}건 중 {omitted}건은 상한({MAIL_MAX_ITEMS}건)으로 본문에서 생략")

    # 운영 경고는 관리자 [점검] 메일로 따로 보낸다 — 전원에게 가는 본문엔 안 붙인다.
    subject = build_subject(total)
    text_body = build_body_text(new_official, new_news, dashboard_url, forced=forced,
                                total=total, omitted=omitted)
    html_body = build_body_html(new_official, new_news, dashboard_url, forced=forced,
                                total=total, omitted=omitted)

    send_via_gmail(subject, text_body, html_body, recipients, gmail_user, gmail_password)
    print(f"[notify_mail] 메일 발송 완료: 공식 {len(new_official)}건, 언론 {len(new_news)}건 → {len(recipients)}명")

    # 2026-09-10: 실제로 메일에 실린 id만 발송 이력에 남긴다(발송 자체가
    # 실패하면 이 아래는 실행되지 않으므로 안 보낸 id가 "보냄"으로 잘못
    # 기록될 일은 없다) — 다음 실행부터 find_new_items()가 이 id들을
    # 다시 신규로 잡지 않는다. 2026-11-27: 상한으로 본문에서 잘린 항목은 "실린" 게 아니라
    # 여기 안 남긴다(이 원칙 그대로). 다음 날엔 직전 data.json에 있으니 신규로 다시 안 잡히고,
    # data.json에서 빠졌다 돌아오는 경우에만 그때 다시 메일 후보가 된다.
    sent_now = [it.get("id") for it in new_official + new_news if it.get("id")]
    if sent_now:
        _sent_log.record(sent_log, sent_now, _now_kst_date_iso())
        # 2026-12-29: 같은 자료라 뺀 공식 항목도, 대표가 실제로 실렸으면 보낸 것으로 남긴다 —
        # 안 그러면 목록에서 빠졌다 돌아올 때 같은 자료가 다시 나간다.
        shown = {id(it) for it in new_official}
        _sent_log.record(sent_log, [it.get("id") for it, rep in dup_official if id(rep) in shown],
                         _now_kst_date_iso())
        _sent_log.save(sent_log, sent_log_path)
        # 2026-12-09: 실제로 실린 언론 기사의 (등록도메인, 제목)도 남긴다 — 다음 실행의 중복 비교용.
        _sent_log.record_keys(sent_keys, new_news, _now_kst_date_iso())
        _sent_log.save_keys(sent_keys, _sent_log.keys_path_for(sent_log_path))
        # 2026-12-03: 하루 한 통 — 오늘 보냈다고 남기고 보류분을 비운다(상한으로 잘린 건 위 원칙대로 안 넘긴다).
        ops_state["last_mail_date"] = today.isoformat()
    ops_state["mail_pending"] = {}
    return len(sent_now)


def main() -> None:
    try:
        _run()
    except Exception as exc:  # noqa: BLE001 - 메일 발송 실패가 파이프라인을 막으면 안 됨
        print(f"[notify_mail] 처리 중 오류(무시하고 계속 진행): {exc}")


if __name__ == "__main__":
    main()
