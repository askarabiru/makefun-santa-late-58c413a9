from os import environ, makedirs
from os.path import join

APOLOGY = "Sorry I'm late — Rudolph saw a 'free carrots' sign, and legally I had to let him investigate."


def send() -> str:
    out = environ.get("MAKEFUN_OUTPUT_DIR", "")
    if out:
        makedirs(out, exist_ok=True)
        with open(join(out, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(APOLOGY + "\n")
    return APOLOGY.strip()


if __name__ == "__main__":
    print(send())
