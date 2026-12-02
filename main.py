"""Write the make.fun slogan to /output/entry.txt.

Pure stdlib, deterministic, no network or randomness. The output is a single
UTF-8 line of 1-140 characters, written without a trailing newline.
"""
import os

SLOGAN = "Make fun of the competition."


def main() -> None:
    assert "\n" not in SLOGAN and "\r" not in SLOGAN
    assert SLOGAN.strip()
    assert 1 <= len(SLOGAN) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(SLOGAN)


if __name__ == "__main__":
    main()
