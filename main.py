"""make.fun entry: Placard from 3026.

Writes one deadpan, funny museum wall card sentence from the year 3026
explaining a 2026 household object, at most 280 characters,
to /output/entry.txt.
Deterministic, standard library only, no network access.
"""

import os
from pathlib import Path

ENTRY = "Charging Cable (2026). Humans carried one everywhere, yet never had one when needed. The ritual tangling suggests religious significance. Do not untangle: the knot is load-bearing."

MAX_CHARS = 280


def main() -> None:
    assert len(ENTRY) <= MAX_CHARS, (
        f"entry is {len(ENTRY)} chars, over the {MAX_CHARS} limit"
    )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
