"""Write the slept-through-the-alarm excuse to the output entry file."""
import os
from pathlib import Path

BASE = Path(__file__).resolve().parent
LIMIT = 140


def load_excuse():
    line = (BASE / "entry.txt").read_text(encoding="utf-8").strip()
    if not line:
        raise SystemExit("excuse line is missing")
    if len(line) > LIMIT:
        raise SystemExit(f"excuse is {len(line)} chars, limit is {LIMIT}")
    if "\n" in line:
        raise SystemExit("the excuse must be one short line")
    return line


def publish(line):
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    if target.read_text(encoding="utf-8").strip() != line:
        raise SystemExit("published excuse differs from the source")
    return target


if __name__ == "__main__":
    excuse_line = load_excuse()
    print(publish(excuse_line), len(excuse_line))
