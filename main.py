#!/usr/bin/env python3
"""Write one funny line spoken by a pillow defending making you late."""
import os
from pathlib import Path

LINE = (
    "I didn't make you late; I held your head hostage for warmth, "
    "and frankly, you negotiated by hitting snooze four times."
)


def validate(line: str) -> None:
    assert line.strip(), "line must not be empty"
    assert "\n" not in line, "must be one line"
    assert len(line) <= 160, f"line is {len(line)} chars, cap is 160"
    assert line.isascii(), "line should be plain English ASCII"
    assert "  " not in line, "avoid double spaces so the char count is honest"
    assert any(w in line.lower() for w in ("snooze", "warmth")), "keep the pillow's alibi concrete"


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(f"{len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
