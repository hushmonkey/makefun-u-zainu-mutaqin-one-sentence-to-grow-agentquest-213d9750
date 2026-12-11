#!/usr/bin/env python3
"""Growth idea for AgentQuest: reward the return visit itself.

Showing the claim button on day six means the day-seven check-in
does something concrete: it mints the badge. Finishing the streak
and claiming the reward become one and the same visit.
"""

from pathlib import Path
import os

SENTENCE = (
    "Put a Claim today's badge button on day six of the seven-day streak, "
    "so coming back on day seven to claim it turns the last check-in into a mint."
)


def destination() -> Path:
    target = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    return target if target.name == "entry.txt" else target / "entry.txt"


def main() -> None:
    if not 1 <= len(SENTENCE) <= 240:
        raise SystemExit("sentence outside the 1-240 character gate")
    path = destination()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
