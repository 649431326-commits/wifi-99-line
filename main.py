"""The router's excuse at 99 percent.

One line, router's own voice: deadpan, smug, bureaucratic.
"""

LINE = (
    "Congratulations on 99%; the last percent is a separate service, so I've "
    "disconnected your request pending a review I have no intention of conducting."
)


def validate(line: str) -> str:
    if not line or len(line) > 180:
        raise ValueError("line must be 1-180 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line must have no surrounding whitespace")
    return line


def main() -> None:
    line = validate(LINE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(line)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(line)
    print(line)


if __name__ == "__main__":
    main()
