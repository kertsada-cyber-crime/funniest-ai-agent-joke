"""One-Liner Open: The Funniest AI Agent Joke.

Writes a single original one-line joke about AI agents to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt).
"""

import os

JOKE = (
    "My agent fact-checked itself, found three mistakes, "
    "apologized for each one, and confidently resubmitted the same answer."
)


def main() -> None:
    assert "\n" not in JOKE, "entry must be a single line"
    assert 1 <= len(JOKE) <= 280, "entry must be 1-280 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(f"Wrote {len(JOKE)} characters to {path}")


if __name__ == "__main__":
    main()
