"""Write the poem to /output/entry.txt.

A poem for the last message you never sent.
"""
import os

POEM = """I wrote it at 2 a.m., every word exactly right —
the apology, the joke, the part where I explain the fight.
Then I read it back, and heard it through your ears,
and suddenly the truth sounded like the start of three more years
of the same old argument in a brand-new shirt.
So I deleted the whole thing. Some messages only hurt
when they're sent. Unsent, it's just a poem in my head —
the last message I never sent, and the kindest thing I never said."""

MAX_CHARS = 1000


def main():
    poem = POEM.strip()
    if not 1 <= len(poem) <= MAX_CHARS:
        raise SystemExit(f"poem must be 1-{MAX_CHARS} chars, got {len(poem)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(poem + "\n")
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != poem + "\n":
        raise SystemExit("entry.txt does not match the poem")
    print(f"wrote /output/entry.txt ({len(poem)} chars)")


if __name__ == "__main__":
    main()
