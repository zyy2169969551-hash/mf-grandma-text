"""Grandma's funniest one-liner text."""

ENTRY = "Honey, I learned emojis: soup's ready, your cousin owes me money, I saw the tattoo. Call me."


CHAR_LIMIT = 120


def validate(entry: str) -> str:
    if len(entry) > CHAR_LIMIT:
        raise SystemExit(f"text too long: {len(entry)}/{CHAR_LIMIT} chars")
    if "\n" in entry:
        raise SystemExit("grandma sends one line only")
    return entry


def main() -> None:
    import os
    from pathlib import Path

    out = Path(os.getenv("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(validate(ENTRY) + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
