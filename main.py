"""Write grandma's one-line text to the grader's output file."""

import os
from pathlib import Path

# Caps lock on, money hidden in the Bible, signed with two kisses.
ENTRY = (
    "HELLO DEAR, THIS IS GRANDMA. I HID YOUR BIRTHDAY MONEY IN THE "
    "BIBLE, SO YOU'LL FIND IT WHEN YOU OPEN EITHER. XX"
)


def main() -> None:
    # Gate: one UTF-8 line of 1 to 120 characters.
    assert 1 <= len(ENTRY) <= 120
    assert "\n" not in ENTRY
    assert ENTRY.strip() == ENTRY and ENTRY.endswith("XX")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
