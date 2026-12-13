"""Write the unsendable one line to a boss to /output/entry.txt."""

import os

LINE = (
    "Please stop booking a 'quick sync' to ask why the work isn't done "
    "in the only half hour I had left to do it \u2014 you're not managing "
    "the deadline, you're mugging it."
)


def main() -> None:
    # Gate guard: UTF-8 text, 1 to 200 characters, not only whitespace.
    assert LINE.strip()
    assert 1 <= len(LINE) + 1 <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
