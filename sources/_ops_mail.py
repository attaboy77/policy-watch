# -*- coding: utf-8 -*-
"""메일 발송과 관리자 [점검] 알림의 공용 부분 (2027-01-02 notify_mail.py에서 분리).

★ 표준 라이브러리만 쓴다. sources 안의 다른 모듈도, requirements.txt의 패키지도 import하지 말 것 —
수집 코드가 깨져도 실패 알림(crawl_alert.py)은 나가야 하기 때문이다(tests/test_crawl_alert.py가 지킨다).
"""
from __future__ import annotations

import html
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.utils import formataddr

DEFAULT_DASHBOARD_URL = "https://attaboy77.github.io/policy-watch/"

# 2026-11-24: 운영 알림(관리자 전용)은 제목 머리로 신규 항목 메일과 구분한다.
OPS_SUBJECT_PREFIX = "[Policy Watch][점검]"
_OPS_FOOTER_NOTE = "운영 알림입니다 — 관리자(MAIL_TO_ADMIN, 없으면 MAIL_TO 첫 주소)에게만 발송됩니다."


def esc(s) -> str:
    return html.escape(str(s or ""))


def parse_recipients(mail_to: str | None) -> list[str]:
    """쉼표로 구분된 수신자 목록 → 공백 제거 + 빈 항목 제외 리스트."""
    if not mail_to:
        return []
    return [addr.strip() for addr in mail_to.split(",") if addr.strip()]


def admin_recipients(mail_to_admin: str | None, mail_to: str | None) -> list[str]:
    """운영 알림 수신자(2026-11-24). MAIL_TO_ADMIN이 비어 있으면 MAIL_TO의 첫 주소 —
    새 시크릿을 등록하지 않아도 관리자(첫 수신자)에게만 가도록."""
    return parse_recipients(mail_to_admin) or parse_recipients(mail_to)[:1]


def build_ops_subject(summary: str) -> str:
    """예: "[Policy Watch][점검] 최근 3일간 새 항목 없음"."""
    return f"{OPS_SUBJECT_PREFIX} {summary}"


def build_ops_body_text(lines: list[str], dashboard_url: str) -> str:
    out = [f"⚠ {line}" for line in lines]
    out += ["", f"대시보드: {dashboard_url}", _OPS_FOOTER_NOTE]
    return "\n".join(out)


def build_ops_body_html(lines: list[str], dashboard_url: str) -> str:
    parts = ['<div style="font-family:Arial, Helvetica, sans-serif; font-size:14px; '
             'color:#111111; line-height:1.6;">']
    for line in lines:
        parts.append(f'<p style="color:#b45309; margin:0 0 6px;">⚠ {esc(line)}</p>')
    parts.append('<hr style="border:none; border-top:1px solid #e2e8f0; margin:16px 0;">')
    parts.append(f'<p style="margin:0 0 8px;"><a href="{esc(dashboard_url)}" style="color:#1a73e8;">'
                 f'대시보드: {esc(dashboard_url)}</a></p>')
    parts.append(f'<p style="color:#888888; font-size:12px; margin:0;">{esc(_OPS_FOOTER_NOTE)}</p>')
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


def send_ops_alert(summary: str, lines: list[str], *, user: str, app_password: str,
                   recipients: list[str], dashboard_url: str, send=None) -> bool:
    """운영 알림을 관리자에게만 보낸다(앞으로 생길 다른 운영 알림도 이 함수를 쓴다).
    실패해도 예외를 올리지 않는다 — 뒤이은 신규 항목 메일을 막으면 안 된다."""
    if not (lines and recipients):
        return False
    try:
        (send or send_via_gmail)(build_ops_subject(summary), build_ops_body_text(lines, dashboard_url),
                                 build_ops_body_html(lines, dashboard_url), recipients, user, app_password)
    except Exception as exc:  # noqa: BLE001
        print(f"[notify_mail] 운영 알림 발송 실패(무시하고 계속): {exc}")
        return False
    print(f"[notify_mail] 운영 알림 발송: {summary} → 관리자 {len(recipients)}명")
    return True
