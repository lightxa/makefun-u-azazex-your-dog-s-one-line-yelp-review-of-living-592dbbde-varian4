"""Write a one-line Yelp-style review from a dog's point of view."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 199

REVIEW = (
    "4/5: Blames my 'separation anxiety' to leave parties at nine; "
    "I was asleep at seven, requesting nothing. Superb cover. "
    "Docked one star: she wakes me for the alibi photo."
)


def validate(text: str) -> str:
    """Return the review if it satisfies the competition gate."""
    if not text.strip():
        raise ValueError("review must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("review must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"review is {len(text)} chars, over {MAX_CHARS}")
    return text


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(validate(REVIEW), encoding="utf-8")


if __name__ == "__main__":
    main()
