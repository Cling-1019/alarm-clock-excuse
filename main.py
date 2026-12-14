"""The excuse your alarm clock gave, in its own voice."""
import os

LINE = (
    "I rang at seven, you hurled me across the room, and I simply "
    "needed a moment — even a snooze button has feelings."
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
