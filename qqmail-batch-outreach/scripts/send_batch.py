#!/usr/bin/env python3
import argparse
import csv
import os
import ssl
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
from email.header import Header
from email.utils import formataddr


def mask_email(e: str) -> str:
    if "@" not in e:
        return "***"
    u, d = e.split("@", 1)
    if len(u) <= 2:
        mu = u[0] + "*"
    else:
        mu = u[:2] + "***" + u[-1]
    return f"{mu}@{d}"


def parse_args():
    p = argparse.ArgumentParser(description="QQ Mail batch outreach sender")
    p.add_argument("--smtp-user", required=True)
    p.add_argument("--smtp-auth", required=True)
    p.add_argument("--subject", required=True)
    p.add_argument("--recipients-file", required=True)
    p.add_argument("--template-file", required=True)
    p.add_argument("--attachments", nargs="*", default=[])
    p.add_argument("--preview", action="store_true")
    p.add_argument("--send", action="store_true")
    return p.parse_args()


def load_recipients(path):
    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            rows.append(r)
    return rows


def build_body(template, row):
    return template.format(
        salutation=row.get("salutation", "Dear Professor,"),
        name=row.get("name", "Professor"),
        title=row.get("title", "Professor"),
        topic=row.get("topic", "your research area"),
    )


def build_msg(sender, to_addr, subject, body, attachments):
    msg = MIMEMultipart()
    msg["From"] = formataddr((str(Header("Jinyue Zhang", "utf-8")), sender))
    msg["To"] = to_addr
    msg["Subject"] = Header(subject, "utf-8")
    msg.attach(MIMEText(body, "plain", "utf-8"))

    for ap in attachments:
        if not os.path.exists(ap):
            continue
        with open(ap, "rb") as f:
            part = MIMEBase("application", "octet-stream")
            part.set_payload(f.read())
        encoders.encode_base64(part)
        part.add_header("Content-Disposition", f'attachment; filename="{os.path.basename(ap)}"')
        msg.attach(part)
    return msg


def main():
    args = parse_args()
    if not args.preview and not args.send:
        raise SystemExit("Use --preview and/or --send")

    with open(args.template_file, encoding="utf-8") as f:
        tpl = f.read()
    recipients = load_recipients(args.recipients_file)

    # Preview
    for i, r in enumerate(recipients, 1):
        email_addr = r.get("email", "")
        body = build_body(tpl, r)
        print(f"[{i}] {mask_email(email_addr)}")
        print(body[:240].strip().replace("\n", " ") + "...")
        print("-")

    if not args.send:
        print("PREVIEW_ONLY")
        return

    ctx = ssl.create_default_context()
    ok = 0
    fail = 0
    with smtplib.SMTP_SSL("smtp.qq.com", 465, timeout=25, context=ctx) as s:
        s.login(args.smtp_user, args.smtp_auth)
        for r in recipients:
            to_addr = r.get("email", "").strip()
            if not to_addr:
                fail += 1
                continue
            body = build_body(tpl, r)
            msg = build_msg(args.smtp_user, to_addr, args.subject, body, args.attachments)
            try:
                s.sendmail(args.smtp_user, [to_addr], msg.as_string())
                ok += 1
                print(f"SENT {mask_email(to_addr)}")
            except Exception:
                fail += 1
                print(f"FAILED {mask_email(to_addr)}")

    print(f"DONE ok={ok} fail={fail}")


if __name__ == "__main__":
    main()
