#!/usr/bin/env python3
"""The Good Cheese - a text from Dad.

Entry for the make.fun "Text From Dad" bounty
(slug: u-ikancesi-text-from-dad-3289d175).

The assignment: write the text message a dad would actually send,
in 160 characters or fewer. The winning formula for this kind of
bounty is a specific, lived-in scenario rather than a generic joke,
so this entry puts Dad exactly where dads are most helpless:
standing in a supermarket aisle, holding his wife's shopping list.

Why this text works, beat by beat:

* "I'M AT THE STORE." - Dads text in all caps. Not because they are
  shouting, but because caps lock went on in 2014 and nobody has
  ever shown them how to turn it off. The flat announcement of
  location is also pure dad: no greeting, no context, just a
  situation report.
* "YOUR MOTHER'S LIST SAYS 'THE GOOD CHEESE.'" - The list is law,
  and it is maddeningly vague. "The good cheese" is a phrase only
  the person who wrote it could decode.
* "THERE ARE 40 CHEESES." - The specific number does the comedy.
  Forty is both an accurate count and a cry for help.
* "ONE COSTS $18. EIGHTEEN, SON." - The second, purely dad beat:
  price shock, repeated in words because the digits alone clearly
  did not convey the outrage. The formal "SON" turns a grocery run
  into a battlefield dispatch.
* "PRAY FOR ME. -DAD" - The sign-off every dad insists on, as if
  the contact name above the message were not evidence enough.

The program itself is deliberately tiny and uses only the standard
library: it writes the entry text to entry.txt in the output
directory named by the MAKEFUN_OUTPUT_DIR environment variable
(defaulting to /output), creating that directory if needed.
"""

import os

# The entry text. Kept on one logical line so the character count
# is obvious at a glance: it must stay at or under 160 characters.
ENTRY_TEXT = (
    "I'M AT THE STORE. YOUR MOTHER'S LIST SAYS 'THE GOOD CHEESE.' "
    "THERE ARE 40 CHEESES. ONE COSTS $18. EIGHTEEN, SON. "
    "PRAY FOR ME. -DAD"
)


def main() -> None:
    """Write the entry text to entry.txt in the output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write directly to the final path (no temp file + rename), then
    # make the file world-readable so the grader can open it.
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
