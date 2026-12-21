import os

TEXT = "Sorry I'm late — Rudolph saw a 'free carrots' sign, and legally I had to let him investigate."


def main() -> None:
    print(TEXT)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or ("/output" if os.path.isdir("/output") else "")
    if output_dir:
        try:
            os.makedirs(output_dir, exist_ok=True)
            with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(TEXT + "\n")
        except OSError:
            pass


if __name__ == "__main__":
    main()
