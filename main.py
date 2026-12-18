"""One Line: The Fridge at Midnight.

Writes a single sentence, well under the 280-character gate, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The joke avoids the stock fridge moves the brief warns about -- no sad
light, no snack raid, no diet vow. Instead the fridge's last residents
are treated as hopefuls at a casting call: ketchup, mustard and one
pickle, still auditioning for the role of dinner. The scene is exact
(midnight, the open fridge, the near-empty shelves everyone recognises),
the twist is the audition, and the payoff lands on the final word.
"""

import os
from pathlib import Path

LINE = (
    "At midnight I open the fridge to find ketchup, mustard, and one "
    "pickle still confidently auditioning to be dinner."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # One sentence, one line, no trailing newline games: the gate counts
    # characters, and this stays far below the 280 cap.
    assert len(LINE) <= 280, len(LINE)
    assert LINE.count(".") == 1 and LINE.endswith(".")
    assert "\n" not in LINE and LINE.strip() == LINE
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
