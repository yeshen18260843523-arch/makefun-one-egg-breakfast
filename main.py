"""One egg, upgraded by a single knob turned all the way up: brown butter.

The whole trick fits in one pan and one sentence. This script keeps that
sentence honest (one line, under the contest ceiling) and drops it where
the grader expects to find it.
"""

from pathlib import Path

# The entry itself: one add-in, nothing else invited to the plate.
BROWN_BUTTER_LINE = (
    "Sizzle your one egg in brown butter until its edges turn lacy-crisp "
    "and the yolk stays molten, then spoon the nutty foam over top for "
    "instant steakhouse luxury."
)

CEILING = 180  # characters, exclusive
DROP_ZONE = Path("/output/entry.txt")


def sanity_check(line: str) -> str:
    """Refuse anything that would quietly break the contest rules."""
    if not line.strip():
        raise ValueError("an empty plate wins nothing")
    if "\n" in line or "\r" in line:
        raise ValueError("one egg, one line — no line breaks allowed")
    if len(line) >= CEILING:
        raise ValueError(f"too long: {len(line)} chars, ceiling is {CEILING}")
    if line != line.strip():
        raise ValueError("no stray whitespace padding the sentence")
    if not line.endswith("."):
        raise ValueError("the upgrade deserves a proper full stop")
    return line


def serve(line: str, destination: Path = DROP_ZONE) -> Path:
    """Write the checked line to the output file, creating dirs as needed."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line + "\n", encoding="utf-8")
    return destination


def main() -> None:
    line = sanity_check(BROWN_BUTTER_LINE)
    serve(line)
    print(line)
    print(f"[{len(line)} characters]")


if __name__ == "__main__":
    main()
