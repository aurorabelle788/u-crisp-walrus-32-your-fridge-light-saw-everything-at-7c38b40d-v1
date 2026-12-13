import os

LINE = (
    "3 a.m. and I'm on again: you eating your sister's tiramisu with a soup spoon, "
    "mumbling 'just leveling it,' blaming Dad at breakfast—he's lactose-intolerant."
)


def main():
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
