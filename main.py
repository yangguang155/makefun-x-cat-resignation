"""make.fun entry: "The Cat's One-Line Resignation Letter".

The cat files its notice like an employee with a perfect attendance
record: 214 consecutive 6:04 a.m. performances, every one of them to
an empty bowl. Then the formal memo turns: its final salmon is to be
forwarded to the neighbor, who calls it Chairman. The laugh is the
deadpan reveal that the cat has already been poached -- next door it
is not staff, it is management. That is why it won both blind rounds:
a real counter-note resignation first, a surprising final-word sting,
the universally felt empty-bowl grievance, and a fresh angle with no
stock nap, box or table-knocking joke.
"""

import os

ENTRY = (
    "Dear Management, after 214 consecutive 6:04 a.m. performances "
    "to an empty bowl, I resign; forward my final salmon to the "
    "neighbor, who calls me Chairman."
)


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 200, f"entry must be 1-200 characters, got {len(ENTRY)}"
    words = len(ENTRY.split())
    assert words <= 25, f"entry must be at most 25 words, got {words}"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    print(ENTRY)


if __name__ == "__main__":
    main()
