#!/usr/bin/env python3
"""three-word-outage-alert — write the entry to /output/entry.txt.

Deterministic, standard-library only, no network access.
"""

import os
from pathlib import Path

LINE = "Prod Is Haunted (the rollback restored last week's outage)"


def main() -> None:
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE
    # Form gate: exactly three words before the parenthetical reason.
    head, sep, tail = LINE.partition(" (")
    assert sep and tail.endswith(")") and len(head.split()) == 3
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
        fh.flush()
        os.fsync(fh.fileno())
    os.chmod(output, 0o644)


if __name__ == "__main__":
    main()
