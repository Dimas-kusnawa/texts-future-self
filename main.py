"""Texts From Your Future Self - make.fun entry.

Writes one funny text message from the writer's future self to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Deterministic: stdlib only, no randomness, network, or clock.
"""

import os
from pathlib import Path

ENTRY = (
    "Stop Googling your symptoms at 2am. "
    "It's not a rare disease. "
    "It's the third energy drink. "
    "Love, you in ten years."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
