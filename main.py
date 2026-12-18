import os

LINE = "I ghosted you because you only call when it rains, then leave me dripping behind the door \u2014 I'm an umbrella, not a one-night stand with spokes."


def main():
    assert 1 <= len(LINE) <= 280
    assert "\n" not in LINE
    assert LINE == LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
