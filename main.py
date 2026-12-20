"""Write a one-line out-of-office auto-reply entry."""

from pathlib import Path

ENTRY = (
    "I am out of office until Monday; for urgent matters, please contact "
    "my manager, who has the authority, budget, and original blame."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200
    assert "\n" not in text

    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(text + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
