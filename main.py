"""The Funniest One-Line Thing Your Laptop Said Before Dying entry.

Prints exactly one line (1-120 characters, plain text, no links or
emoji): a dying laptop's funny last words. Also writes the line to
entry.txt in $OUTPUT_DIR (default /output) for the make.fun gate.
"""

import os
from pathlib import Path

ENTRY = (
    "Tell my charger I loved her, delete my browser history, and "
    "whatever you do, do not restart me during an update."
)


def main() -> None:
    # Guard the bounty rules: one plain line, 1-120 characters.
    # Checked here so a future edit to ENTRY fails loudly, not at grading.
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 120, f"Entry is {len(ENTRY)} characters (max 120)"
    assert "http" not in ENTRY.lower()

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        pass

    print(ENTRY)


if __name__ == "__main__":
    main()
