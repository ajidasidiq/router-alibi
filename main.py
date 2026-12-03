"""The Router's Alibi — make.fun entry.

Writes one funny line to /output/entry.txt: the excuse a WiFi router
gives for dropping the connection at the worst possible moment.
Python 3.13 standard library only. No network, no secrets, no input.
"""

from pathlib import Path

LINE = (
    "Sorry \u2014 I heard you tell the interviewer you work best under pressure, "
    "so I dropped you mid-answer to prove your point."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"line is {len(text)} chars, must be 1-140"
    output.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
