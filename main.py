"""Typing-dots one-liner entry.

The joke needs the exact moment in it: a long burst of typing, the
dots vanishing, and a small lived-in detail (noodles reheated for the
third time) that makes the silence feel personal rather than generic.
"""

import os
from pathlib import Path

# Finisher check 27 Dec: entry unchanged, gate re-verified before submit.
# 128 characters, inside the 140-character gate from RULES.txt.
ENTRY = (
    "Those dots typed for a minute, vanished, and now I'm reheating "
    "my noodles for the third time like silence needs a warm meal too."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY.strip() == ENTRY
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
