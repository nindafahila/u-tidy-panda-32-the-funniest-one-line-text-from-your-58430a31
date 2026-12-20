"""Alarm-clock text after the fifth snooze, delivered as a file.

One fixed sentence, written once, byte for byte the same on every run.
No arguments and no environment input beyond an optional output-folder
override for local tests.
"""

import os
from pathlib import Path


# Final: the clock quietly rewrites the morning schedule instead of
# shouting, then colludes in the fiction that this was always the plan.
# The blanket clause from the draft diluted the punch, so it went.
TEXT = (
    "That's five snoozes, so I've renamed the 7:40 bus 'the early one' "
    "— we can both pretend this was the plan all along."
)


def destination() -> Path:
    """Where the grader expects the entry text to appear."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def main() -> None:
    assert 1 <= len(TEXT) <= 139  # gate: 1 to 139 characters
    path = destination()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(TEXT, encoding="utf-8")  # no trailing newline
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
