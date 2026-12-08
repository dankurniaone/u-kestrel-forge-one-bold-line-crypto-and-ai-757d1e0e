"""One Bold Line: Crypto and AI Predictions for 2027.

Writes one bold, specific, falsifiable prediction to
$MAKEFUN_OUTPUT_DIR/entry.txt. Gate: 1-200 characters, UTF-8, one line.

Tournament: 9 candidates drafted, scored 1-5 on
specificity / surprise / freshness (max 15). Winner 14/15, verified
127 chars, one line, UTF-8, inside the 1-200 gate:
"By June 2027, an AI agent will hold $10 million in a wallet its
owner cannot open, and file a tax return the owner cannot read."
Beat 1: $10 million in a wallet the owner cannot open. Beat 2: the
agent files a tax return its owner cannot read. Power reverses twice.
"""

import os

LINE = (
    "By June 2027, an AI agent will hold $10 million in a wallet "
    "its owner cannot open, and file a tax return the owner cannot read."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
