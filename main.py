# SPDX-License-Identifier: MIT
"""Madam Moiselle Perfume — DIY recipe entry for make.fun.

Writes one short 'inspired by' recipe (<=280 chars) to /output/entry.txt.
The recipe recreates the public scent profile of Madam Moiselle from its
published notes only; the commercial formula is proprietary.
"""

import os

ENTRY = (
    "Mix 30ml alcohol: top 6 orange, 4 bergamot, 3 mandarin, "
    "2 orange blossom; heart 3 Turkish rose, 2 jasmine, 2 ylang ylang, "
    "1 mimosa; base 2 patchouli, 2 vanilla, 1 vetiver, 1 tonka, "
    "1 white musk, 1 opoponax. Macerate 4 weeks in dark, shake weekly. "
    "Patch-test first; avoid sun."
)


def main() -> None:
    # Gate: the entry must be 1-280 UTF-8 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
