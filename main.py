"""Emit the alarm clock's one-line excuse to the entry file."""

from pathlib import Path
import sys

EXCUSE = (
    "I did ring at 7:00 — then you hit snooze nine times, "
    "so I took it as a restraining order and stopped showing up."
)


def main(argv: list[str]) -> int:
    target = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(EXCUSE, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
