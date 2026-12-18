import os

LINE = "Honey, I joined a biker gang by accident on Facebook. Sweet boys, awful soup — fixing that Sunday. Love, Grandma"
MAX_CHARS = 120


def main() -> None:
    assert LINE and "\n" not in LINE and "\r" not in LINE, "entry must be exactly one line"
    assert len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, limit is {MAX_CHARS}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
