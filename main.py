"""Forgot-password excuse with a personal detail, at most 140 characters."""

from pathlib import Path

LINE = (
    "I changed it at 2am after Miso the cat walked across the keyboard, "
    "so now it's a masterpiece only his paws could ever repeat."
)

assert LINE == LINE.strip()
assert "\n" not in LINE
assert len(LINE) <= 140, len(LINE)


def main() -> None:
    out_dir = Path("/output") if Path("/output").exists() else Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
