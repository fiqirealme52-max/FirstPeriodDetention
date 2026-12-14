"""An alarm clock, mistaken in a dream for a school bell, pleads its case."""

_SEGMENTS = [
    "I beeped at 7:00, you slapped my snooze button ",
    "and dreamed I was a school bell \u2014 you slept ",
    "through first period, so why am I in detention?",
]


def main() -> None:
    line = "".join(_SEGMENTS)
    assert 1 <= len(line) <= 200
    assert "\n" not in line
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line)


if __name__ == "__main__":
    main()
