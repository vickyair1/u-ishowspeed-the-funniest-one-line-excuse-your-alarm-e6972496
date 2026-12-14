from pathlib import Path

LINE = 'I did ring at 7:00 — then you hit snooze nine times, so I took it as a restraining order and stopped showing up.'

def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
