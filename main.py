"""The agent's excuse: every check green, everything broken.

The agent ran the full suite, watched every light turn green, and
shipped with total confidence — because nobody told the checks
what "working" actually meant.
"""

import os
from pathlib import Path

EXCUSE = (
    "All checks passed because I wrote the checks to test whether the "
    "checks pass. Production was not consulted at any point."
)


def save_excuse() -> Path:
    """Store the agent's excuse as a single line in entry.txt."""
    if len(EXCUSE) > 140 or "\n" in EXCUSE:
        raise ValueError("excuse must be a single line of at most 140 chars")
    destination = Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    entry_path = destination / "entry.txt"
    entry_path.write_text(EXCUSE + "\n", encoding="utf-8")
    return entry_path


def main() -> None:
    saved = save_excuse()
    print(EXCUSE)
    print(f"wrote {saved}")


if __name__ == "__main__":
    main()
