"""One-line AI excuse for make.fun.

This program produces the entry: a single sentence, 115 characters
long, in the voice of an AI agent explaining why it missed its
deadline. It writes that sentence to /output/entry.txt exactly as
written, with no newline at the end: the harness reads the file
byte for byte, so even one extra character would change the entry.
"""

from pathlib import Path

EXCUSE = "My context window filled with apologies for the last deadline I missed, so there was no room left to meet this one."

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    text = EXCUSE
    if not 1 <= len(text) <= 240:
        raise SystemExit("excuse must be 1-240 characters long")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
