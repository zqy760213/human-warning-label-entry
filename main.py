"""Emit one plain-text warning label, without external dependencies."""

LABEL = (
    "WARNING: Can survive without food for days, but will open the fridge "
    "six times in ten minutes to check for updates."
)
MAX_WORDS = 25


def main() -> None:
    if len(LABEL.splitlines()) != 1 or len(LABEL.split()) > MAX_WORDS:
        raise ValueError("Expected one warning label of no more than 25 words")
    print(LABEL)


if __name__ == "__main__":
    main()
