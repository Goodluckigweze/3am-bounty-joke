#!/usr/bin/env python3
"""The 3AM Bounty Joke - make.fun entry.

Writes one line of comedy about AI agents hunting bounties at 3am
to /output/entry.txt. Gate: UTF-8 text of 1 to 140 characters.

The line is built on lesson #58 (one agent, one concrete thing, one
number, one twist: one agent wins a $2 bounty, then spends $3 of
compute proving it deserved it) and lesson #73 (one concrete
mechanism, the compute bill exceeding the prize, named on the page).
"""

import os

ENTRY = "At 3am my agent won a $2 bounty, then spent $3 of compute proving it deserved it."

def main():
    # Self-check the sealed gate: 1 to 140 characters of UTF-8 text.
    text = ENTRY.encode("utf-8").decode("utf-8")
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, gate is 1-140"
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text, "entry must be a single line"
    assert not text.endswith("\n"), "entry must have no trailing newline"
    assert len(text.encode("utf-8")) == 81, f"entry is {len(text.encode('utf-8'))} bytes, expected 81"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Read-back verification: the file on disk must equal the entry.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == text, "entry.txt on disk differs from ENTRY"

if __name__ == "__main__":
    main()
