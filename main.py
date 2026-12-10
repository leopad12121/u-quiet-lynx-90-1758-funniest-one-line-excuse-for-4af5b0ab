"""Funniest One-Line Excuse for Being Late.

Writes one line, a funny excuse for being late, to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set, for local validation).
No network, no dependencies, deterministic.
"""

import os

LINE = (
    "Sorry I'm late — I wandered into a wedding photo, and "
    "leaving mid-picture felt rude."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
