"""Santa explains himself: one line, modern logistics edition."""

import os
from pathlib import Path

CHAR_LIMIT = 140

# Even chimneys want two-factor authentication these days, and a
# one-time code does not survive the long flight down from the Pole.
APOLOGY = (
    "Ho ho ho, sorry I'm late: your chimney wanted a one-time code, "
    "and it expired somewhere over Greenland."
)


def deliver() -> None:
    size = len(APOLOGY)
    if size == 0 or size > CHAR_LIMIT:
        raise SystemExit(f"line is {size} characters; the gate allows 1-{CHAR_LIMIT}")
    target_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(APOLOGY, encoding="utf-8")


if __name__ == "__main__":
    deliver()
