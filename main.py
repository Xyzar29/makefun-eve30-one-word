"""One Word Monday: write the single word that sums up Monday.

The chosen word is "rebooting": Monday is the system coming back
online after the weekend shutdown -- slow to start, fans spinning,
everything loading again at once.
"""

import os


WORD = "rebooting"


def main() -> None:
    # Self-check against the competition gate: 1-16 characters, not
    # only whitespace, so a bad word fails loudly instead of silently.
    if not 1 <= len(WORD) <= 16 or not WORD.strip():
        raise ValueError(f"entry word fails the gate: {WORD!r}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(WORD)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
