#!/usr/bin/env python3
"""make.fun entry: writes the washing machine's one-line excuse to /output/entry.txt."""

import os

# The deliverable: exactly one line, 160 characters or fewer, in the
# washing machine's own first-person voice, with concrete petty detail
# and a punchline in the back half.
EXCUSE = (
    "The sanitize cycle ate your red wool sock — that setting runs scalding and answers "
    "to nobody; I just lock the door and pretend I saw nothing."
)

def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = EXCUSE.strip() + "\n"
    assert 1 <= len(EXCUSE.strip()) <= 160, "excuse must be 1-160 chars"
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(text, end="")

if __name__ == "__main__":
    main()
