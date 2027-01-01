#!/usr/bin/env python3
"""Print a red pen receipt: one person's writing lesson, score, and run number."""

from pathlib import Path

RECEIPT = (
    "Red pen receipt, run No. 4817 — 100/100: You deleted both semicolons, "
    "swapped utilize→use and 'in order to'→'to', fronted three buried "
    "verbs, and left your lone 'honestly' standing; you charge rent per "
    "word, then waive it for verbs."
)


def output_path() -> Path:
    primary = Path("/output")
    try:
        if not primary.is_dir():
            raise OSError("/output absent")
        probe = primary / ".write-probe"
        probe.write_text("", encoding="utf-8")
        probe.unlink()
        return primary / "entry.txt"
    except OSError:
        fallback = Path(__file__).resolve().parent / "output"
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback / "entry.txt"


def main() -> None:
    text = RECEIPT.strip()
    assert text and 1 <= len(text) <= 400
    output_path().write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
