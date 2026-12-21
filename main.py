"""Write one grandpa-style text message to /output/entry.txt."""

import os

LINE = (
    "Grandma says soup is ready. I'm typing this in the kitchen. "
    "She can see me typing. She says tell them soup is ready. - Grandpa"
)


def main() -> None:
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
