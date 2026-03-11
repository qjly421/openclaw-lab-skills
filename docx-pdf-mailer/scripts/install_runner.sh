#!/bin/zsh
set -e
BASE="$HOME/Documents/pdf-mail-runner"
mkdir -p "$BASE"

cat > "$BASE/run.command" <<'RUNNER'
#!/bin/zsh
set -e
cd "$(dirname "$0")"
source ./config.env

osascript <<APPLESCRIPT
with timeout of 1800 seconds
set srcPath to POSIX file "$DOCX_INPUT" as alias
set outPath to "$PDF_OUTPUT"
tell application "Microsoft Word"
    activate
    open srcPath read only true
    set theDoc to active document
    save as theDoc file name outPath file format format PDF
    close theDoc saving no
end tell
end timeout
APPLESCRIPT

python3 ./send_pdf.py --smtp-user "$QQMAIL_USER" --smtp-auth "$QQMAIL_SMTP_AUTH" --to "$MAIL_TO" --subject "$MAIL_SUBJECT" --body "$MAIL_BODY" --attachment "$PDF_OUTPUT"
echo "完成：PDF已转换并发送。"
RUNNER

cat > "$BASE/send_pdf.py" <<'PY'
#!/usr/bin/env python3
import argparse, ssl, smtplib, os
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
from email.header import Header
from email.utils import formataddr
ap=argparse.ArgumentParser();ap.add_argument('--smtp-user',required=True);ap.add_argument('--smtp-auth',required=True);ap.add_argument('--to',required=True);ap.add_argument('--subject',required=True);ap.add_argument('--body',required=True);ap.add_argument('--attachment',required=True);a=ap.parse_args()
msg=MIMEMultipart();msg['From']=formataddr((str(Header('OpenClaw Mailer','utf-8')),a.smtp_user));msg['To']=a.to;msg['Subject']=Header(a.subject,'utf-8');msg.attach(MIMEText(a.body,'plain','utf-8'))
with open(a.attachment,'rb') as f:
    part=MIMEBase('application','pdf');part.set_payload(f.read())
encoders.encode_base64(part);part.add_header('Content-Disposition',f'attachment; filename="{os.path.basename(a.attachment)}"');msg.attach(part)
ctx=ssl.create_default_context();ctx.check_hostname=False;ctx.verify_mode=ssl.CERT_NONE
with smtplib.SMTP_SSL('smtp.qq.com',465,timeout=30,context=ctx) as s:
    s.login(a.smtp_user,a.smtp_auth);s.sendmail(a.smtp_user,[a.to],msg.as_string())
print('SENT_OK')
PY

cat > "$BASE/config.env.example" <<'CFG'
DOCX_INPUT="/absolute/path/input.docx"
PDF_OUTPUT="/absolute/path/output.pdf"
MAIL_TO="target@example.com"
MAIL_SUBJECT="Revised Manuscript PDF"
MAIL_BODY="PDF attached."
QQMAIL_USER="your@qq.com"
QQMAIL_SMTP_AUTH="your_smtp_auth"
CFG

[[ -f "$BASE/config.env" ]] || cp "$BASE/config.env.example" "$BASE/config.env"
chmod +x "$BASE/run.command" "$BASE/send_pdf.py"
echo "Runner installed at: $BASE"
