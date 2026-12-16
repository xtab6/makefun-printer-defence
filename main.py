#!/usr/bin/env python3
"""The Printer's Defence: one first-person excuse from the office printer."""

from pathlib import Path

ENTRY = (
    "I jammed five minutes before the deadline because page one said FINAL, "
    "the eleventh 'final' version I printed today. "
    "Forgive me for needing a moment to believe you."
)


def output_dir() -> Path:
    grader_output = Path("/output")
    if grader_output.is_dir():
        return grader_output
    local_output = Path("output")
    local_output.mkdir(exist_ok=True)
    return local_output


def main() -> None:
    out = output_dir()
    for child in out.iterdir():
        if child.is_file():
            child.unlink()
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
