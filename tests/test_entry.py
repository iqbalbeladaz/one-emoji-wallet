#!/usr/bin/env python3
"""Local checks for the One Emoji for Your Wallet Today entry."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run_entry():
    subprocess.run([sys.executable, str(ROOT / "main.py")], check=True,
                   capture_output=True)
    return Path("/output/entry.txt").read_bytes()


def test_entry_is_exactly_one_emoji():
    data = run_entry()
    text = data.decode("utf-8")
    assert text == "\U0001F573\uFE0F", f"unexpected entry: {text!r}"
    assert len(text) == 2, "entry must be one grapheme (hole + VS16)"
    assert data == b"\xf0\x9f\x95\xb3\xef\xb8\x8f", f"unexpected bytes: {data!r}"
    assert 1 <= len(text) <= 280, "gate: 1-280 characters"
    assert text.strip() == text, "no surrounding whitespace"


def test_entry_is_deterministic():
    assert run_entry() == run_entry() == b"\xf0\x9f\x95\xb3\xef\xb8\x8f"


if __name__ == "__main__":
    test_entry_is_exactly_one_emoji()
    test_entry_is_deterministic()
    print("all local checks passed")
