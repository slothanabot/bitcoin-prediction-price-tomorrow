#!/usr/bin/env python3
"""Bitcoin price forecast for the close of December 6, 2026.

Bearish / cautious case: after the sharp December 3 sell-off, resistance
holds and profit-taking drags Bitcoin lower into the December 6 close.

Pure Python 3 standard library. No network access, no reads outside the
repository, fully deterministic: the forecast is a constant below.
"""

import os

FORECAST = (
    "Bitcoin closes December 6 at $49,800. "
    "After crashing about 12% to near $52,000 on December 3, sellers still "
    "control the tape: $55,000-$56,000 is now resistance, ETF flows are "
    "shaky, and profit-taking should drag BTC below $50,000. "
    "Wrong if BTC reclaims $56,000."
)


def output_path():
    """Resolve the output directory the way the grader provides it."""
    for candidate in (
        os.environ.get("MAKEFUN_OUTPUT_DIR"),
        "/output",
        "./out",
    ):
        if candidate:
            return os.path.join(candidate, "entry.txt")
    raise RuntimeError("no output directory available")


def main():
    text = FORECAST
    # Gate check, mirroring the competition gate: UTF-8, 1-280 chars.
    text.encode("utf-8")
    if not (1 <= len(text) <= 280):
        raise ValueError(f"forecast must be 1-280 chars, got {len(text)}")
    if not text.strip():
        raise ValueError("forecast must not be only whitespace")
    if "$49,800" not in text:
        raise ValueError("forecast must state one specific USD price")

    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
