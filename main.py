#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins -- entry.

The bounty wants one line, at most 160 characters,
roasting overhyped AI agents. The judge brief asks
for a punch that lands on a first read through one
sharp turn of thought, a fresh angle that sidesteps
the stock bits about chatbots hallucinating,
apologising or stealing jobs, every word earning
its place in a single sentence, and a tone that
stays playful about the hype itself without ever
swinging at a named real person or company.

This program writes its line to /output/entry.txt,
the path the program/v1 harness reads, after
auditing it: a single non-empty line, a single
sentence, inside the 160-character cap. The line
is a fixed literal, so every run writes identical
bytes. Standard library only, no network, and the
local fallback path resolves from this file's own
directory, never from the working directory.
"""

import os
from pathlib import Path

# First draft: reach for the autocomplete comparison.
# It aims at the hype, but it walks straight into
# the stock territory the brief warns about -- the
# "as an AI" apology bit is one of the three jokes
# every reader has already heard a hundred times,
# and "the same trick" shrugs instead of turning.
#
# Revision: roast the rebranding, not the model.
# What the hype actually sells as autonomy is, in
# most shipped agents, a scheduled job with better
# marketing: it wakes on a timer, does its loop,
# and sleeps again -- exactly what a cron job has
# done since 1975. The turn is the last clause,
# where the humble schedule gets promoted to a
# "strategy", which is the whole hype cycle in one
# word swap. Playful, aimed at the pitch rather
# than at any named person or company, and it
# sidesteps hallucinations, apologies and job
# theft entirely.
LINE = (
    "Today's AI agent is a cron job with a publicist: "
    "it still fires on a schedule, it just calls the "
    "schedule a strategy."
)

MAX_CHARS = 160


def output_path() -> Path:
    """Return where the judged text must be written.

    Under the harness, /output is mounted and writable.
    Run by hand there is no such mount, so the text goes
    to an output folder beside this script instead.
    """
    harness_dir = Path("/output")
    if harness_dir.is_dir() and os.access(harness_dir, os.W_OK):
        return harness_dir / "entry.txt"
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def check_line(text: str) -> None:
    """Refuse any text the gate or the brief would refuse."""
    if not text.strip():
        raise SystemExit("entry text is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry text must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"entry text is {len(text)} chars, cap is {MAX_CHARS}"
        )
    # A single sentence: the brief counts a second
    # sentence as a wind-up that needs another line
    # to pay off, so terminal punctuation may only
    # appear at the very end.
    for mark in (". ", "! ", "? "):
        if mark in text:
            raise SystemExit(
                "entry text must be a single sentence"
            )


def main() -> None:
    check_line(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"({len(LINE)} chars -> {path})")


if __name__ == "__main__":
    main()
