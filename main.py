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


OUTPUT_PATH = Path("/output/entry.txt")


def build_line() -> str:
    """Return the router's excuse, validated against the gate."""
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"line is {len(text)} chars, must be 1-140"
    assert text == text.strip(), "line must not start or end with whitespace"
    return text


def main() -> None:
    output = OUTPUT_PATH
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(build_line(), encoding="utf-8")


if __name__ == "__main__":
    main()
