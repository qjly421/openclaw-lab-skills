# OpenClaw Lab Skills

A public collection of practical OpenClaw skills for research workflows.

## Included Skills

### 1) `docx-pdf-mailer`
Convert DOCX to PDF on macOS (Microsoft Word) and send the PDF via QQ SMTP.

**Main features**
- DOCX -> PDF conversion
- Email delivery with PDF attachment
- Fixed runner mode to reduce repeated permission prompts

### 2) `qqmail-batch-outreach`
Send personalized batch outreach emails via QQ Mail with optional attachments.

**Main features**
- Recipient CSV-based batch sending
- Template placeholders for personalization
- Preview-first workflow before actual send
- Privacy-safe logging (masked recipient addresses)

### 3) `research-figure-to-editable-ppt`
Turn structured research figures into editable PowerPoint slides.

**Main features**
- Synthetic transformer-style public sample generation
- OCR-assisted reconstruction workflow
- Editable PPT output with PPT-native shapes
- Public-safe example packaging for demos and repo sharing

---

## Quick Start

1. Copy the skill folder to your OpenClaw skills directory.
2. Set environment variables for QQ SMTP credentials:
   - `QQMAIL_USER`
   - `QQMAIL_SMTP_AUTH`
3. Run skill scripts according to each skill's `SKILL.md`.

## Privacy & Security

- This repo contains **no real credentials**.
- Keep SMTP auth codes in local environment variables or local config files only.
- Do not commit real recipient lists with private emails.

## License

MIT
