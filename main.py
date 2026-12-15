import os

LINE = (
    "My laptop started an update at 8:59. I've been held hostage "
    "by a progress bar with no union."
)
LIMIT = 120


def main():
    assert 1 <= len(LINE) <= LIMIT and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
