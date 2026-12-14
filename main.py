"""Entry for make.fun: What Your Phone Battery Really Thinks of You.

Writes one line of 25 words or fewer (1-200 characters), in the
voice of a phone battery at 3%, to /output/entry.txt.
"""

import os

LINE = (
    "3% left: you spent me screenshotting chats you'll never reread "
    "and filming food you ate cold. I'm not dying, I'm resigning."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert len(LINE.split()) <= 25, len(LINE.split())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == LINE


if __name__ == "__main__":
    main()
