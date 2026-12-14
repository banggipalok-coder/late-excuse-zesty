#!/usr/bin/env python3
"""Validate and emit one one-line late excuse for make.fun.

Stdlib only. Writes entry.txt into $MAKEFUN_OUTPUT_DIR, else /output
when it exists, else an output/ folder next to this script (absolute
path derived from __file__, never a cwd-relative path).
"""

import os
import re
import subprocess
import sys
from pathlib import Path

ENTRY = "I left 18 minutes early, but the parking gate read my plate 47 times and still needed a guard to confirm I was me."

BANNED_PHRASES = [
    "traffic",
    "alarm clock",
    "my dog",
    "sorry",
    "overslept",
]

MIN_LEN = 60
MAX_LEN = 160


def validate(text):
    errors = []

    if "\n" in text or "\r" in text:
        errors.append("entry must be a single line without newline")

    try:
        text.encode("ascii")
    except UnicodeEncodeError:
        errors.append("entry must be ASCII only")

    if not (MIN_LEN <= len(text) <= MAX_LEN):
        errors.append(f"length {len(text)} outside {MIN_LEN}-{MAX_LEN}")

    # Exactly one sentence: exactly one sentence-ending mark, at the end.
    terminators = [c for c in text if c in ".!?"]
    if len(terminators) != 1:
        errors.append(f"expected exactly 1 sentence terminator, found {len(terminators)}")
    elif not text.endswith(terminators[0]):
        errors.append("sentence terminator must be the final character")

    numbers = re.findall(r"\d+(?:\.\d+)?", text)
    if len(numbers) < 2:
        errors.append(f"expected at least 2 quantitative numbers, found {len(numbers)}")
    elif len(set(numbers)) < 2:
        errors.append("quantitative numbers must have at least 2 distinct values")

    lowered = text.lower()
    for phrase in BANNED_PHRASES:
        if phrase in lowered:
            errors.append(f"banned generic phrase present: {phrase!r}")

    return errors, numbers


def output_dir(script_dir):
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    root_output = Path("/output")
    if root_output.is_dir():
        return root_output
    return script_dir / "output"


def committed_entry(script_dir):
    """Return (status, text_or_None) for HEAD:entry.txt via git."""
    try:
        result = subprocess.run(
            ["git", "-C", str(script_dir), "show", "HEAD:entry.txt"],
            capture_output=True,
            text=True,
            timeout=10,
        )
    except (OSError, subprocess.SubprocessError):
        return "unavailable", None
    if result.returncode != 0:
        return "pending", None
    return "ok", result.stdout.rstrip("\n").rstrip("\r")


def main():
    script_dir = Path(__file__).resolve().parent
    errors, numbers = validate(ENTRY)

    print(f"Entry: {ENTRY}")
    print(f"Characters: {len(ENTRY)}")
    print(f"Numbers: {numbers} (count {len(numbers)})")

    if errors:
        for err in errors:
            print(f"FAIL: {err}")
        print("Result: FAIL")
        return 1

    out_dir = output_dir(script_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"

    # Fresh file, mode 0644 on the file only (never chmod the directory).
    with open(out_path, "wb") as fh:
        fh.write((ENTRY + "\n").encode("ascii"))
    os.chmod(out_path, 0o644)
    print(f"Wrote: {out_path} (mode 0644)")

    # Round-trip: output file must reproduce the entry text exactly.
    round_trip = out_path.read_bytes().decode("ascii").rstrip("\n").rstrip("\r")
    if round_trip != ENTRY:
        print("FAIL: round-trip output does not match entry text")
        print("Result: FAIL")
        return 1
    print("Round-trip: OK")

    # Committed entry.txt must match once a HEAD commit exists.
    status, committed = committed_entry(script_dir)
    if status == "ok":
        if committed != ENTRY:
            print("FAIL: committed entry.txt does not match entry text")
            print("Result: FAIL")
            return 1
        print("Committed entry.txt: OK")
    elif status == "pending":
        print("Committed entry.txt: pending (no HEAD commit yet)")
    else:
        print("Committed entry.txt: git unavailable, skipped")

    print("Result: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
