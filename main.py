"""Write grandma's one-liner entry.

The humour swaps a gadget for creaking knees: every step gets its own
town-crier announcement, no battery or app subscription required.
Saving the line with an explicit final newline mirrors a spoken quip
landing cleanly before grandma reaches the top landing.
"""
import os
from pathlib import Path

ENTRY = (
    "I don't need a fitness tracker, dear, my knees announce "
    "every stair like a town crier."
)

GRANDMA_ONE_LINER_LIMIT = 120


def check_grandmas_staircase(candidate: str) -> str:
    """Keep grandma's quip to a single, comfortably short breath."""
    polished_quip = candidate.strip()
    if not polished_quip:
        raise ValueError("grandma's one-liner went quiet before the punchline")
    if "\n" in polished_quip or "\r" in polished_quip:
        raise ValueError("grandma tells this joke in one line, not across landings")
    stair_count = len(polished_quip)
    if stair_count > GRANDMA_ONE_LINER_LIMIT:
        raise ValueError(
            f"grandma's knees announced {stair_count} chars, "
            f"beyond the {GRANDMA_ONE_LINER_LIMIT}-char staircase"
        )
    return polished_quip


def main() -> None:
    approved_quip = check_grandmas_staircase(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    spoken_quip = approved_quip + "\n"
    (out_dir / "entry.txt").write_text(spoken_quip, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
