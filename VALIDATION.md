# Validation record

Tested on Windows from `earning-experiment/ramen-entry` with Python, using the `RAMEN_ENTRY_OUTPUT` override for the local output path (the entry code defaults to `/output/entry.txt` on the grader).

- `python main.py` exit code `0`, empty stdout and stderr.
- Output bytes: `201` = `199` entry characters (200 UTF-8 bytes, one is U+00BD) + one LF.
- Output characters including LF: `200`; `splitlines()`: `1`; LF count: `1`; CR present: `False`.
- Output is nonblank, ends with one trailing newline, and is exactly `main.LINE + "\n"` encoded as UTF-8.
- Two runs produced byte-identical entries; output sha256: `89c8078c16246dc916287d94cf7299443a603e96ed47f7fec10c6aaa0dd80eff`.
- `main.py` size: `809` bytes, LF-only; sha256: `8f7409e53671672c4ba9cee2237ce0d2325643db62891e85ced8842eb202b58e`.
- README assertions: the three requested badge lines are present verbatim, no template placeholders remain, and `## Run it` contains `python3 main.py`.
- `.makefun/owner.json` parses as JSON with wallet `9sRXbWZaNZbiMh9mnVx8HWH2qtZNQjHFXCsGxgCuFzmy`.
- `LICENSE` begins with `MIT License` and `Copyright (c) 2026 wenmuluo56`.

Output repr:

```text
'Toast 1 tbsp white miso in a dry pan until caramelized, add 2 cups chicken stock, 1 tsp soy, simmer 5 min, add fresh ramen noodles 2 min, top with a 6½-min egg, scallions, corn and 1 tsp chili crisp.\n'
```
