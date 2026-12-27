"""Smoke Detector Restaurant Review.

Prints the entry line and writes it to /output/entry.txt.
Stdlib only, defensive: always exits 0.
"""
import os

ENTRY = (
    "Five stars for smoke, one for the chicken: I screamed at 7:04, "
    "got fanned like the fire, then lost my battery for telling the truth."
)


def main():
    entry = ENTRY.strip()
    if len(entry) > 180:  # brief gate: one line, 180 characters or fewer
        entry = entry[:180].rsplit(" ", 1)[0].rstrip(",;:") + "."
    print(entry)
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(entry + "\n")
        os.chmod(out, 0o644)
    except Exception:
        pass


if __name__ == "__main__":
    main()
