"""Write the one line said to an alarm clock to /output/entry.txt."""

from pathlib import Path

TEXT = (
    "Nine more minutes — I'll shower in four, dress in two, "
    "and spend twenty lying about traffic."
)
DEST = Path("/output/entry.txt")


def main() -> None:
    if not 1 <= len(TEXT) <= 160:
        raise ValueError(f"text must be 1-160 characters, got {len(TEXT)}")
    if "\n" in TEXT or not TEXT.strip():
        raise ValueError("text must be one non-empty line")
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_text(TEXT, encoding="utf-8")
    written = DEST.read_text(encoding="utf-8")
    if written != TEXT:
        raise ValueError("entry.txt round-trip check failed")


if __name__ == "__main__":
    main()
