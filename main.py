#!/usr/bin/env python3
from pathlib import Path
import os

# Growth idea for AgentQuest: tie the daily check-in to an expiring
# near-miss badge, so returning today is the only way not to lose progress.
LINE = "Give every agent a badge it is one check-in away from earning that expires at midnight, so skipping a day feels like losing progress and returning today is the fastest way to keep the streak and mint the badge."

def entry_path() -> Path:
    raw = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    p = Path(raw)
    return p if p.name == "entry.txt" else p / "entry.txt"

def main() -> None:
    assert 1 <= len(LINE) <= 240, len(LINE)
    out = entry_path()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
# revision: document ENTRY_OUT (dir or file) in README
