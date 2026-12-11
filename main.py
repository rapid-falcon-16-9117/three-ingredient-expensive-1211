#!/usr/bin/env python3
"""Write the three-ingredient recipe one-liner to the output directory."""

import os
from pathlib import Path

LINE = (
    "Stuff 12 pitted Medjool dates with 60g goat cheese, wrap each in "
    "1/2 prosciutto slice, bake 8 min at 220°C: crisp, salty-sweet "
    "caramel bombs, tasting catered."
)


def main() -> None:
    # Self-check against the competition gate before writing anything.
    assert 1 <= len(LINE) <= 160, f"entry is {len(LINE)} chars, gate is 1-160"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
