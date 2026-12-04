from pathlib import Path

ENTRY = '$54,900. I expect an oversold bounce after the flush toward $50,700, with short covering lifting price while $52,884 support holds; below $51,000, the call is wrong.'


def main() -> None:
    """Write the entry text to the output file."""
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
