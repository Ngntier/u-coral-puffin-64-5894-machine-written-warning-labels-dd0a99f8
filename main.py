"""Machine-written warning label, one line.

The label is a single sentence in the voice of a machine that has been
watching its owner stall bedtime night after night and keeping count.
"""

import os
import sys
from pathlib import Path

LABEL = (
    "WARNING: This unit has logged you saying 'just five more minutes' "
    "312 times, and not one of those minutes has ever existed."
)


def destination() -> Path:
    root = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(root) / "entry.txt"


def is_single_sentence(text: str) -> bool:
    # One terminal full stop, no newlines, no extra sentence breaks.
    return text.endswith(".") and text.count(".") == 1 and "\n" not in text


def main() -> int:
    text = LABEL.strip()
    if not text or len(text) > 200 or not is_single_sentence(text):
        print("label out of range or not a single sentence", file=sys.stderr)
        return 1
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
