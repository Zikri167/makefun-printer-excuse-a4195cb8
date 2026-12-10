import os
from pathlib import Path

ENTRY = "It works until the one page that proves I did the work."


def check_entry(text):
    if text != text.strip() or not text.strip():
        raise ValueError("entry needs real words, not padding")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry must stay on one clean line")
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1-160 characters")


def main():
    check_entry(ENTRY)
    target = Path(os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
