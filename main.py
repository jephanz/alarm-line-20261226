#!/usr/bin/env python3
"""Write one desperate bargaining line for a screaming alarm clock."""

import os

LINE = (
    "Okay, deal: you give me nine more minutes, I won't throw you "
    "across the room, and we both pretend 6:30 was a suggestion."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 160, f"line must be 1-160 chars, got {len(text)}"
    assert "\n" not in text, "line must be a single line"

    candidates = ["/output/entry.txt", os.path.join(os.getcwd(), "entry.txt")]
    last_error = None
    for path in candidates:
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text + "\n")
            return
        except OSError as error:
            last_error = error
    raise SystemExit(f"could not write entry.txt: {last_error}")


if __name__ == "__main__":
    main()
