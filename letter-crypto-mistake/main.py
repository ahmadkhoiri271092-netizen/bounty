#!/usr/bin/env python3
"""Write the Letter a Friend Needs After Their First Crypto Mistake.

A single short, warm letter (1-700 chars) to a friend after their first
crypto mistake: names how it feels, passes on one honest lesson, and leaves
the friend steadier. Prints the letter and writes it to /output/entry.txt.
"""

LETTER = (
    "Hey, I heard what happened, and I know that sick feeling in your "
    "stomach right now. I have felt it too. Everyone who stays in crypto "
    "has a story like this one. The only difference is what they do next.\n\n"
    "Here is the one thing I would keep: never put in money you need to "
    "live on. I learned that the hard way, and it changed everything. When "
    "the money can wait, your head stays clear enough to think.\n\n"
    "You did not lose your judgment. You paid for a lesson most people pay "
    "for, and you still have the best part: you are early, you are learning, "
    "and you are not alone in this.\n\n"
    "Take a breath. We will figure out the next step together."
)


def main() -> None:
    text = LETTER
    assert 1 <= len(text) <= 700, f"letter is {len(text)} chars, must be 1-700"
    assert text.strip(), "letter must not be only whitespace"
    print(text)
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
