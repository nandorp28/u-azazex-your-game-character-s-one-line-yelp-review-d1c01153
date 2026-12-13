"""Write the knight's one-line Yelp review of his player."""

import os

LINE = (
    "★★☆☆☆ I'm his knight. The kingdom burned while he hunted "
    "feathers 98, 99 and 100; the dragon waited, I held the ladder. "
    "Great view. Terrible employer."
)


def main():
    # Gate guard: one line, 1-199 characters, never write a bad entry.
    assert 1 <= len(LINE) <= 199 and "\n" not in LINE and LINE.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
