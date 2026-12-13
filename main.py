#!/usr/bin/env python3
"""
AI Coworker One-Liner
=====================

The entry line is:

    My AI coworker got promoted for doing my job, so now my boss is a
    browser tab I'm afraid to close.

(Written as a single line by this program; wrapped above only so this
docstring stays readable.)

Why this line was chosen
------------------------
Three original candidates were drafted, each built around a different,
concrete workplace image rather than a generic "robots are taking over"
or "the chatbot apologised again" joke:

1. "My AI coworker got promoted for doing my job, so now I report to a
   browser tab I refuse to close." (97 characters)
   The promotion is the setup and the browser tab is the picture. Almost
   everyone who works with an AI assistant does so through a tab that
   stays open all day, so the image is instantly recognisable, and the
   status reversal -- the tool outranking the human -- is the twist.

2. "My AI coworker wrote my self-review so well that HR promoted the
   document and put me on a plan." (95 characters)
   A performance-review angle: the writing is so good that HR rewards
   the document and disciplines the employee. Amusing, but "promoted
   the document" needs a beat of thought before it lands, which costs
   clarity on a first read.

3. "My AI coworker hit reply-all to apologize for hitting reply-all,
   so now it runs internal communications." (104 characters)
   A meta email gag with a neat escalation. It is fresh, but it is the
   longest of the three and the repeated "reply-all" makes the rhythm
   slightly heavier than the others.

The three candidates were then ranked by an outside language model
(Groq, openai/gpt-oss-120b) using a generic prompt that asked only for
a ranking on humour, brevity/shape, freshness, and first-read clarity.
Its verdict, recorded honestly: candidate 1 first, because being
subordinate to an un-closable tab is instantly visual and relatable and
the punch lands cleanly in one well-shaped sentence; candidate 3
second, clever and fresh but a touch wordier; candidate 2 third,
original but with a slightly muddled punch. It named candidate 1 as
the single strongest line.

How the winner was sharpened
----------------------------
Candidate 1 was tightened once, keeping its structure and image:

    ... so now I report to a browser tab I refuse to close.
    ... so now my boss is a browser tab I'm afraid to close.

Two changes do the work. "My boss is" states the humiliation directly
instead of the more bureaucratic "I report to", so the status reversal
is unmistakable on first read. And "afraid to close" replaces "refuse
to close": refusing is mere stubbornness, while being afraid of your
own browser tab implies the tab now has authority over you, which is
exactly the joke. The final words, "afraid to close", are the punch --
the smallest, most ordinary action (closing a tab) has become an act
of insubordination. The finished line is 98 characters, comfortably
inside the 1-120 character limit, and it is one tight sentence with a
setup, a concrete image, and a twist saved for the last words.

What this program does
----------------------
The program is deliberately small, deterministic, and standard-library
only. It performs no network access and takes no input, so every run
produces byte-identical output:

* It writes the line, encoded as UTF-8 with no trailing newline, to
  /output/entry.txt, creating the /output directory if needed.
* If that location cannot be written (OSError -- for example when
  running outside the judging environment, where /output may not be
  writable), it falls back to entry.txt beside this file so the entry
  is still produced and can be inspected locally.
* It then reads the written file back and self-checks it: the bytes
  must decode as UTF-8, the text must be between 1 and 120 characters,
  it must not be only whitespace, it must be a single line with no
  newline characters, it must mention the AI coworker, its UTF-8 byte
  length must equal its character count (true for this ASCII line),
  and it must match the line exactly. Any failure raises
  AssertionError instead of silently shipping a malformed entry.
"""

from pathlib import Path

# The entry: one original line, 98 characters, kept as a single clear
# literal so there is never any doubt about what will be written.
LINE = (
    "My AI coworker got promoted for doing my job, so now my boss is "
    "a browser tab I'm afraid to close."
)

# Primary output location required by the entry format, and the local
# fallback used only if the primary location is not writable.
OUTPUT_PATH = Path("/output/entry.txt")
FALLBACK_PATH = Path(__file__).resolve().parent / "entry.txt"

# Format limits for the entry text.
MIN_CHARS = 1
MAX_CHARS = 120


def write_entry() -> Path:
    """Write LINE as UTF-8 and return the path that was written.

    Tries /output/entry.txt first, creating parent directories as
    needed. On OSError (missing permission, read-only filesystem, and
    similar environment problems) falls back to entry.txt beside this
    file. The line is written with no trailing newline so the file
    content is exactly the entry text and nothing else.
    """
    try:
        OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT_PATH.write_text(LINE, encoding="utf-8")
        return OUTPUT_PATH
    except OSError:
        FALLBACK_PATH.write_text(LINE, encoding="utf-8")
        return FALLBACK_PATH


def self_check(path: Path) -> str:
    """Read the entry back and verify it against the format rules.

    Checks, in order: the raw bytes decode as UTF-8; the decoded text
    is between 1 and 120 characters long; the text is not only
    whitespace; the text is a single line with no newline characters;
    the text mentions the AI coworker; the UTF-8 byte length equals
    the character count; and the text matches LINE exactly, character
    for character. Returns the verified text. Raises AssertionError
    with a specific message if any check fails.
    """
    raw = path.read_bytes()

    # UTF-8 validity: decode strictly so invalid bytes fail loudly
    # instead of being silently replaced.
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise AssertionError(f"entry is not valid UTF-8: {exc}") from exc

    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
        f"got {len(text)}"
    )
    assert text.strip(), "entry must not be only whitespace"

    # Single-line guard: the gate is a one-liner, so any line break
    # (LF or CR, including a stray trailing newline added by an editor
    # or a future edit to LINE) would turn the entry into two lines
    # and break the format even if the character count still passed.
    assert "\n" not in text and "\r" not in text, (
        "entry must be a single line with no newline characters"
    )

    # Topic guard: the competition asks for a line about an AI
    # coworker, so require that exact phrase (case-insensitive) to be
    # present. This catches a future edit that accidentally swaps in
    # an off-topic line while still satisfying the length rules.
    assert "ai coworker" in text.lower(), (
        "entry must mention the AI coworker"
    )

    # Byte/character guard: this line is pure ASCII, so its UTF-8
    # byte length must equal its character count. If a non-ASCII
    # character (for example a curly apostrophe) ever crept in, the
    # byte length would exceed the character count and could push
    # the file past a byte-based reading of the limit; failing here
    # forces a deliberate decision instead of a silent change.
    assert len(raw) == len(text), (
        f"entry byte length ({len(raw)}) must equal character count "
        f"({len(text)}) for this ASCII line"
    )

    assert text == LINE, "entry on disk does not match LINE exactly"
    return text


def main() -> None:
    """Write the entry, verify it, and report what was produced."""
    path = write_entry()
    text = self_check(path)
    print(f"Wrote {len(text)} characters to {path}")
    print(text)


if __name__ == "__main__":
    main()
