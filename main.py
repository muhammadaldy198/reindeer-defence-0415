from pathlib import Path

# The excuse first: a reindeer cookie, staring, self-defence,
# and no remorse whatsoever.
LINE = (
    "It was shaped like a reindeer and staring at me. I acted "
    "in self-defence, and I'd do it again for the family."
)


def main() -> None:
    if not 1 <= len(LINE) <= 120:
        raise ValueError("line must be 1 to 120 characters")
    if LINE != LINE.strip() or "\n" in LINE or "\t" in LINE:
        raise ValueError("line must be one trimmed line")
    if "reindeer" not in LINE:
        raise ValueError("the reindeer started it")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
