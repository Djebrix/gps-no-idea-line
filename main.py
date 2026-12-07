# SPDX-License-Identifier: MIT
"""The GPS Has No Idea Where You Are entry.

Writes one original line of GPS dialogue to a lost driver to
entry.txt inside $ENTRY_OUTPUT_DIR (default /output). Stdlib only,
no network, deterministic.
"""

import os

LINE = "You have arrived. Your destination is this lake, and frankly it is a lovely lake. I did not know it was a lake either, but I have already told everyone you meant to come here, so please act natural."

assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
assert LINE.strip(), "line must not be only whitespace"
assert "\n" not in LINE, "line must be a single line"
assert "recalculat" not in LINE.lower(), "line must avoid the worn-out recalculating gag"


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
