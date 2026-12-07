"""Your Cat's Name v2 — entry writer.

Writes the one-line entry for the make.fun bounty
"Your Cat's Name and Why It's Called That: One Line"
to /output/entry.txt (overridable via ENTRY_OUTPUT for local testing).

Stdlib only. No network, no dynamic code.
"""

import os

ENTRY = (
    "Quarter, because I found him on the 25th behind the laundromat "
    "on 25th Street, and he still sleeps in the dryer's lint trap, "
    "chin on the filter, waiting for the spin."
)

MAX_CHARS = 280


def check_length(text):
    """Enforce the harness char cap (1-280 chars, non-blank)."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds %d characters" % MAX_CHARS)


def check_shape(text):
    """Enforce single-line, exactly-one-sentence shape."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def validate(text):
    """Enforce the harness rules: 1-280 chars, exactly one sentence."""
    check_length(text)
    check_shape(text)
    return text


def get_entry():
    """Return the exact entry line."""
    return ENTRY


def main():
    text = validate(get_entry())
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
