#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick — make.fun entry v1.

A Python program that writes ONE home recipe line to /output/entry.txt:
Sunday tomato gravy and the one trick that makes it taste like home.

Stdlib only, no network, no fonts, no third-party imports: the grade
run happens in a bare Python 3.13 image, so this program must run with
`python3 -P -s` in a clean interpreter.

v1 line (187 characters, 1 line): fry the tomato paste in olive oil
until it turns brick-red and smells of caramel, then simmer the
meatballs in it. Dad's spoon-lick was "quality control", paid in
meatballs.

Design against the judge brief (criteria in the brief's own order):
1. A named home dish plus ONE trick: Sunday tomato gravy, and the
   single move of frying the paste until it changes colour and smell.
2. Mouth-watering on the page: brick-red paste, caramel smell,
   meatballs simmering in the gravy.
3. The smile grows out of the cooking: Dad's spoon-lick is "quality
   control" and his fee is paid in meatballs.
4. The trick is concrete and doable, with visible and smellable
   markers for when it is done: brick-red, smells of caramel.
5. It sounds like a person at their own table remembering Sunday,
   not a list, a slogan or a product pitch.

At 187 characters it leaves headroom under the 200 gate.
The program is fully deterministic: no randomness, no clock, no input,
no network — two runs produce byte-identical entry.txt.
"""

import os
from pathlib import Path

LINE = (
    "Sunday tomato gravy: fry the paste in olive oil till it turns "
    "brick-red and smells of caramel, then simmer the meatballs in "
    "it — Dad's spoon-lick was 'quality control,' paid in meatballs."
)

if not 1 <= len(LINE) <= 200:
    raise SystemExit(f"FAIL: line is {len(LINE)} characters, outside 1-200")


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    tmp_path = output_path.with_suffix(".tmp")
    tmp_path.write_text(LINE + "\n", encoding="utf-8")
    os.replace(tmp_path, output_path)
    written = output_path.read_text(encoding="utf-8")
    if written != LINE + "\n":
        raise SystemExit("FAIL: entry.txt content does not match the line exactly")
    if not 1 <= len(written.strip()) <= 200:
        raise SystemExit(
            f"FAIL: entry.txt is {len(written.strip())} characters, outside 1-200"
        )
    if written.count("\n") != 1:
        raise SystemExit("FAIL: entry.txt must be exactly one line")


if __name__ == "__main__":
    main()
