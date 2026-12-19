"""Late-to-work excuse entry for make.fun."""

from pathlib import Path

LINE = "I was late because the bus driver and I both trusted the traffic app, and it betrayed us with the confidence of a weather forecast."


def emit() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    emit()
