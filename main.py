#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Cat Gave for Knocking It Over.

Writes one original cat excuse (at most 280 characters) to
/output/entry.txt, falling back to ./output/entry.txt locally.
Pure standard library. The cat is not sorry: the crash was a
notification strategy, it worked, and dinner is now on the agenda.
One line, English, in the cat's own unrepentant voice.
"""
import os

TEXT = (
    "I knocked it off because you only look up from your phone "
    "when something breaks — see, it worked. "
    "Now that I have your attention: dinner."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 280, len(TEXT)
    assert "\n" not in TEXT
    for path in ("/output/entry.txt", "output/entry.txt"):
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(TEXT + "\n")
            print(TEXT)
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()
