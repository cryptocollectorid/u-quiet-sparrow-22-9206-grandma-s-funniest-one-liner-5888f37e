"""Write grandma's one-liner entry."""
import os
from pathlib import Path

ENTRY = (
    "I don't need a fitness tracker, dear, my knees announce "
    "every stair like a town crier."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
