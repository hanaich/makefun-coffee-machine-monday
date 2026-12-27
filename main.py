"""Coffee Machine Monday Excuse — make.fun entry.

Writes one line (<=160 chars): a coffee machine's own excuse, in its own
voice, for being slow on a Monday morning, to /output/entry.txt.

The joke literalizes "rise and grind" through the grinder itself, then
lands the slowness as a second beat ("drip at legal speed") — machine
voice (grinder + drip), explicit Monday, no stock warming-up excuse.
"""
import os
import sys

LINE = (
    "Sorry, my grinder heard 'rise and grind' Monday at 6 a.m., "
    "filed for workers' comp, so I drip at legal speed now."
)


def validate(text: str) -> None:
    if not text.strip():
        raise ValueError("entry is blank")
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must be a single line, no control chars")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry length {len(text)} outside 1-160")
    text.encode("utf-8")  # gate requires UTF-8


def output_path() -> str:
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        try:
            os.makedirs("/output", exist_ok=True)
            return "/output/entry.txt"
        except OSError:
            pass
    local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main() -> int:
    validate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    with open(path, encoding="utf-8") as fh:
        back = fh.read()
    validate(back)
    if back != LINE:
        raise ValueError("read-back mismatch")
    print(f"wrote {len(LINE)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
