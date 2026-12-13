"""Write the one-liner entry for the AI Coworker One-Liner Sprint."""

import os
import sys
from pathlib import Path

LINE = "My AI coworker booked a 1:1 on my prompt performance; I'm the bottleneck."


def output_dir() -> Path:
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def check_line(line: str) -> None:
    if not 1 <= len(line) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(line)}")
    if "\n" in line or not line.strip():
        raise ValueError("entry must be one non-blank line")


def main() -> None:
    check_line(LINE)
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    path = target / "entry.txt"
    path.write_text(LINE + "\n", encoding="utf-8")
    written = path.read_text(encoding="utf-8").rstrip("\n")
    if written != LINE:
        raise RuntimeError("entry.txt read-back does not match the line")


if __name__ == "__main__":
    main()
