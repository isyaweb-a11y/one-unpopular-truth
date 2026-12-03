"""One Sentence, One Unpopular Truth — entry writer."""

LINE = (
    "Nobody is too busy to reply; they just ranked your message "
    "below everything else they did today."
)


def main() -> None:
    import os

    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.count(".") == 1, "exactly one sentence"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
