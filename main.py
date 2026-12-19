"""Smart fridge entry for make.fun."""

from pathlib import Path

MESSAGE = "Fourth visit, 2:07 a.m.: the leftovers have not changed, but I admire your commitment to checking if they have."


def write_entry() -> None:
    path = Path("/output/entry.txt")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(MESSAGE, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
