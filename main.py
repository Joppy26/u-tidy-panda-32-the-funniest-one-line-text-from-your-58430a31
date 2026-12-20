#!/usr/bin/env python3
"""Write the funniest one-line text from an alarm clock after the fifth snooze.

Deterministic, standard library only. Writes one line (plus a trailing
newline) as UTF-8 to $MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to
/output/entry.txt.
"""

import os
from pathlib import Path

# Three beats: the count (fifth snooze), the betrayal (midnight-you's gym
# promise vetoed by blanket-you), and the resignation (the clock quits and
# reports to the blanket, the real authority in the house).
LINE = (
    "5th snooze. midnight-you promised a 5am gym era, blanket-you vetoed it. "
    "i quit. i'm texting the blanket now. it runs this house."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert LINE == LINE.strip() and LINE, "entry must have no edge whitespace"
    assert "5th snooze" in LINE, "entry must reference the fifth snooze"
    assert len(LINE) + 1 < 140, "entry plus newline must be under 140 characters"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
