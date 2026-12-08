"""The Office One-Liner Open — entry 1.

Writes one short joke about office life to /output/entry.txt.
The line was picked by a pairwise gate against the judge brief:
squarely about office life, twist the setup earns, fresh angle,
tight, and voiced like something overheard in a break room.
"""

import os

JOKE = (
    "The office plant died the week we came back from remote work. "
    "Even it couldn't handle the commute."
)


def validate(text: str) -> str:
    """Enforce the sealed scorer's gate: UTF-8 text, 1-280 chars, not blank."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry must not be only white space")
    if len(stripped) > 280:
        raise ValueError(f"entry must be 1-280 chars, got {len(stripped)}")
    return stripped


def main() -> None:
    text = validate(JOKE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    with open("/output/entry.txt", encoding="utf-8") as f:
        print("entry.txt:", f.read().strip())
    print(f"Wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
