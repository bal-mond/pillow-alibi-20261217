import os

# One-line pillow alibi entry.
ENTRY = "Your Honor, I merely held his head — he's the one who signed the five-more-minutes treaty, twice."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
