"""The Excuse You Blurt Out After Wiping Production.

Writes the single line a developer blurts out in the first second
after deleting the production database to /output/entry.txt.

Gate (per the kit brief): UTF-8 text of 1 to 140 characters, not only
white space, a single line. On top of the kit gate, the entry must be
one complete sentence with no wasted words, and must carry both halves
of the joke: the panicked reassurance, and the twist that undoes it.
"""

import os

LINE = (
    "Don't worry \u2014 the replica is fine, it's faithfully replicating "
    "the empty database as we speak."
)


def main() -> None:
    text = LINE
    # Gate: 1 to 140 characters, not only white space.
    assert 1 <= len(text) <= 140, f"length {len(text)} outside 1-140"
    assert text.strip(), "entry is only white space"
    # Gate: one clean line.
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text == text.strip(), "entry must not have leading/trailing space"
    # Gate: a complete sentence, with no wasted words.
    assert text.endswith("."), "entry must end with a period"
    assert "  " not in text, "entry must not contain double spaces"
    # Gate: the line must carry both halves of the joke — the panicked
    # reassurance that the replica is fine, and the twist that the
    # replica is faithfully copying the emptiness. If either half is
    # edited away, the line loses the joke, so the gate refuses it.
    assert text.startswith("Don't worry"), "entry must open as a blurted reassurance"
    assert "replica is fine" in text, "entry must reassure about the replica"
    assert "faithfully" in text, "entry must turn on the replica doing its job"
    assert "empty database" in text, "entry must name what was wiped"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Round-trip: what was written is exactly the gated line.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == text, "written entry differs from the gated line"


if __name__ == "__main__":
    main()
