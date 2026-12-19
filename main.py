"""Explain-your-job entry for make.fun."""

from pathlib import Path

TEXT = "Grandma, I sell things to strangers on the internet and argue with delivery companies when the boxes take the scenic route."


def run() -> None:
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    run()
