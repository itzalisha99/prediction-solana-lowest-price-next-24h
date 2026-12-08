#!/usr/bin/env python3
"""SOL lowest-price call for the next 24 hours.

Writes one line to /output/entry.txt: a single predicted lowest SOL price
in USD for the next 24 hours, followed by a short reason.

The call was made from a fresh live check on 2026-12-08 (~15:12 UTC):
  - SOL ~$59.01 (Coinbase spot), down 3.77% in 24h; 24h low $58.64,
    24h high $61.40.
  - 7-day slide: $72.41 -> $59.07 (-18.4%); the week's low was $56.57
    (Dec 6-7 crash), then a bounce to $61.15 that is now rolling over.
  - BTC ~$46,821, only -0.74% in 24h: SOL is falling on its own
    weakness, not on a broad market drop, so BTC offers no cover.

Read: SOL bounced to $61 and is fading again while still 18% down on
the week. The next leg down breaks the $56.57 weekly low and sweeps
to $55.60 before buyers step in.

The program runs offline in the grader sandbox: the call is fixed in
the source, so the output is byte-identical on every run.
"""

import os

ENTRY = (
    "SOL lowest $55.60 \u2014 breaks the $56.57 weekly low as the -18% "
    "weekly slide rolls over from its $61 bounce, with BTC flat "
    "offering no cover."
)

MAX_CHARS = 180


def validate(text):
    """Check the entry against the gate: 1-180 chars, not only whitespace."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the 180-char gate" % len(text))
    return text


def verify_output(path, expected):
    """Re-read what was written and confirm it is byte-identical to the
    validated entry and a single line, so a bad write can never pass
    silently."""
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != expected:
        raise ValueError("written entry differs from the validated entry")
    if "\n" in written or "\r" in written:
        raise ValueError("entry must be a single line")
    print("verified: %d chars, single line" % len(written))


def main():
    entry = validate(ENTRY)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry)
    verify_output(path, entry)
    print(entry)


if __name__ == "__main__":
    main()
