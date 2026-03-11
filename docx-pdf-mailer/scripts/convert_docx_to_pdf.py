#!/usr/bin/env python3
import argparse
import subprocess
import sys


def run(input_path: str, output_path: str):
    script = f'''
with timeout of 1800 seconds
set srcPath to POSIX file "{input_path}" as alias
set outPath to "{output_path}"
tell application "Microsoft Word"
    activate
    open srcPath read only true
    set theDoc to active document
    save as theDoc file name outPath file format format PDF
    close theDoc saving no
end tell
end timeout
'''
    p = subprocess.run(["osascript", "-e", script], capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError(p.stderr.strip() or p.stdout.strip() or "Word conversion failed")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True)
    ap.add_argument("--output", required=True)
    args = ap.parse_args()
    run(args.input, args.output)
    print(f"OK {args.output}")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"ERROR {e}")
        sys.exit(1)
