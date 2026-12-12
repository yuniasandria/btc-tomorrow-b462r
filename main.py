"""BTC tomorrow one-line call.

Prints the single-sentence call and writes it to $ENTRY_OUT when set,
otherwise to output.txt in the working directory. Stdlib only, no network.
"""

import os
from pathlib import Path

LINE = (
    "Bitcoin closes tomorrow at $49,240: Fear and Greed at 7 plus shorts "
    "trapped above $47,560 turn Sunday's thin book into a squeeze, not a dip."
)


def main():
    target = Path((os.environ.get("ENTRY_OUT") or "").strip() or "output.txt")
    if target.parent != Path("."):
        target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
