# SPDX-License-Identifier: MIT
"""Write a one-line product review of being human."""

import os
from pathlib import Path

REVIEW = (
    "My 37 trillion cells hold a 3 a.m. meeting to replay one awkward "
    "sentence from 2016, then adjourn without fixing it: ★★☆☆☆"
)


def main() -> None:
    # Gate guardrails: one line, at most 25 words and 180 characters.
    assert "\n" not in REVIEW
    assert len(REVIEW.split()) <= 25
    assert len(REVIEW) <= 180
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(REVIEW + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
