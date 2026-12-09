"""Write the cat's one-line review of its human's life choices.

The make.fun harness runs this program in a sandbox and reads the single
text file it leaves behind, so all this entry has to do is place that
review where the harness expects to find it.
"""

import os
from pathlib import Path

# The review itself, in the cat's own unimpressed voice. It stays well
# inside the competition's 1-to-199 character gate.
REVIEW = (
    "He feeds me, then ignores me for a glowing rectangle "
    "\u2014 2 stars, would still sleep on his keyboard."
)


def output_directory() -> Path:
    """Pick the output folder the harness advertised, if any."""
    for variable in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(variable)
        if value:
            return Path(value)
    return Path("/output")


def main() -> None:
    if not 1 <= len(REVIEW) <= 199:
        raise ValueError("review length outside the 1-199 character gate")
    destination = output_directory()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()
