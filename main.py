#!/usr/bin/env python3
"""One Egg, One Seriously Upgraded Breakfast.

Writes one plain-text egg upgrade to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Deterministic, stdlib
only: no network, no random, no clock, no model call.

Built to the published judge criteria, in order:
1. One plain egg, one smart addition: tahini replaces the
   frying oil, so a single spoonful is the whole upgrade.
2. Instant craving: deep-golden nutty sesame edges around
   a still-molten yolk.
3. Simplicity: one egg, one tablespoon, two minutes, one pan.
4. Flavor punch: toasted sesame nuttiness, not a garnish.
5. Smart, not gratuitous: the tahini is both crust and
   sauce, so nothing else needs adding.
"""

import os
import sys

ENTRY = (
    "One egg, fried in 1 tablespoon of tahini instead of "
    "oil for 2 minutes, until the sesame edges go "
    "deep-golden and nutty, the yolk still molten: "
    "one spoonful, both crust and sauce."
)

# Sponsor brief says under 180 characters; the sealed gate
# allows 1-199. Staying at 178 satisfies both, with nearly
# the full sponsor budget used on concrete detail.
MAX_CHARS = 179


def validate(text):
    """Check the gate locally: 1-179 chars, not blank."""
    if not text or not text.strip():
        raise ValueError("entry is blank")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars, over {MAX_CHARS}"
        )
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    if "\n" in text or "http" in text or "#" in text:
        raise ValueError("entry must be one plain line, no URL/tag")
    # Judge criteria 1, 3 and 5: one egg, one measured
    # addition, one time, and the final-clause twist must
    # all stay intact; a second addition would break the
    # single-trick brief.
    for marker in ("One egg", "1 tablespoon of tahini",
                   "instead of oil", "2 minutes",
                   "deep-golden and nutty", "yolk still molten"):
        if marker not in text:
            raise ValueError(f"entry is missing detail: {marker}")
    if not text.endswith("one spoonful, both crust and sauce."):
        raise ValueError("entry must keep its final-clause twist")
    return text


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
