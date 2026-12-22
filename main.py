import os

ENTRY = "You found me in the dark by ear; I found you by heart—literally, it's beating right there."


def main() -> None:
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
