"""The draft that stayed in the thread, unsent."""

from pathlib import Path

# Built from the three beats that kept repeating that month: the typing,
# the deleting, and the reason neither of them would have stopped it.
BEATS = (
    "i typed 'are you awake' at 2:14 every night for a month",
    "and deleted it because i knew you'd say yes",
    "and i'd already have my keys in my hand",
)

DRAFT = " ".join(BEATS) + "."


def check(text: str) -> str:
    """Refuse anything that is not exactly one short, sendable line."""
    assert text, "empty draft"
    assert 1 <= len(text) <= 240, f"over the limit: {len(text)} chars"
    assert text == " ".join(text.split()), "one clean line, no stray spacing"
    terminals = [char for char in text if char in ".!?"]
    assert terminals == ["."], f"expected one sentence, found {terminals!r}"
    assert text.endswith("."), "the sentence must close itself"
    return text


def deliver(text: str) -> None:
    print(text)
    output_dir = Path("/output")
    if output_dir.is_dir():
        (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    deliver(check(DRAFT))
