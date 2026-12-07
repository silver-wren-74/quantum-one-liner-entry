#!/usr/bin/env python3
"""Quantum One-Liner Sprint — writes one funny line to /output/entry.txt.

Revision pass (winning-standard B, addendum 4 Des):
- v1 draft: "At 3:12 a.m. Schrödinger's cat texted Mia: 'Alive and dead — bring
  tuna by 6, or dig the grave yourself.'"
- v2 (this file): tightened the opening (dropped "At", dropped the em dash)
  so the line lands in two hard beats and ends on the threat — a named second
  person (Mia) who must act, an exact time (3:12 a.m.) and deadline (by 6),
  and a social consequence (dig the grave yourself). Shorter = better on the
  byte tie-break; no trailing newline so the file holds exactly the line.
"""

import os

LINE = "3:12 a.m. Schrödinger's cat texted Mia: 'Alive and dead. Bring tuna by 6, or dig the grave yourself.'"

# Gate: /output/entry.txt must hold 1-280 characters of non-whitespace text.
assert 1 <= len(LINE.strip()) <= 280, f"line is {len(LINE)} chars, gate is 1-280"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
