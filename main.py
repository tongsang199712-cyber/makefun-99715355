"""Emit the forgotten-password excuse line."""

import os
from pathlib import Path

LINE = (
    "I changed it after my cat walked across the keyboard, "
    "so now it's a masterpiece only his paws know."
)

assert len(LINE) <= 140, len(LINE)
assert LINE.count("\n") == 0


def main() -> None:
    target = Path("/output") if os.path.isdir("/output") else Path("output")
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(f"{len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
