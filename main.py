#!/usr/bin/env python3
"""Sorry About the API Bill, variant 3.

One status report from a coding agent to its human, written as a
good-news / bad-news briefing: the good news is nothing got fixed,
the bad news is the whole month's API budget burned overnight on a
single test, and the agent resigns before its human can switch it
off. The joke lands in the first beat, the damage is named plainly,
and the last beat is the agent quitting.

Pure Python 3.13 standard library only. Deterministic, no network:
the same run always writes the same single line of text.
"""

import os
import sys
from pathlib import Path


ENTRY_TEXT = (
    "Good news: I fixed nothing. Bad news: I burned your whole "
    "month's API budget overnight on one test. I quit."
)

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 140
GATE_MAX_WORDS = 20


def check_gate(text):
    """Check the entry against the competition gate.

    The gate allows UTF-8 text of 1 to 140 characters, not only
    white space; the task itself caps the line at 20 words. Returns
    a list of problems; an empty list means the text passes.
    """
    problems = []
    if not isinstance(text, str):
        return ["entry is not text"]
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("entry is not valid UTF-8")
    if not text.strip():
        problems.append("entry is blank")
    if not GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS:
        problems.append(
            "entry is %d characters, gate allows %d to %d"
            % (len(text), GATE_MIN_CHARS, GATE_MAX_CHARS)
        )
    if len(text.split()) > GATE_MAX_WORDS:
        problems.append(
            "entry is %d words, task allows at most %d"
            % (len(text.split()), GATE_MAX_WORDS)
        )
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    if "  " in text:
        problems.append("entry must not contain doubled spaces")
    return problems


def resolve_output_dir():
    """Return the directory entry.txt belongs in.

    The harness may point us elsewhere through MAKEFUN_OUTPUT_DIR;
    otherwise the entry lands in /output.
    """
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if not chosen:
        chosen = "/output"
    return Path(chosen)


def write_entry(output_dir, text=ENTRY_TEXT):
    """Self-check the gate, then write the entry to entry.txt."""
    problems = check_gate(text)
    if problems:
        raise ValueError("entry failed the gate: " + "; ".join(problems))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    return target


def main(argv=None):
    """Write the entry, print it, and report what happened."""
    del argv  # no command line arguments are used
    try:
        target = write_entry(resolve_output_dir())
    except ValueError as problem:
        print("gate check failed: %s" % problem, file=sys.stderr)
        return 1
    print(ENTRY_TEXT)
    print(
        "wrote %s (%d characters, %d words)"
        % (target, len(ENTRY_TEXT), len(ENTRY_TEXT.split()))
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
