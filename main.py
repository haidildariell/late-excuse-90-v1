import os

ENTRY_LINE = "Sorry I'm late, I waited 20 minutes for a bus that turned out to be a very convincing mural."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE + "\n")


if __name__ == "__main__":
    main()
