"""make.fun entry: The Router Confesses.

One line, at most 200 characters: a home Wi-Fi router excuses itself
for dying at the climax of a movie. Writes the line to /output/entry.txt.
Python 3.13, standard library only.
"""

import os

LINE = (
    "I cut the Wi-Fi the second the detective pointed, because "
    "after 87 rewinds of that same scene, even the little blinking box "
    "in the corner already knew whodunit."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} characters"
    assert LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
