from pathlib import Path

# The excuse first: the houseplant left it in a will, and
# eating it was simply respecting final wishes.
LINE = (
    "The houseplant updated its will and left me the cookie. "
    "I was respecting its wishes."
)


def main() -> None:
    if not 1 <= len(LINE) <= 120:
        raise ValueError("line must be 1 to 120 characters")
    if LINE != LINE.strip() or "\n" in LINE or "\t" in LINE:
        raise ValueError("line must be one trimmed line")
    if "updated its will" not in LINE or "cookie" not in LINE:
        raise ValueError("the will is the excuse")
    if not LINE.endswith("respecting its wishes."):
        raise ValueError("punchline stays last")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
