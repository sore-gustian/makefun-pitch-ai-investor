"""Expiry Ledger, Sunday Seven: the whole pitch exchange, score 84.

Writes the finished pitch exchange to entry.txt in the output folder
named by MAKEFUN_OUTPUT_DIR, falling back to /output.
"""

import os
from pathlib import Path

ENTRY = """Expiry Ledger. Every Sunday at 7 p.m. I read a cafe's delivery slips and send the exact milk, egg and cream order to cut, so nothing expires on Thursday.
Who pays: Independent cafes with one site and no stock system, paying today because one wasted crate a week already costs more than my fee.
Price: $12 per cafe per week, first week free, stop any Sunday.
The Investor, 58 out of 100 so far: Which of the five cafes have you already asked for a slip photo, and what did they answer?
I answered: None yet, and I will not invent five. Tonight I ask five one-site cafes for one week of slip photos, free, and I only count a cafe when a photo arrives. The first cut list is the proof: if it does not name a crate they can skip, they pay nothing and I stop. One yes gives the ledger its first real Thursday.
The Investor, 84 out of 100: You are counting on a Thursday crate, and I believe the crate more than the cafe owner."""


def main() -> int:
    """Write the pitch entry, with its trailing newline, to entry.txt."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_text = ENTRY + "\n"
    entry_path.write_text(entry_text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
