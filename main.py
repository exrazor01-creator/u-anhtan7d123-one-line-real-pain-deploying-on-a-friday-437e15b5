#!/usr/bin/env python3
"""One Line, Real Pain: Deploying on a Friday (<=140 characters).

Gate: /output/entry.txt, UTF-8, 1-140 characters, not only whitespace.
No setup, no explanation: Friday deploy equals a weekend booked into
the incident channel. Every engineer has lived exactly that calendar
invite.
"""
import os

TEXT = "Deploying on a Friday is just scheduling your weekend in the incident channel."
LIMIT = 140


def validate(text):
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, gate is {LIMIT}")
    if "\n" in text:
        raise ValueError("entry must be a single line")


def main():
    validate(TEXT)
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    with open(out, encoding="utf-8") as fh:
        if fh.read() != TEXT:
            raise RuntimeError("read-back mismatch")
    print(f"{len(TEXT)} chars: {TEXT}")


if __name__ == "__main__":
    main()
