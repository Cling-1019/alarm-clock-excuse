"""The alarm clock's own excuse, in its own voice."""

import os

LINE = (
    "I rang six times, I shook the whole nightstand, and he still chose "
    "the dream where I was a fire truck — at some point, friend, it's not my shift anymore."
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
