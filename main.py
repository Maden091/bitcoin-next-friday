#!/usr/bin/env python3
"""Bitcoin Next Friday: one number, one reason.

Writes the single-line entry to $MAKEFUN_OUTPUT_DIR/output.txt and
prints the same line to stdout. Deterministic, standard library only.
"""

import os
import stat

LINE = (
    "$46,850 next Friday (Dec 18) — the ETF bid already faded: $809M in "
    "Mon-Wed flipped to $238M out Thu-Fri, leaving no marginal buyer "
    "under thin mid-December liquidity."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "output.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
        os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
