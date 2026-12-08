from os import makedirs

LINE = "I renamed all 4,312 variables to data2 so grep would return exactly one result. It returned 4,312, and the linter reported 'naming: fine.'"


def main():
    makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
