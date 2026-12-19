"""Cold brew formula entry for make.fun."""

from pathlib import Path

RECIPE = "100g coarse coffee + 800g cold water (1:8), stir, steep 16h at room temp, filter, dilute 1:1 with water or milk; secret: never squeeze the grounds."


def produce() -> None:
    file_path = Path("/output/entry.txt")
    file_path.parent.mkdir(parents=True, exist_ok=True)
    file_path.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    produce()
