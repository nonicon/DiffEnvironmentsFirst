#!/usr/bin/env python3
"""The One-Sentence Debugging Rule — check the environments before the code.

Produces the entry — one debugging rule, under 200 characters — in
/output/entry.txt, or in $OUTPUT_DIR/entry.txt when that variable is set.
"""

import os

RULE = (
    "When code works on your machine but fails in production, "
    "diff the environments first \u2014 versions, variables, config \u2014 "
    "before touching a single line of code."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(RULE)
    print(f"Wrote {len(RULE)} characters to {entry_path}")


if __name__ == "__main__":
    main()
