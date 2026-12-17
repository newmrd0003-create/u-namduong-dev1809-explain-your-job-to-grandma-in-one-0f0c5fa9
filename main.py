#!/usr/bin/env python3
"""Explain Your Job to Grandma in One Line — a make.fun entry.

The joke translates a prompt engineer into kitchen appliances:
grandma knows toasters, not language models, so the job becomes
teaching one to write poems and then fact-checking its history.
Nineteen words, one sentence, under the 25-word cap.
"""

import os
from pathlib import Path

LINE = (
    "Grandma, I teach a very smart toaster to write poems, "
    "then argue with it when it lies about history."
)
WORD_LIMIT = 25
CHAR_LIMIT = 200


def validate(text: str) -> str:
    """Hold the line to the bounty caps before writing it out."""
    if text != text.strip() or "\n" in text:
        raise ValueError("entry must be one clean line")
    if not 1 <= len(text.split()) <= WORD_LIMIT:
        raise ValueError(f"entry must be 1-{WORD_LIMIT} words")
    if not 1 <= len(text) <= CHAR_LIMIT:
        raise ValueError(f"entry must be 1-{CHAR_LIMIT} characters")
    return text


def main() -> None:
    # The harness points MAKEFUN_OUTPUT_DIR at its sandbox output.
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(validate(LINE) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
