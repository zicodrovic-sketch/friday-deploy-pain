#!/usr/bin/env python3
"""One Line, Real Pain: Deploying on a Friday.

The canary was 5%. The blast radius was personal.
"""

import os

# Canary math is easy; canary luck is not.
# Five percent of traffic, one hundred percent of family.
# The flag was gradual. The phone calls were not.

LINE = (
    "At 4:58pm on Friday I enabled a feature flag for 5% of users; "
    "by 5:03 the boss's mother and my mother were both getting 100% of the bug."
)


def main() -> None:
    assert LINE.strip(), "entry must not be blank"
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 140, f"entry is {len(LINE)} chars, gate is 1-140"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
