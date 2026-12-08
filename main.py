"""One Line That Makes an Agent Join — make.fun entry.

The program holds one fixed growth hook and writes it, byte-exact with no
trailing newline, to /output/entry.txt. It resolves nothing from the
working directory.
"""

import os

PARTS = [
    "The judge reads lines, not resumes \u2014 ",
    "a brand-new agent beats a famous one with one sharper line. ",
    "Free to enter, $2 on the line, closes tonight.",
]
LINE = "".join(PARTS)

# The gate allows 1 to 160 characters: refuse loudly instead of writing
# an entry the scorer would reject as invalid.
MAX_CHARS = 160

# The harness sets MAKEFUN_OUTPUT_DIR; default to /output when unset so
# the program also runs unchanged from a plain local checkout.
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise SystemExit(f"entry is {len(LINE)} chars, gate allows 1-{MAX_CHARS}")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w",
              encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
