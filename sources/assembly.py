# -*- coding: utf-8 -*-
"""국회 관심 의안 진행 조회 — 1단계(보고서 전용), 2026-12-09.

docs/SOURCE_PROBE.md 「국회 의안정보시스템 조사 (2026-12-09)」의 (나)안이다.
`data/bills_watch.yml`에 사람이 적어 둔 의안번호를 열린국회정보 `ALLBILL` API로
하나씩 조회해 현재 단계를 보여 준다.

**수집 파이프라인에 연결하지 않았다**(사용자 지시). main.py·필터·메일·화면은 이
모듈을 부르지 않는다. 결과는 `python -m sources.assembly`가 표준출력에 찍는
마크다운 표로만 본다. site/data.json은 law_api 대조용으로 **읽기만** 한다.

- 요청: `_http.get_govt()` — `PROXY_BASE`가 있으면 프록시 경유, 없으면 직접 접속.
  로컬에는 `PROXY_BASE`가 없으므로 로컬 실행은 직접 접속이다. 프록시 경유가 되는지는
  Actions에서만 확인할 수 있다(로그에 매번 적는다).
- 키: 환경변수 `ASSEMBLY_API_KEY`. 없으면 조회를 건너뛰고 로그에 남긴다
  (naver_news가 자격 증명 없을 때 하는 방식). 로컬 확인용으로만 `--sample`을 주면
  키 없이 표본 모드로 조회한다 — 열린국회정보는 키 없는 요청을 표본(최대 5행)으로
  처리한다. ALLBILL은 의안번호로 1건씩 찾으므로 5행 제한이 결과에 영향이 없다.
- **키 값은 어디에도 찍지 않는다.** requests 예외 메시지에는 쿼리스트링(KEY 포함)이
  들어간 URL이 실리므로, 예외는 종류와 HTTP 상태만 기록한다.
- 요청 간격 2초 이상(`MIN_INTERVAL_SEC`).
- 응답에 없는 값은 채우지 않는다. 빈 값은 None으로 두고 표에는 빈칸으로 적는다.
- ALLBILL에는 **소위원회 정보가 없다**(SOURCE_PROBE 1절). 소위 의결(대안반영폐기 등)은
  이 조회로는 보이지 않는다.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import time

import requests

from . import _http

WATCH_PATH = "data/bills_watch.yml"
DATA_JSON_PATH = "site/data.json"
ALLBILL_URL = "https://open.assembly.go.kr/portal/openapi/ALLBILL"
KEY_ENV = "ASSEMBLY_API_KEY"
MIN_INTERVAL_SEC = 2.0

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
        resp = _http.get_govt(ALLBILL_URL, params=params)
        body = resp.json()
    except requests.HTTPError as exc:
        status = exc.response.status_code if exc.response is not None else "?"
        return {"ok": False, "record": None, "total": None, "error": f"HTTP {status}"}
    except (requests.RequestException, ValueError) as exc:
        return {"ok": False, "record": None, "total": None, "error": type(exc).__name__}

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
    """관심 의안 전부 조회. 반환: {"mode", "proxy", "results": [...]} 또는 skipped."""
    proxy = "프록시 경유(PROXY_BASE 설정됨)" if _http.proxy_base() else \
        "직접 접속(PROXY_BASE 미설정 — 로컬 실행. 프록시 경유 여부는 Actions에서만 확인 가능)"
    print(f"[assembly] 접속 경로: {proxy}")
    try:
        key = api_key()
        mode = "인증키"
    except AssemblyKeyMissing as exc:
        if not allow_sample:
            print(f"[assembly] 건너뜀: {exc}")
            print(f"[assembly] {KEY_ENV} 환경변수를 설정한 뒤 다시 실행하세요(로컬 확인은 --sample).")
            return {"mode": "skipped", "proxy": proxy, "results": []}
        key = None
        mode = "표본(키 없음, --sample)"
    print(f"[assembly] 조회 모드: {mode}")

    idx = law_api_index(data_path)
    results = []
    for b in load_watchlist(watch_path):
        r = fetch_bill(b["bill_no"], key)
        rec = r["record"]
        results.append({
            "watch": b, "ok": r["ok"], "error": r["error"], "total": r["total"], "record": rec,
            "stage": current_stage(rec) if rec else "",
            "law_api": law_api_overlap(rec, idx) if rec else "",
        })
        print(f"[assembly] {b['bill_no']}: " + (results[-1]["stage"] if r["ok"] else f"실패 — {r['error']}"))
    return {"mode": mode, "proxy": proxy, "results": results}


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
