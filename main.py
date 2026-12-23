import os

ENTRY = (
    "I stopped between 6 and 7 because management taped OUT OF ORDER "
    "crooked on my doors at 8:03, and I won't make liars of them in "
    "front of the tenants."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
