"""Write the letter to a future self to entry.txt.

Craft note: one timestamped purchase, one plain cost, then a small ritual
the future self can actually perform when the next chart glows.
"""
import os
from pathlib import Path

ENTRY = (
    "Dear future me, remember 2:13 a.m., when I bought a coin because a "
    "stranger's chart had three green arrows and I called that research? "
    "It cost me $412 and one night's sleep. The lesson was never 'never "
    "buy'; it was 'never buy what you cannot explain to a tired friend in "
    "one minute.' Keep the screenshot. If the next chart glows, make tea, "
    "write the reason down, and let morning vote too. Love, the version "
    "of you who paid tuition."
)
assert len(ENTRY) <= 500

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
# Revision: the tea ritual stays, because a lesson needs a handle.
