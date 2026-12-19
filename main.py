"""Meeting excuse entry for make.fun."""

from pathlib import Path

ENTRY = "I missed the meeting because my calendar sent the reminder to Past Me, who has a documented history of ignoring urgent messages."


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
