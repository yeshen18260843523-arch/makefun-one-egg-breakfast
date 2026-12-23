"""One egg, one upgrade, zero stacking.

The whole recipe rests on a single jarred addition doing all the
work: fat, heat, crunch and colour from the same spoonful.
"""

from pathlib import Path

THE_ONE_ADDITION = "chili crisp"
LINE_LIMIT = 175


def breakfast_line() -> str:
    """Describe the upgraded egg in a single plain-text line."""
    return (
        f"Fry one egg in {THE_ONE_ADDITION} until the edges lace and "
        "crackle, then eat it straight from the pan while the yolk "
        "is still molten gold."
    )


def plate(line: str) -> None:
    if len(line) > LINE_LIMIT:
        raise ValueError(f"line is {len(line)} characters, over the limit")
    if "\n" in line or "http" in line or "#" in line:
        raise ValueError("plain text only: no newlines, URLs or hashtags")
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    plate(breakfast_line())
