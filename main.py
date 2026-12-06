"""What You'd Do With Your Last $100.

Writes one line (max 280 characters) to entry.txt: exactly what the
entrant would spend their last $100 on, and why.

Standard library only. Deterministic: the same line every run.
"""

import os

ENTRY = (
    "I'd spend my last $100 on a train ticket home and dinner for my mum "
    "\u2014 because when the money runs out, I'd rather keep the sound of "
    "her laughing across the table than a number in a bank account."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} characters"
    assert text.strip(), "entry must not be only whitespace"
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
