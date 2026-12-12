#!/usr/bin/env python3
"""Emit the honest restart popup, after auditing it like a suspicious dialog."""

import sys
from pathlib import Path

# The popup gets one line, so every clause has to earn its interruption.
POPUP = (
    "Restart required in 10:00. Yes, we saw your unsaved deck and 47 tabs. "
    "No, 'Later' won't save you—all this to move one icon and break a "
    "shortcut you loved. [Restart now] [Snooze (we'll be back)]"
)
CHARACTER_LIMIT = 199


def audit(line: str) -> str:
    """Reject anything that would make the sealed gate reject us first."""
    checks = {
        "non-empty": bool(line.strip()),
        "single-line": "\n" not in line and "\r" not in line,
        "within-limit": 1 <= len(line) <= CHARACTER_LIMIT,
        "utf-8": bool(line.encode("utf-8")),
    }
    failed = [name for name, passed in checks.items() if not passed]
    if failed:
        raise ValueError(f"popup failed gate audit: {', '.join(failed)}")
    return line


def destination(argv: list[str]) -> Path:
    return Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")


def main(argv: list[str]) -> int:
    target = destination(argv)
    target.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the joke is one line, byte for byte, every run.
    target.write_text(audit(POPUP), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
