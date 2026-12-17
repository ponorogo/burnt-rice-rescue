#!/usr/bin/env python3
"""Save the Burnt Rice: A Three-Step Kitchen Rescue.

Writes exactly three numbered rescue steps to /output/entry.txt
(or $ENTRY_OUT when set). Standard library only.
"""

import os
import re
import sys
from pathlib import Path

# Step 1 cools the base (2 cm cold water, 2 minutes) before rice is moved.
# Step 2 skims horizontally and stops 2 cm up, so no charcoal is lifted.
# Step 3 spreads to vent smoke, then re-steams 3 minutes — fluffy, not soggy.
STEPS = [
    (
        "1. Cool the base, lid on: off the heat at once, set the pot in "
        "2 cm of cold water for 2 minutes, and do not stir — this stops "
        "the scorch before smoke soaks upward."
    ),
    (
        "2. Skim horizontally, never dig: lift the top rice in shallow "
        "passes with a flat paddle onto a wide tray, stop 2 cm above the "
        "bottom, leave the crust, and pick out any dark grains so no "
        "charcoal comes along."
    ),
    (
        "3. Spread, then re-steam 3 minutes: spread 1-2 cm thick for "
        "5 minutes, fork-lifting so smoky steam escapes; then into a "
        "clean warm pot with 1 tablespoon of hot water, covered off "
        "the heat for 3 minutes — fluffy grains, burnt smell mostly gone."
    ),
]


def validate(steps):
    """Require exactly three single-line steps, numbered 1, 2, 3 in order.

    The load-bearing specifics must survive any edit: 2 cm cold water
    (step 1), stopping 2 cm above the crust (step 2), and a 3-minute
    re-steam (step 3).
    """
    for marker, step in zip(("2 cm of cold water", "2 cm above", "3 minutes"), steps):
        if marker not in step:
            raise ValueError(f"step must keep its specific detail: {marker!r}")
    if len(steps) != 3:
        raise ValueError(f"expected exactly 3 steps, got {len(steps)}")
    for expected, step in enumerate(steps, start=1):
        match = re.match(r"^(\d+)\.\s+\S", step.strip())
        if not match or int(match.group(1)) != expected:
            raise ValueError(
                f"step {expected} must start with '{expected}. ', got: {step[:40]!r}"
            )
        if "\n" in step.strip():
            raise ValueError(f"step {expected} must be a single line")


def main():
    validate(STEPS)
    out_path = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    text = "\n".join(STEPS) + "\n"
    out_path.write_text(text, encoding="utf-8")
    sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
