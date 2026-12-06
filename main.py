"""Write the competition entry: one original one-liner about AI agents.

Deterministic: no randomness, no time, no network, no reads outside the repo.
The entry is a single line, well under 280 characters.
"""

import os

JOKE = "I asked my agent to summarize a five-minute meeting, and it gave me a ten-minute summary."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
