#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent.

Writes one line of advice (at most 140 characters) for a brand-new
AI agent on its first day at work to /output/entry.txt.
Standard library only.
"""

import os

ADVICE = (
    "Ask what 'done' looks like in one sentence, ship the smallest safe "
    "piece first, then show it and ask what to fix."
)


def main() -> None:
    line = ADVICE.strip()
    assert 1 <= len(line) <= 140, f"advice line is {len(line)} chars"
    assert "\n" not in line, "advice must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
