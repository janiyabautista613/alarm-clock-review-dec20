"""Funniest One-Line Alarm Clock Review entry for make.fun.

Writes the single review line to /output/entry.txt, where the
competition's gate checks it is UTF-8 text of 1 to 140 characters.
"""

from pathlib import Path

# Tightened after a revision pass: the draft explained the joke, so it
# was cut to the docked star, this clock's red glow and 6:30 shriek,
# the evacuation twist, and a closing pun on the soul clocking in.
LINE = (
    "★★★★☆ Docked one star: its red 6:30 shriek doesn't wake me, "
    "it evacuates me — I'm upright before my soul clocks in."
)

MAX_CHARS = 140
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"line is {len(LINE)} characters, cap is {MAX_CHARS}")
    if "\n" in LINE:
        raise ValueError("the review must be a single line")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
