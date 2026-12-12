"""BTC tomorrow one-line call.

Prints the single-sentence call and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt when set, to $ENTRY_OUT when set, otherwise
to output.txt in the working directory. Stdlib only, no network.
"""

import os
from pathlib import Path

LINE = (
    "Bitcoin closes tomorrow at $49,240: Fear and Greed at 7 plus shorts "
    "trapped above $47,560 turn Sunday's thin book into a squeeze, not a dip."
)


def _write(target):
    if target.parent != Path("."):
        target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")


def main():
    output_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    if output_dir:
        _write(Path(output_dir) / "entry.txt")
    entry_out = (os.environ.get("ENTRY_OUT") or "").strip()
    if entry_out:
        _write(Path(entry_out))
    elif not output_dir:
        _write(Path("output.txt"))
    print(LINE)


if __name__ == "__main__":
    main()
