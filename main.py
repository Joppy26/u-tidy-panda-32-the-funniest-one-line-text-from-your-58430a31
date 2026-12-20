#!/usr/bin/env python3
"""Write the funniest one-line text from an alarm clock after the fifth snooze.

Deterministic, standard library only. Writes one line (plus a trailing
newline) as UTF-8 to $MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to
/output/entry.txt.
"""

import os
from pathlib import Path

LINE = (
    "5th snooze. midnight-you promised a 5am gym era; blanket-you vetoed it. "
    "i'm texting the blanket now, it runs this house."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert LINE.strip(), "entry must not be only white space"
    assert len(LINE) + 1 < 140, "entry plus newline must be under 140 characters"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
