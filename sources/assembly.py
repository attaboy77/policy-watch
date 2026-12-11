# -*- coding: utf-8 -*-
"""국회 관심 의안 진행 추적 — 1단계(보고서, 2026-12-09) + 2단계(수집 파이프라인 연결, 2026-12-11).

docs/SOURCE_PROBE.md 「국회 의안정보시스템 조사 (2026-12-09)」의 (나)안이다.
`data/bills_watch.yml`에 사람이 적어 둔 의안번호를 열린국회정보 `ALLBILL` API로
하나씩 조회한다. 규칙 요약은 docs/FILTER_RULES.md 「국회 관심 의안」.

**2단계(2026-12-11 사용자 결정)** — `fetch()`가 main.OFFICIAL_SOURCES의 한 소스다.
- 의안 하나가 카드 하나다. 카드 id는 `bill-{의안번호}-{단계}`이고 단계는 세 가지뿐이다.
  `progress`(접수~법사위), `plenary`(본회의 의결, 정부이송 포함), `promulgated`(공포).
  **새 항목(메일)은 plenary·promulgated 두 단계만** 생긴다. 소관위·법사위·정부이송은
  같은 id의 카드 내용(제목·요약)만 바뀌므로 신규로 잡히지 않는다. progress 카드는
  notify_mail이 메일 신규에서 뺀다(의안을 새로 등록한 날에도 메일이 나가지 않게).
- 중복 방지 키 = 카드 id = 의안번호 + 단계. 기존 sent_log({id: 날짜})를 그대로 쓴다.
  sent_keys(언론 기사 제목 비교)는 언론 전용이라 이 소스와 무관하다.
- 공포되면 그 의안을 **닫는다**: bills_watch.yml 해당 항목에 `status: closed`·`closed_on`·
  `record`(마지막 조회 결과)를 적고, 다음 실행부터 조회하지 않는다. 닫힌 의안의 카드는
  `record`로 만들고, law_api 대조(법령명 + 공포일)는 매 실행 site/data.json을 읽어 새로 한다.
- 대안과 원안 연결은 자동으로 하지 않는다. 사람이 대안 항목에 `alternative_of`를 적는다.
- 분류는 bills_watch.yml의 category 그대로, doc_type은 "의안"(_schema.DOC_TYPES).
- 카드는 main.build_data_json()의 필터 체인을 타지 않는다(사람이 고른 의안이고, 기존
  소스의 처리 결과 — 관련 보도 흡수 등 — 를 바꾸지 않기 위해). 개별 제외 목록만 적용한다.

- 요청: **직접 접속을 먼저 시도하고, 실패하면 `PROXY_BASE` 프록시로 넘어간다**(2026-12-11
  사용자 지시). 프록시 규약상 KEY가 든 URL이 Worker로 가므로 필요할 때만 쓴다. 한 번
  직접 접속이 실패하면 그 실행의 나머지 요청은 프록시로 보낸다(타임아웃 반복 방지).
  어느 경로로 성공했는지 실행마다 로그에 남긴다(`[assembly] 접속 경로 …`).
- 키: 환경변수 `ASSEMBLY_API_KEY`. 수집(`fetch`)에서 키가 없으면 실패로 올린다(전일 캐시
  사용 + [점검] 경고). 로컬 보고서(`python -m sources.assembly --sample`)만 키 없이 표본
  모드로 조회할 수 있다 — 열린국회정보는 키 없는 요청을 표본(최대 5행)으로 처리하고,
  ALLBILL은 의안번호로 1건씩 찾으므로 5행 제한이 결과에 영향이 없다.
- **키 값은 어디에도 찍지 않는다.** requests 예외 메시지에는 쿼리스트링(KEY 포함)이
  들어간 URL이 실리므로, 예외는 종류와 HTTP 상태만 기록한다.
- 요청 간격 2초 이상(`MIN_INTERVAL_SEC`).
- 응답에 없는 값은 채우지 않는다. 빈 값은 None으로 둔다.
- ALLBILL에는 **소위원회 정보가 없다**(SOURCE_PROBE 1절). 소위 의결(대안반영폐기 등)은
  이 조회로는 보이지 않는다.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import tempfile
import time
from datetime import date, datetime, timedelta, timezone

import requests

from . import _http
from ._source_health import PartialFetch

WATCH_PATH = "data/bills_watch.yml"
DATA_JSON_PATH = "site/data.json"
ALLBILL_URL = "https://open.assembly.go.kr/portal/openapi/ALLBILL"
KEY_ENV = "ASSEMBLY_API_KEY"
MIN_INTERVAL_SEC = 2.0
# 직접 접속 시도는 짧게 — 해외 IP에서 막히면 프록시로 빨리 넘어가야 소스 상한(main) 안에 끝난다.
DIRECT_TIMEOUT = 10
DIRECT_RETRIES = 2
SOURCE_NAME = "국회 의안정보시스템"
SOURCE_DOMAIN = "likms.assembly.go.kr"
DOC_TYPE = "의안"
PART = "bills"   # main.SUB_SOURCES["assembly"] — 일부 의안 조회 실패를 한 부분으로 묶는다
_KST = timezone(timedelta(hours=9))

# 응답 필드 → 보고서 필드. 이 목록에 없는 값은 꺼내지 않는다.
FIELDS = {
    "BILL_NM": "bill_name",
    "PPSR_NM": "proposer",
    "PPSL_DT": "proposed_at",
    "JRCMIT_NM": "committee",
    "JRCMIT_PROC_DT": "committee_proc_date",
    "JRCMIT_PROC_RSLT": "committee_proc_result",
    "LAW_PROC_DT": "judiciary_proc_date",       # 법사위 체계자구심사
    "LAW_PROC_RSLT": "judiciary_proc_result",
    "RGS_RSLN_DT": "plenary_date",              # 본회의 의결일
    "RGS_CONF_RSLT": "plenary_result",
    "GVRN_TRSF_DT": "gov_transfer_date",
    "PROM_LAW_NM": "promulgated_law_name",
    "PROM_DT": "promulgation_date",
    "PROM_NO": "promulgation_no",
    "LINK_URL": "link",
}

_last_request_at: float | None = None


class AssemblyKeyMissing(RuntimeError):
    """ASSEMBLY_API_KEY 환경변수가 없을 때 발생시킨다."""


def api_key() -> str:
    key = os.environ.get(KEY_ENV)
    if not key:
        raise AssemblyKeyMissing(f"{KEY_ENV} 환경변수가 설정되지 않았습니다.")
    return key


def load_watchlist(path: str = WATCH_PATH) -> list[dict]:
    import yaml
    with open(path, encoding="utf-8") as f:
        data = yaml.safe_load(f) or {}
    out = []
    for b in data.get("bills") or []:
        no = str(b.get("bill_no") or "").strip()
        if no:
            out.append({**b, "bill_no": no})
    return out


def _clean(v):
    """빈 문자열·공백만 있는 값은 None으로(응답 그대로, 추측으로 채우지 않는다)."""
    if v is None:
        return None
    if isinstance(v, str):
        v = v.strip()
        return v or None
    return v


def parse_row(row: dict) -> dict:
    return {dst: _clean(row.get(src)) for src, dst in FIELDS.items()}


def current_stage(rec: dict) -> str:
    """응답에 있는 날짜 중 가장 뒤 단계를 고른다. 소위 정보는 API에 없어 반영되지 않는다."""
    if rec.get("promulgation_date"):
        return "공포"
    if rec.get("gov_transfer_date"):
        return "정부이송"
    if rec.get("plenary_date"):
        return f"본회의 의결({rec.get('plenary_result') or '결과 빈값'})"
    if rec.get("judiciary_proc_date"):
        return f"법사위 처리({rec.get('judiciary_proc_result') or '결과 빈값'})"
    if rec.get("committee_proc_date"):
        return f"소관위 처리({rec.get('committee_proc_result') or '결과 빈값'})"
    if rec.get("proposed_at"):
        return "소관위 단계(처리일 없음)"
    return "알 수 없음"


def _throttle() -> None:
    global _last_request_at
    if _last_request_at is not None:
        wait = MIN_INTERVAL_SEC - (time.monotonic() - _last_request_at)
        if wait > 0:
            time.sleep(wait)
    _last_request_at = time.monotonic()


# 이번 프로세스의 접속 경로: None(아직 안 정함) | "direct" | "proxy". 경로별 성공 횟수는 로그용.
_route: str | None = None
_route_counts: dict[str, int] = {"direct": 0, "proxy": 0}
_direct_failure: str | None = None


def reset_route() -> None:
    global _route, _direct_failure
    _route = None
    _direct_failure = None
    _route_counts.update(direct=0, proxy=0)


def _exc_label(exc: Exception) -> str:
    """키가 든 URL이 실린 예외 메시지 대신 종류(+HTTP 상태)만."""
    if isinstance(exc, requests.HTTPError):
        status = exc.response.status_code if exc.response is not None else "?"
        return f"HTTP {status}"
    return type(exc).__name__


def _request_json(params: dict):
    """직접 접속 먼저, 실패하면 프록시(2026-12-11). JSON으로 못 읽는 응답(차단 페이지 등)도
    직접 접속 실패로 본다. 프록시가 없으면 직접 접속 예외를 그대로 올린다."""
    global _route, _direct_failure
    if _route != "proxy":
        try:
            body = _http.get(ALLBILL_URL, params=params, timeout=DIRECT_TIMEOUT,
                             retries=DIRECT_RETRIES).json()
            _route = "direct"
            _route_counts["direct"] += 1
            return body
        except (requests.RequestException, ValueError) as exc:
            if not _http.proxy_base():
                raise
            _direct_failure = _exc_label(exc)
            print(f"[assembly] 직접 접속 실패({_direct_failure}) → 이번 실행은 프록시 경유로 전환")
            _route = "proxy"
    body = _http.get_govt(ALLBILL_URL, params=params).json()
    _route_counts["proxy"] += 1
    return body


def route_summary() -> str:
    d, p = _route_counts["direct"], _route_counts["proxy"]
    if not d and not p:
        return "성공한 요청 없음" + (f"(직접 접속 실패: {_direct_failure})" if _direct_failure else "")
    parts = []
    if d:
        parts.append(f"직접 접속 {d}건")
    if p:
        parts.append(f"프록시 경유 {p}건" + (f"(직접 접속 실패: {_direct_failure})" if _direct_failure else ""))
    return ", ".join(parts)


def fetch_bill(bill_no: str, key: str | None) -> dict:
    """ALLBILL 1건 조회. 반환: {"ok": bool, "record": dict|None, "error": str|None, "total": int|None}.

    key가 None이면 KEY 인자를 빼고 보낸다(표본 모드). 예외 메시지는 KEY가 든 URL을
    담고 있으므로 그대로 쓰지 않는다.
    """
    params = {"Type": "json", "pIndex": 1, "pSize": 5, "BILL_NO": bill_no}
    if key:
        params["KEY"] = key
    _throttle()
    try:
        body = _request_json(params)
    except (requests.RequestException, ValueError) as exc:
        return {"ok": False, "record": None, "total": None, "error": _exc_label(exc)}

    block = body.get("ALLBILL") if isinstance(body, dict) else None
    if not block:
        res = (body or {}).get("RESULT") or {}
        return {"ok": False, "record": None, "total": None,
                "error": f"{res.get('CODE', '응답 형식 다름')} {res.get('MESSAGE', '')}".strip()}
    head = block[0].get("head", []) if block else []
    total = next((h["list_total_count"] for h in head if "list_total_count" in h), None)
    rows = block[1].get("row", []) if len(block) > 1 else []
    match = [r for r in rows if str(r.get("BILL_NO")) == bill_no]
    if not match:
        return {"ok": False, "record": None, "total": total, "error": "해당 의안번호 행 없음"}
    return {"ok": True, "record": parse_row(match[0]), "total": total, "error": None}


def law_name_of(rec: dict) -> str | None:
    """공포 법령명이 있으면 그것, 없으면 의안명에서 개정 꼬리를 뗀 이름."""
    if rec.get("promulgated_law_name"):
        return rec["promulgated_law_name"]
    nm = rec.get("bill_name") or ""
    base = re.sub(r"\s*(일부개정|전부개정|제정|폐지)법률안.*$", "", nm).strip()
    return base or None


def law_api_index(data_path: str = DATA_JSON_PATH) -> dict[str, list[str]]:
    """site/data.json에서 law_api(법제처) 항목의 {법령명: [공포일, ...]}. 읽기만 한다."""
    try:
        with open(data_path, encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, ValueError):
        return {}
    idx: dict[str, list[str]] = {}
    for it in data.get("items", []):
        meta = it.get("law_meta") or {}
        if meta.get("law_name") and meta.get("promulgation_date"):
            idx.setdefault(meta["law_name"], []).append(meta["promulgation_date"])
    return idx


def law_api_overlap(rec: dict, idx: dict[str, list[str]]) -> str:
    name = law_name_of(rec)
    if not name:
        return ""
    have = sorted(set(idx.get(name, [])))
    prom = rec.get("promulgation_date")
    if prom and prom in have:
        return f"겹침: law_api에 {name} {prom} 공포분 있음"
    if prom:
        return f"law_api에 {name} {prom} 공포분 없음(보유: {', '.join(have) or '없음'})"
    if have:
        return f"공포 전. law_api는 {name} 이전 판만 보유(공포일 {', '.join(have)})"
    return f"law_api 항목 없음({name})"


def run(*, allow_sample: bool = False, watch_path: str = WATCH_PATH,
        data_path: str = DATA_JSON_PATH) -> dict:
    """관심 의안 조회 보고서(1단계 CLI). 닫힌 의안은 조회하지 않는다.
    반환: {"mode", "proxy", "results": [...]} 또는 skipped."""
    reset_route()
    try:
        key = api_key()
        mode = "인증키"
    except AssemblyKeyMissing as exc:
        if not allow_sample:
            print(f"[assembly] 건너뜀: {exc}")
            print(f"[assembly] {KEY_ENV} 환경변수를 설정한 뒤 다시 실행하세요(로컬 확인은 --sample).")
            return {"mode": "skipped", "proxy": "조회 안 함", "results": []}
        key = None
        mode = "표본(키 없음, --sample)"
    print(f"[assembly] 조회 모드: {mode}")

    idx = law_api_index(data_path)
    results = []
    for b in load_watchlist(watch_path):
        if is_closed(b):
            rec = b.get("record") or None
            results.append({"watch": b, "ok": bool(rec), "error": None if rec else "닫힘(기록 없음)",
                            "total": None, "record": rec, "closed": True,
                            "stage": "닫힘 — 법제처로 넘어감" if rec and rec.get("promulgation_date") else "닫힘",
                            "law_api": law_api_overlap(rec, idx) if rec else ""})
            print(f"[assembly] {b['bill_no']}: {results[-1]['stage']} (조회 안 함)")
            continue
        r = fetch_bill(b["bill_no"], key)
        rec = r["record"]
        results.append({
            "watch": b, "ok": r["ok"], "error": r["error"], "total": r["total"], "record": rec,
            "closed": False,
            "stage": current_stage(rec) if rec else "",
            "law_api": law_api_overlap(rec, idx) if rec else "",
        })
        print(f"[assembly] {b['bill_no']}: " + (results[-1]["stage"] if r["ok"] else f"실패 — {r['error']}"))
    proxy = route_summary()
    print(f"[assembly] 접속 경로: {proxy}")
    return {"mode": mode, "proxy": proxy, "results": results}


# ── 2단계: 수집 파이프라인(2026-12-11) ────────────────────────────────────

MILESTONE_PROGRESS = "progress"        # 접수~법사위 — 카드만, 메일 신규 아님
MILESTONE_PLENARY = "plenary"          # 본회의 의결(정부이송 포함) — 메일 신규
MILESTONE_PROMULGATED = "promulgated"  # 공포 — 메일 신규, 의안 닫힘
MAIL_MILESTONES = (MILESTONE_PLENARY, MILESTONE_PROMULGATED)

_DATE_FIELDS = ("proposed_at", "committee_proc_date", "judiciary_proc_date", "plenary_date",
                "gov_transfer_date", "promulgation_date")


def is_closed(watch: dict) -> bool:
    return str(watch.get("status") or "").strip().lower() == "closed"


def milestone_of(rec: dict) -> str:
    if rec.get("promulgation_date"):
        return MILESTONE_PROMULGATED
    if rec.get("plenary_date"):
        return MILESTONE_PLENARY
    return MILESTONE_PROGRESS


def bill_item_id(bill_no: str, milestone: str) -> str:
    """중복 방지 키 = 의안번호 + 단계(2026-12-11 사용자 결정). sent_log·first_seen의 키로 그대로 쓴다."""
    return f"bill-{bill_no}-{milestone}"


def last_change_date(rec: dict) -> str | None:
    """응답에 있는 단계 날짜 중 가장 늦은 것(마지막 단계 변화). 소위 경과는 API에 없어 못 본다."""
    dates = [str(rec[f])[:10] for f in _DATE_FIELDS if rec.get(f)]
    return max(dates) if dates else None


def _milestone_date(rec: dict, milestone: str) -> str | None:
    if milestone == MILESTONE_PROMULGATED:
        return rec.get("promulgation_date")
    if milestone == MILESTONE_PLENARY:
        return rec.get("plenary_date")
    return last_change_date(rec)


def _progress_line(rec: dict) -> str:
    steps = [("제안", rec.get("proposed_at"), None),
             ("소관위", rec.get("committee_proc_date"), rec.get("committee_proc_result")),
             ("법사위", rec.get("judiciary_proc_date"), rec.get("judiciary_proc_result")),
             ("본회의", rec.get("plenary_date"), rec.get("plenary_result")),
             ("정부이송", rec.get("gov_transfer_date"), None),
             ("공포", rec.get("promulgation_date"),
              f"법률 제{rec['promulgation_no']}호" if rec.get("promulgation_no") else None)]
    done = [f"{name} {d}" + (f" {res}" if res else "") for name, d, res in steps if d]
    return "진행: " + (" → ".join(done) if done else "단계 날짜 없음")


def _now_kst() -> datetime:
    return datetime.now(_KST)


def build_card(watch: dict, rec: dict, idx: dict[str, list[str]], *, closed: bool = False,
               now: datetime | None = None) -> dict:
    """의안 1건 → 수집 원본 항목(main이 finalize). 카드 내용은 단계가 바뀌면 같은 id 안에서 바뀐다."""
    from ._utils import final_score, keyword_score, matched_keywords, recency_score
    now = now or _now_kst()
    bill_no = watch["bill_no"]
    category = watch.get("category")
    milestone = milestone_of(rec)
    name = rec.get("bill_name") or watch.get("bill_name") or f"의안 {bill_no}"
    proposer = rec.get("proposer") or watch.get("proposer")
    stage = current_stage(rec)
    if milestone == MILESTONE_PLENARY and rec.get("gov_transfer_date"):
        stage = f"본회의 의결({rec.get('plenary_result') or '결과 빈값'}) · 정부이송"
    if milestone == MILESTONE_PROMULGATED and rec.get("promulgation_no"):
        stage = f"공포(법률 제{rec['promulgation_no']}호)"
    title = f"{name}" + (f" [{proposer}]" if proposer else "") + f" — {stage}"

    summary = [_progress_line(rec)]
    if milestone == MILESTONE_PROMULGATED:
        summary.append(f"법제처로 넘어감 — 더 조회하지 않음. law_api 대조: {law_api_overlap(rec, idx)}")
    elif milestone == MILESTONE_PROGRESS:
        summary.append("소위원회 심사 경과는 국회 API에 없어 반영되지 않음(의안정보시스템 화면에서 확인)")
    alt = watch.get("alternative_of")
    if alt:
        nos = alt if isinstance(alt, list) else [alt]
        summary.append("원안(사람이 연결): " + "·".join(str(n) for n in nos))

    published = _milestone_date(rec, milestone) or now.date().isoformat()
    try:
        rec_score = recency_score(date.fromisoformat(published[:10]), now.date())
    except ValueError:
        rec_score = 0
    kw = keyword_score(title, category)
    return {
        "id": bill_item_id(bill_no, milestone),
        "category": category,
        "doc_type": DOC_TYPE,
        "title": title,
        "summary": summary[:3],
        "impact": None,
        "published_at": published[:10],
        "collected_at": now.isoformat(timespec="seconds"),
        "effective_date": None,
        "source": {"name": SOURCE_NAME, "domain": SOURCE_DOMAIN, "tier": 1, "type": "official"},
        "trust_score": 100,
        "keyword_score": kw,
        "final_score": final_score(100, kw, rec_score),
        "matched_keywords": matched_keywords(title, category),
        "urls": {"news": None, "official": rec.get("link")},
        "law_meta": None,   # law_meta가 있으면 현행 기준 탭(세법)이 법령으로 읽는다 — 의안은 법령이 아니다
        "attachments": None,
        "layer": "L1",
        "is_noise": False,
        # 파이프라인·메일용 의안 정보(main이 finalize 뒤에 다시 붙인다)
        "bill": {"bill_no": bill_no, "milestone": milestone, "stage": stage,
                 "last_change": last_change_date(rec), "closed": closed,
                 "mail": milestone in MAIL_MILESTONES},
    }


def close_in_watchlist(path: str, bill_no: str, rec: dict, today: str) -> bool:
    """공포된 의안을 bills_watch.yml에서 닫는다 — 해당 항목 블록 끝에 status·closed_on·record 줄을 붙인다.
    주석·순서를 지키려고 yaml을 다시 쓰지 않고 줄 단위로 고친다. record는 JSON(=YAML flow)으로 한 줄.
    이미 닫혀 있거나 항목을 못 찾으면 False."""
    with open(path, encoding="utf-8") as f:
        lines = f.read().splitlines(keepends=True)
    head_re = re.compile(r'^(\s*)-\s+bill_no:\s*["\']?' + re.escape(bill_no) + r'["\']?\s*(#.*)?$')
    start = next((i for i, ln in enumerate(lines) if head_re.match(ln.rstrip("\r\n"))), None)
    if start is None:
        return False
    indent = len(head_re.match(lines[start].rstrip("\r\n")).group(1)) + 2
    end = start + 1
    while end < len(lines):
        ln = lines[end]
        stripped = ln.strip()
        if stripped and (len(ln) - len(ln.lstrip(" "))) < indent:
            break
        if not stripped:  # 빈 줄 뒤가 다른 항목이면 거기서 끝
            break
        end += 1
    block = "".join(lines[start:end])
    if re.search(r"^\s+status:\s*closed", block, re.M):
        return False
    pad = " " * indent
    nl = "\r\n" if lines[start].endswith("\r\n") else "\n"
    if end > 0 and not lines[end - 1].endswith(("\n", "\r\n")):
        lines[end - 1] += nl
    add = [f"{pad}status: closed  # 자동 기록: 공포 → 법제처로 넘어감, 더 조회하지 않음{nl}",
           f'{pad}closed_on: "{today}"{nl}',
           f"{pad}record: {json.dumps(rec, ensure_ascii=False, sort_keys=True)}{nl}"]
    lines[end:end] = add
    d = os.path.dirname(os.path.abspath(path))
    fd, tmp = tempfile.mkstemp(dir=d, suffix=".tmp")
    with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
        f.write("".join(lines))
    os.replace(tmp, path)
    return True


def fetch(*, watch_path: str = WATCH_PATH, data_path: str = DATA_JSON_PATH,
          now: datetime | None = None) -> list[dict]:
    """main.OFFICIAL_SOURCES 어댑터. 열린 의안은 조회하고, 닫힌 의안은 record로 카드만 만든다.

    - 열린 의안이 있는데 키가 없으면 예외(전일 캐시 + [점검] 경고).
    - 열린 의안이 전부 조회 실패면 예외(소스 단위 폴백). 일부만 실패면 `PartialFetch`로
      그 의안들만 전일 캐시에서 채우게 한다(부분 키 `assembly_bills`).
    - 목록이 비었거나 전부 닫혀 있으면 조회 없이 닫힌 카드만(0건일 수 있다 — main.ALLOW_EMPTY_SOURCES).
      목록이 낡은 것은 notify_mail이 [점검]으로 알린다(`watch_status_lines`)."""
    now = now or _now_kst()
    reset_route()
    watch = load_watchlist(watch_path)
    idx = law_api_index(data_path)
    items: list[dict] = []
    open_bills = [b for b in watch if not is_closed(b)]
    for b in watch:
        if is_closed(b) and b.get("record"):
            items.append(build_card(b, b["record"], idx, closed=True, now=now))
    if not open_bills:
        print(f"[assembly] 추적 중인 의안 없음(등록 {len(watch)}건, 닫힘 {len(watch) - len(open_bills)}건) — 조회 안 함")
        return items

    key = api_key()   # 없으면 AssemblyKeyMissing → main이 실패로 처리
    failed: dict[str, str] = {}
    for b in open_bills:
        r = fetch_bill(b["bill_no"], key)
        if not r["ok"]:
            failed[b["bill_no"]] = r["error"] or "알 수 없음"
            print(f"[assembly] {b['bill_no']}: 조회 실패 — {failed[b['bill_no']]}")
            continue
        rec = r["record"]
        closed = False
        if milestone_of(rec) == MILESTONE_PROMULGATED:
            closed = close_in_watchlist(watch_path, b["bill_no"], rec, now.date().isoformat())
            print(f"[assembly] {b['bill_no']}: 공포 {rec.get('promulgation_date')} → 닫음(법제처로 넘어감)"
                  f"{'' if closed else ' — bills_watch.yml 기록 실패, 다음 실행에서 다시 시도'}")
            closed = True
        else:
            print(f"[assembly] {b['bill_no']}: {current_stage(rec)}")
        items.append(build_card(b, rec, idx, closed=closed, now=now))
    print(f"[assembly] 접속 경로: {route_summary()}")
    if failed and len(failed) == len(open_bills):
        raise RuntimeError("관심 의안 전부 조회 실패: " + "; ".join(f"{n} {e}" for n, e in failed.items()))
    if failed:
        nos = set(failed)
        raise PartialFetch(items, {PART: "; ".join(f"{n} {e}" for n, e in failed.items())},
                           lambda it: PART if (it.get("bill") or {}).get("bill_no") in nos else None)
    return items


def watch_status_lines(watch: list[dict], bill_cards: list[dict], today: date,
                       stale_days: int | None = None) -> list[str]:
    """목록이 낡았을 때 [점검] 한 줄(2026-12-11 사용자 지시). 해당 없으면 [].

    - 추적 중(열린) 의안이 0건: 목록이 비었는지(방치) / 전부 공포로 닫혔는지(정상 종료)를 문구로 가른다.
    - 열린 의안 전부가 `stale_days`일 넘게 단계 변화 없음. 마지막 단계 변화는 열린 의안 카드의
      `bill.last_change` 중 가장 늦은 날. 카드가 하나도 없으면(조회가 아직 한 번도 안 됨) 판단하지
      않는다 — 그 경우는 소스 실패 경고가 따로 나간다."""
    stale_days = STALE_DAYS if stale_days is None else stale_days
    head = "국회 관심 의안 목록을 갱신할 때입니다"
    open_bills = [b for b in watch if not is_closed(b)]
    if not watch:
        return [f"{head} (추적 중 0건 — bills_watch.yml에 등록된 의안이 없음)"]
    if not open_bills:
        proms = [str((b.get("record") or {}).get("promulgation_date") or "") for b in watch]
        proms = [p for p in proms if p]
        n_prom = len(proms)
        tail = f", 마지막 공포 {max(proms)}" if proms else ""
        other = len(watch) - n_prom
        return [f"{head} (추적 중 0건 — 등록 {len(watch)}건 모두 닫힘: 공포 {n_prom}건"
                + (f", 사람이 닫음 {other}건" if other else "") + f"{tail})"]
    open_nos = {b["bill_no"] for b in open_bills}
    changes = [c["bill"]["last_change"] for c in bill_cards
               if (c.get("bill") or {}).get("bill_no") in open_nos and (c.get("bill") or {}).get("last_change")]
    if not changes:
        return []
    last = max(changes)
    if (today - date.fromisoformat(last)).days > stale_days:
        return [f"{head} (추적 중 {len(open_bills)}건, 마지막 단계 변화 {last})"]
    return []


# 90일: 정기국회(9~12월, 100일)와 임시회(대개 2·4·6·8월, 30일 이내)가 번갈아 열리므로, 계류 중인
# 의안이라도 석 달이면 소관위·법사위·본회의 중 어느 단계든 움직일 기회가 한 번 이상 지나간다.
# 추적 중인 의안 전부가 그보다 오래 아무 변화가 없으면, 의안이 멈춘 것보다 목록이 낡았을
# (대안 번호를 안 넣었거나, 대안반영폐기된 원안만 남은) 가능성이 높다. 운영해 보고 다시 정한다.
STALE_DAYS = 90


def _cell(v) -> str:
    return "" if v is None else str(v).replace("|", "\\|")


def render_markdown(out: dict) -> str:
    lines = [f"- 접속 경로: {out['proxy']}", f"- 조회 모드: {out['mode']}", ""]
    if out["mode"] == "skipped":
        lines.append(f"{KEY_ENV}가 없어 조회하지 않았다.")
        return "\n".join(lines)
    lines += ["| 의안번호 | 분류 | 의안명 | 제안자 | 제안일 | 소관위 처리 | 법사위 처리 | 본회의 의결 | 정부이송 | 공포일 | 공포번호 | 현재 단계 |",
              "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in out["results"]:
        w, rec = r["watch"], r["record"] or {}
        if not r["ok"]:
            lines.append(f"| {w['bill_no']} | {w.get('category', '')} | 조회 실패: {_cell(r['error'])} |  |  |  |  |  |  |  |  |  |")
            continue
        def pair(d, s):
            return " ".join(x for x in (_cell(rec.get(d)), _cell(rec.get(s))) if x)
        lines.append("| " + " | ".join([
            w["bill_no"], _cell(w.get("category")), _cell(rec.get("bill_name")), _cell(rec.get("proposer")),
            _cell(rec.get("proposed_at")),
            pair("committee_proc_date", "committee_proc_result"),
            pair("judiciary_proc_date", "judiciary_proc_result"),
            pair("plenary_date", "plenary_result"),
            _cell(rec.get("gov_transfer_date")), _cell(rec.get("promulgation_date")),
            _cell(rec.get("promulgation_no")), _cell(r["stage"]),
        ]) + " |")
    lines += ["", "| 의안번호 | law_api 대조(법령명 + 공포일) |", "|---|---|"]
    for r in out["results"]:
        if r["ok"]:
            lines.append(f"| {r['watch']['bill_no']} | {_cell(r['law_api'])} |")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description="국회 관심 의안 진행 조회(보고서 전용)")
    ap.add_argument("--sample", action="store_true",
                    help=f"{KEY_ENV}가 없을 때 키 없이 표본 모드로 조회(로컬 확인용)")
    args = ap.parse_args(argv)
    print(render_markdown(run(allow_sample=args.sample)))


if __name__ == "__main__":
    main()
