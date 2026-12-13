#!/usr/bin/env python3
"""One-line Wi-Fi excuse entry: writes the line to /output/entry.txt."""

from pathlib import Path

LINE = (
    "At 11:47 Maya's microwave reheated soup on channel 6, 23 devices "
    "screamed my name, so I blinked both lights and played dead behind the printer. "
    "The soup survived."
)


def main() -> None:
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
