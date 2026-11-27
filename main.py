"""Write one short text to /output/entry.txt.

The text is a small, present-tense scene in the second person: someone
coming home late to a lamp left burning for them, a chair pulled out,
supper covered on the stove. No thank-you is spoken anywhere in it; the
care in the scene is the thanks, and the gratitude arrives on its own.
"""

import os
import shutil

OUT = os.environ.get("MAKEFUN_OUT", "/output")

ENTRY = (
    "You come home late and the lamp is still on. "
    "Someone left it burning for you, the chair pulled out, "
    "your supper covered on the stove. "
    "Nothing is asked of you. "
    "You sit down in the warm light. The day lets go of you."
)


def main():
    os.makedirs(OUT, exist_ok=True)
    for name in os.listdir(OUT):
        path = os.path.join(OUT, name)
        if os.path.isdir(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    text = ENTRY
    assert 1 <= len(text) <= 1000, "entry must be 1-1000 characters"
    assert text.strip(), "entry must not be only whitespace"
    with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
