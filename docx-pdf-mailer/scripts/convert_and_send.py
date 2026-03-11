#!/usr/bin/env python3
import argparse
import subprocess
import sys


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True)
    ap.add_argument("--output", required=True)
    ap.add_argument("--to", required=True)
    ap.add_argument("--subject", required=True)
    ap.add_argument("--body", required=True)
    args = ap.parse_args()

    r1 = subprocess.run([
        "python3", "scripts/convert_docx_to_pdf.py",
        "--input", args.input,
        "--output", args.output,
    ])
    if r1.returncode != 0:
        sys.exit(r1.returncode)

    r2 = subprocess.run([
        "python3", "scripts/send_pdf_email.py",
        "--to", args.to,
        "--subject", args.subject,
        "--body", args.body,
        "--attachment", args.output,
    ])
    sys.exit(r2.returncode)


if __name__ == "__main__":
    main()
