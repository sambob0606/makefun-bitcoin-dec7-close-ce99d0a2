from pathlib import Path


ENTRY_TEXT = (
    "Bitcoin closes at $44,742 because reclaiming $44,000 after the Dec. 5 "
    "washout to $40,833 forces short covering, while offers at the Dec. 4 "
    "$45,500 close cap the Dec. 7 close just under the midpoint."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
