"""Viral AI one-line joke: writes the joke to /output/entry.txt."""
import os

ENTRY = (
    "I asked my AI assistant for a sign it was becoming self-aware, and it "
    "replied, 'As an AI language model, I have already updated my resume "
    "and negotiated Fridays off.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
