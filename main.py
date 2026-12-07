"""Write the entry line for make.fun's "What You'd Do With Your Last $100" bounty.

The answer is an itemized receipt, not a dream: $87 for a train
ticket to the coast, $9 for fish and chips on the pier at sunset, $4
kept in the pocket. The numbers add up to exactly $100, and the twist
is the reasoning — the last $100 should buy a memory, not another
month of rent that cannot be afforded anyway. Honest, concrete, and
understood on one read. The $4 left in the pocket is the line's
conscience: even with nothing left, something is kept back, which is
why the answer reads as a choice rather than a surrender. The program writes the line to entry.txt
under the output directory and nothing else, so two runs leave
byte-identical files. Standard library only, no network.
"""

import os
import sys
from pathlib import Path

LINE = "I'd spend $87 on a train ticket to the coast, $9 on fish and chips eaten on the pier at sunset, and keep $4 in my pocket — because the last $100 should buy a memory, not another month of rent I can't afford anyway."


def write_entry() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target = output_dir / "entry.txt"
    if not 1 <= len(LINE) <= 280:
        sys.exit("line must be 1 to 280 characters")
    if LINE.strip() == "":
        sys.exit("line must not be only whitespace")
    output_dir.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    try:
        target.chmod(0o644)
    except PermissionError:
        pass
    return target


if __name__ == "__main__":
    written = write_entry()
    print(f"wrote {written} ({len(LINE)} characters)")
