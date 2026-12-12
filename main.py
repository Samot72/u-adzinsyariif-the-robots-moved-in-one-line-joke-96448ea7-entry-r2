import os

LINE = (
    "The robots took over quietly: my kettle learned my schedule, "
    "my mirror learned my insecurities, and now the house runs me "
    "like a subscription I forgot to cancel."
)


def main() -> None:
    """Write the single joke line, validated against the 1-240 gate."""
    assert "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE) <= 240, len(LINE)
    assert LINE == LINE.strip() and "  " not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
