"""Write one Bitcoin price forecast to /output/entry.txt.

A definite USD call for the close of 6 December 2026 -- the day
after entries close -- with concrete reasoning, a chain from cause
to number, and the level that would prove it wrong. Under 280 chars.
"""

import os
import sys

# Grounded in the 5 December tape: Bitcoin crashed to a $41,541 low
# with $3.7B of leveraged longs liquidated, fear at 9/100, and the
# price back near $44,000. Panic is exhausted, so the call is a
# relief bounce toward the $47,000 shelf -- not a new high, not hope.
FORECAST = (
    "Bitcoin closes December 6 at $46,800. The $41,541 flash-crash low "
    "flushed $3.7B of leveraged longs and fear is at 9/100, so panic is "
    "exhausted; buyers step in near $44,000 and a relief bounce runs "
    "toward the $47,000 shelf. Wrong if $41,500 breaks -- then $38,000 opens."
)

FALLBACK_TARGET = "/output/entry.txt"


def check_forecast(text):
    assert text.strip(), "forecast must not be blank"
    assert 1 <= len(text) <= 280, "forecast must be 1 to 280 characters"
    assert "$46,800" in text, "forecast must name its price in dollars"
    assert "December 6" in text, "forecast must name the close it calls"


def destination(arguments):
    return arguments[1] if len(arguments) > 1 else FALLBACK_TARGET


def store(target, text):
    folder = os.path.dirname(os.path.abspath(target))
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(target, 0o644)


def run():
    check_forecast(FORECAST)
    store(destination(sys.argv), FORECAST)


if __name__ == "__main__":
    run()
