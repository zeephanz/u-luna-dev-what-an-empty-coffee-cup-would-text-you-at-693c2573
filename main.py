import os

LINE = (
    "u up? \u2014 your mug, empty since noon, currently a pen holder with "
    "abandonment issues. It's 3pm: refill me or I tell everyone you talk to me."
)


OUTPUT_PATH = "/output/entry.txt"


def render() -> str:
    """Return the entry line exactly as written to the output file."""
    return LINE + "\n"


def write_entry(path: str = OUTPUT_PATH) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(render())


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
