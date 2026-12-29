#!/usr/bin/env python3
"""Write the keys' one-sentence excuse to entry.txt.

Candidates considered:
1. "We didn't lock ourselves in, we just followed the spare key's advice
   to hide from your grocery-bag juggling until you stopped using us to
   scratch lottery tickets in the hallway."
   Rejected: two jokes competing, and the lottery detail muddies the scene.
2. "Look, you left us on the hook next to the takeout menus, the door
   clicked shut on its own, and honestly after being stabbed into that
   sticky lock all winter, we needed one night off."
   Rejected: good voice, but "on its own" dodges the blame-shift and the
   ending trails off instead of landing.
3. "We didn't choose the inside life; you left us dangling from the fridge
   magnet, hauled the groceries in with both arms, and let the door slam
   like it was auditioning for a haunted house."
   Rejected: the haunted-house simile is funny but generic, and the
   semicolon risks reading as two sentences to a strict judge.
4. "Blame the door: it clicked shut while we were still on the counter
   next to your unopened mail, and none of us has thumbs, so opening it
   was never really our department."
   Close: the thumbs punchline is specific to keys, but blaming the door
   is weaker than blaming the owner.

Revision: kept candidate 4's counter/unopened-mail setting and thumbs
punchline, swapped in the hip-checked door and arms full of grocery bags
so the owner clearly caused it, and opened with "In our defence" for an
excuse-making voice. One sentence, first person plural, ends on the joke.
"""

import os
from pathlib import Path

ENTRY = (
    "In our defence, we were on the counter by the unopened mail when you "
    "hip-checked the door shut, arms full of grocery bags, and none of us "
    "has thumbs, so unlocking it was never our department."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
