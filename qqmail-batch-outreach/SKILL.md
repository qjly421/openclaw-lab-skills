---
name: qqmail-batch-outreach
description: Send personalized batch outreach emails via QQ Mail with optional attachments. Use when user asks to draft, preview, and send multiple emails (e.g., professor outreach, follow-ups, admissions contact), while keeping credentials in environment variables and redacting private data from logs.
---

# QQ Mail Batch Outreach

## Inputs required

- Sender email (QQ mailbox)
- SMTP authorization code (never use QQ login password)
- Recipients list (name/title/email/research topic)
- Subject
- Body template (English/Chinese)
- Optional attachments (absolute paths)

## Safety and privacy rules

- Do not print auth code, password, or full sensitive IDs in logs.
- Default to **preview first**, then send only after user confirms.
- Redact private values in exported summaries.
- Keep reusable package content secret-free (no hardcoded mailbox/auth code).

## Execution steps

1. Build recipient CSV/JSON (one row per recipient).
2. Generate personalized drafts from template.
3. Return draft preview for approval.
4. Send via SMTP SSL (`smtp.qq.com:465`).
5. Save send report with masked recipient identifiers.

## Script usage

Use script: `scripts/send_batch.py`

```bash
python3 scripts/send_batch.py \
  --smtp-user "$QQMAIL_USER" \
  --smtp-auth "$QQMAIL_SMTP_AUTH" \
  --subject "硕士申请 zjy" \
  --recipients-file ./references/recipients.example.csv \
  --template-file ./references/template.example.txt \
  --attachments /path/to/resume.pdf \
  --preview
```

Send mode (after preview confirmed):

```bash
python3 scripts/send_batch.py ... --send
```

## Placeholders

Template supports placeholders:
- `{salutation}` (e.g., Dear Professor Zhang,)
- `{name}`
- `{title}`
- `{topic}`

## References

- `references/recipients.example.csv`
- `references/template.example.txt`
- `references/privacy-checklist.md`
