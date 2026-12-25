#!/usr/bin/env python3
"""Write the one-line ramen contest entry to /output/entry.txt."""

import os
from pathlib import Path

LINE = "Toast 1 tbsp white miso in a dry pan until caramelized, add 2 cups chicken stock, 1 tsp soy, simmer 5 min, add fresh ramen noodles 2 min, top with a 6½-min egg, scallions, corn and 1 tsp chili crisp."


def main() -> None:
    """Write the entry as UTF-8 with exactly one trailing newline."""
    if not LINE.strip() or len(LINE) > 200 or "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be one non-blank line of at most 200 characters")
    out = Path(os.environ.get("RAMEN_ENTRY_OUTPUT") or "/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes((LINE + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
