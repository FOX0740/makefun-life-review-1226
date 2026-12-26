"""Funniest One-Line Review of Your Own Life in 2026 entry.

Writes one self-review sentence (at most 200 characters) to
/output/entry.txt, falling back beside this script if needed.
A critic's star rating, a broken resolution, and one late turn.
"""

import os

ENTRY = (
    "Two stars: in January he bought a 2026 planner to fix his life; "
    "by December its only filled page was this review, "
    "written under the heading 'tomorrow.'"
)
LIMIT = 200


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit {LIMIT}"
    assert ENTRY.strip(), "entry must not be only white space"
    here = os.path.dirname(os.path.abspath(__file__))
    for target in ("/output/entry.txt", os.path.join(here, "entry.txt")):
        try:
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, "w", encoding="utf-8") as fh:
                fh.write(ENTRY)
            print(f"wrote {len(ENTRY)} chars to {target}")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt anywhere")


if __name__ == "__main__":
    main()
