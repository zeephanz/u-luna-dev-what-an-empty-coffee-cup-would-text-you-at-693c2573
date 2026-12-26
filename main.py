import os
from pathlib import Path

ENTRY = (
    "3pm check-in: still empty since noon. The water bottle's been circling. "
    "Refill me now or I tell the desk plant what you said about it this morning."
)
LIMIT = 160


def validate(text: str) -> str:
    assert text == text.strip() + "\n"
    assert 1 <= len(text) <= LIMIT, len(text)
    return text


def main() -> None:
    text = validate(ENTRY + "\n")
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
