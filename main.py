"""The Funniest One-Line Text From Your Cat at 3 A.M."""

import os
from pathlib import Path

LINE = ("3:07 a.m. update: the hallway is haunted, I have screamed at it, "
        "and breakfast is now legally due.")

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
print(f"one line, {len(LINE)} of 120 allowed characters")
