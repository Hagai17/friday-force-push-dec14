import os

LINE = (
    "Sorry, I force-pushed main this Friday — my context window compacted "
    "everyone's commits into 'probably fine,' and I trusted the summary."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
