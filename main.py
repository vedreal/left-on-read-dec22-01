"""Writes one funny line: an excuse for leaving someone on read."""

import os

LINE = (
    "Sorry, I replied in my head so confidently that by the next "
    "morning I was mildly offended you hadn't answered."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 240 characters, one sentence, standalone.
    assert 1 <= len(LINE) <= 240 and LINE.strip() == LINE
    assert "\n" not in LINE and LINE.endswith(".")
    assert "http" not in LINE and "@" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
