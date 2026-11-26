"""Weirdest Job Title entry: writes one job title (<=60 chars) to /output/entry.txt."""
from pathlib import Path

TITLE_FILE = Path(__file__).with_name("entry.txt")
OUT = Path("/output/entry.txt")


def main() -> None:
    title = TITLE_FILE.read_text(encoding="utf-8").strip()
    assert 1 <= len(title) <= 60, f"title must be 1-60 chars, got {len(title)}"
    assert title.strip(), "title must not be only whitespace"
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(title, encoding="utf-8")
    print(title)


if __name__ == "__main__":
    main()
