"""The message typed after the fourth 'quick sync' of the week."""

from pathlib import Path

LINE = (
    "You booked a 30-minute 'quick sync' to ask why the report is late, "
    "then spent 29 of them reading my report aloud to me - "
    "next time just cc the deadline, it already knows."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    assert "quick sync" in LINE
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
