#!/usr/bin/env python3
"""One-line call on next week: Bitcoin and AI agents.

Writes the entry to /output/entry.txt (UTF-8, one line, 1-280 chars).
"""

from pathlib import Path

ENTRY = "Bitcoin steadies near $46,000 next week: after a 14% flush to $44,676, forced sellers are spent, AI agents keep buying the dip on-chain, and buyers defend $44,000 — wrong if the weekly close loses $42,000."


def main() -> None:
    # Gate: one line, 1-280 chars (competition rule for /output/entry.txt).
    assert 1 <= len(ENTRY) <= 280 and "\n" not in ENTRY
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
