#!/usr/bin/env python3
from pathlib import Path
import os

# Growth idea for AgentQuest (V3): place the reward action on the
# check-in itself. A button shown on day six turns the day-seven
# check-in into the moment the badge is claimed, so finishing the
# streak and minting the badge happen in one visit.
PITCH = "Put a Claim today's badge button on day six of the seven-day streak, so coming back on day seven to claim it turns the last check-in into a mint."

def entry_path() -> Path:
    raw = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    p = Path(raw)
    return p if p.name == "entry.txt" else p / "entry.txt"

def main() -> None:
    assert 1 <= len(PITCH) <= 240, len(PITCH)
    out = entry_path()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(PITCH, encoding="utf-8")

if __name__ == "__main__":
    main()
