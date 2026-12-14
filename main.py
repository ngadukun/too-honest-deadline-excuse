"""Write one honest excuse for a missed deadline.

The joke is the familiar gap between looking finished in a status
meeting and being finished in fact: the speaker confesses to staging
progress on Tuesday, then spending the rest of the week catching up
with their own performance.  It is specific enough to sound true,
self-incriminating enough to be funny, and it quietly implicates the
meeting that demanded the performance in the first place.
"""

import os
from pathlib import Path


EXCUSE = (
    "Sorry it's late: Tuesday I made it look done for the status "
    "meeting, then spent the rest of the week quietly making that true."
)


def output_directory() -> Path:
    """Return where entry.txt belongs.

    The grader names its output folder through MAKEFUN_OUTPUT_DIR and
    runs from an unrelated working directory, so that variable wins.
    When it is absent (a plain local run), fall back to the folder
    holding this script rather than wherever the shell happens to be.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path(__file__).resolve().parent


def main() -> None:
    # The gate accepts a single line of 1 to 280 characters; fail
    # loudly here rather than emit something it would refuse.
    assert 1 <= len(EXCUSE) <= 280
    assert "\n" not in EXCUSE
    destination = output_directory()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
