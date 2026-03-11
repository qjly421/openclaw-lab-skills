---
name: docx-pdf-mailer
description: Convert DOCX to PDF with Microsoft Word on macOS and send PDF by QQ SMTP email. Supports fixed runner mode to reduce repeated permission prompts. Use for manuscript/report conversion and delivery workflows.
---

# DOCX PDF Mailer

## Capabilities

- DOCX -> PDF conversion (AppleScript + Microsoft Word)
- Email delivery with PDF attachment (QQ SMTP SSL)
- Fixed runner workflow for stable permission behavior

## Env secrets

- `QQMAIL_USER`
- `QQMAIL_SMTP_AUTH`

## Quick commands

### Convert only
```bash
python3 scripts/convert_docx_to_pdf.py --input "/path/in.docx" --output "/path/out.pdf"
```

### Send only
```bash
python3 scripts/send_pdf_email.py --to "target@example.com" --subject "PDF" --body "see attach" --attachment "/path/out.pdf"
```

### Convert + send
```bash
python3 scripts/convert_and_send.py --input "/path/in.docx" --output "/path/out.pdf" --to "target@example.com" --subject "PDF" --body "see attach"
```

## Fixed runner mode (recommended)

Use `scripts/install_runner.sh` to create a stable launcher in `~/Documents/pdf-mail-runner`.
This keeps execution path consistent and usually avoids repeated macOS permission prompts.

```bash
bash scripts/install_runner.sh
```

Then edit `~/Documents/pdf-mail-runner/config.env`, double-click `run.command`.

## Privacy

- Never hardcode real account/auth code in package files.
- Mask recipient in logs.
- Keep secrets in env/config outside shared package.
