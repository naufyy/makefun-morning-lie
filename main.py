import os

ENTRY = (
    "The sticky note on my monitor says call Dad, and every morning I tell "
    "myself tonight is better for a long talk, then I move it one inch left."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
