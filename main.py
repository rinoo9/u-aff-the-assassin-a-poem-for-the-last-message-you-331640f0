"""Write the poem to /output/entry.txt.

A poem for the last message you never sent.
"""
import os

POEM = """Drafts folder, one entry, no subject line:
three words I typed on the last train home —
I forgive you — then watched the signal die
between stations, and let the tunnel decide.
Funny: the train arrived. The message didn't.
Some words are doors; this one was a wall
I chose not to build. The unsent stayed unsent,
and the silence, for once, said it well."""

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
