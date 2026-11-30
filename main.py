#!/usr/bin/env python3
"""One-Line Language Roast: writes a single roast line to /output/entry.txt.

Deterministic, stdlib only, no network. The gate requires /output/entry.txt
to be UTF-8 text of 1 to 160 characters, not only white space, on one line.
"""

import os

ROAST = (
    "Rust's borrow checker is a bouncer who read your diary, judged your "
    "life choices, and still won't let you hold two drinks at once."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def main() -> None:
    text = ROAST.strip()
    assert text, "roast must not be empty"
    assert "\n" not in text, "roast must be a single line"
    assert len(text) <= MAX_CHARS, f"roast is {len(text)} chars, over 160"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Verify what landed on disk, exactly as the gate will see it.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == text, "round-trip mismatch"
    assert 1 <= len(written) <= MAX_CHARS
    assert written.strip() == written
    print(f"wrote {len(written)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
