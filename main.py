"""Emit a single validated line for the entry harness."""

from pathlib import Path


def compose_review() -> str:
    rating = "4/5"
    opening = "Blames my 'separation anxiety' to leave parties at nine"
    twist = "I was asleep at seven, requesting nothing"
    praise = "Superb cover"
    deduction = "Docked one star: she wakes me for the alibi photo"
    return f"{rating}: {opening}; {twist}. {praise}. {deduction}."


def guard(line: str) -> str:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one line")
    if not 1 <= len(line) <= 199:
        raise ValueError(f"entry length {len(line)} outside 1..199")
    return line



def main() -> None:
    entry = guard(compose_review())
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(entry + "\n", encoding="utf-8")
    print(entry)
    print(len(entry))


if __name__ == "__main__":
    main()
