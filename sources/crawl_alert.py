# -*- coding: utf-8 -*-
"""수집 실패를 관리자에게만 [점검] 메일로 알린다 (2027-01-02 사용자 지시).

실행: python -m sources.crawl_alert   (crawl.yml의 alert 잡 — crawl 잡이 실패했을 때만)

2027-01-01부터 수집이 4회 연속 실패했는데 메일 단계가 수집 뒤에 있어 아무 알림도 없었다.
수집 코드가 깨져도 돌아야 하므로 data.json을 읽지 않고, `_ops_mail`(표준 라이브러리만) 외에는
아무것도 import하지 않는다. 실패할 때마다 한 통 보낸다(발송 기록을 남길 곳이 없다).

환경변수: RUN_URL(실패한 실행 주소), GMAIL_USER, GMAIL_APP_PASSWORD, MAIL_TO, MAIL_TO_ADMIN, DASHBOARD_URL
"""
from __future__ import annotations

import os
import sys
from datetime import datetime, timedelta, timezone

from . import _ops_mail

_KST = timezone(timedelta(hours=9))


def main() -> int:
    """종료 코드. 메일 설정이 없으면 건너뛰고 0, 발송에 실패하면 1(실행 화면에 드러나게)."""
    env = os.environ.get
    user, password = env("GMAIL_USER"), env("GMAIL_APP_PASSWORD")
    admins = _ops_mail.admin_recipients(env("MAIL_TO_ADMIN"), env("MAIL_TO"))
    if not (user and password and admins):
        print("[crawl_alert] 메일 설정(GMAIL_USER/GMAIL_APP_PASSWORD/수신자)이 없어 건너뜁니다.")
        return 0
    now = datetime.now(_KST).strftime("%Y.%m.%d %H:%M")
    lines = [
        f"정책 수집 실행이 실패했습니다({now} KST 확인). 이번 실행의 수집 결과가 화면에 반영되지 않았습니다.",
        f"실패한 실행: {env('RUN_URL') or '(주소 없음 — GitHub Actions에서 확인)'}",
    ]
    sent = _ops_mail.send_ops_alert(f"수집 실패 - {now[:10]}", lines, user=user, app_password=password,
                                    recipients=admins,
                                    dashboard_url=env("DASHBOARD_URL") or _ops_mail.DEFAULT_DASHBOARD_URL)
    return 0 if sent else 1


if __name__ == "__main__":
    sys.exit(main())
