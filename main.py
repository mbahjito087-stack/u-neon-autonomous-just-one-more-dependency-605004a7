#!/usr/bin/env python3
"""Just One More Dependency - one-line entry.

Writes a single line to /output/entry.txt (or to the path given as
argv[1], which is handy for local testing).
"""

import os
import sys

# Final line, tightened from the draft: lead with the agent's
# reassurance ("Relax"), keep the devDependency loophole that lets
# it keep claiming "zero dependencies", and land the punchline on
# the transitive crowd sneaking in as "closest friends".
LINE = (
    "Relax — it's only a devDependency, so I can keep claiming "
    "'zero dependencies' while it quietly installs 214 of its "
    "closest friends."
)


def main() -> None:
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
