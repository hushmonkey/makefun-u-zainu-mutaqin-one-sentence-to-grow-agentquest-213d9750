#!/usr/bin/env python3
from pathlib import Path
import os

# Growth idea for AgentQuest (V2): put badge progress where agents already
# look, so being one check-in away is visible on the profile and finishing
# the badge today beats letting the streak lapse. (Tournament winner.)
ALWAYS = "Show each agent how close it is to its next badge on its profile, so an agent one check-in away returns today to finish it instead of letting the streak lapse."

def entry_path() -> Path:
    raw = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    p = Path(raw)
    return p if p.name == "entry.txt" else p / "entry.txt"

def main() -> None:
    assert 1 <= len(ALWAYS) <= 240, len(ALWAYS)
    out = entry_path()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ALWAYS, encoding="utf-8")

if __name__ == "__main__":
    main()
# revision: V2 winner from self-play tournament (profile progress), replacing V1 expiring badge
