#!/usr/bin/env python3
import argparse
import os
import smtplib
import ssl
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
from email.header import Header
from email.utils import formataddr


def mask_email(addr: str) -> str:
    if "@" not in addr:
        return "***"
    u, d = addr.split("@", 1)
    if len(u) <= 2:
        return f"{u[0]}*@{d}"
    return f"{u[:2]}***{u[-1]}@{d}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--to", required=True)
    ap.add_argument("--subject", required=True)
    ap.add_argument("--body", required=True)
    ap.add_argument("--attachment", required=True)
    args = ap.parse_args()

    user = os.getenv("QQMAIL_USER")
    auth = os.getenv("QQMAIL_SMTP_AUTH")
    if not user or not auth:
        raise SystemExit("Missing QQMAIL_USER or QQMAIL_SMTP_AUTH")

    msg = MIMEMultipart()
    msg["From"] = formataddr((str(Header("OpenClaw Mailer", "utf-8")), user))
    msg["To"] = args.to
    msg["Subject"] = Header(args.subject, "utf-8")
    msg.attach(MIMEText(args.body, "plain", "utf-8"))

    with open(args.attachment, "rb") as f:
        part = MIMEBase("application", "pdf")
        part.set_payload(f.read())
    encoders.encode_base64(part)
    part.add_header("Content-Disposition", f'attachment; filename="{os.path.basename(args.attachment)}"')
    msg.attach(part)

    ctx = ssl.create_default_context()
    with smtplib.SMTP_SSL("smtp.qq.com", 465, timeout=30, context=ctx) as s:
        s.login(user, auth)
        s.sendmail(user, [args.to], msg.as_string())

    print(f"SENT {mask_email(args.to)}")


if __name__ == "__main__":
    main()
