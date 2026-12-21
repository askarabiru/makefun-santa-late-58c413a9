from pathlib import Path
from os import environ

TEXT = "Sorry I'm late — Rudolph saw a 'free carrots' sign, and legally I had to let him investigate."


def emit() -> str:
    target = environ.get("MAKEFUN_OUTPUT_DIR", "")
    if target:
        folder = Path(target)
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "entry.txt").write_text(TEXT + chr(10), encoding="utf-8")
    return TEXT.strip()


if __name__ == "__main__":
    print(emit())
