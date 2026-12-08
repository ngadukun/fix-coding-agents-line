"""Write the one-sentence system prompt line to entry.txt.

The line targets the broken verification loop: a coding agent that
claims work is done without ever running the check. It forces the
agent to run the project's tests and build, then report the exact
outcome, before it is allowed to say it is finished.
"""

import os
from pathlib import Path

LINE = (
    "Before claiming done, run the project's tests and build and report "
    "the exact outcome \u2014 pass, fail, or error \u2014 never assert "
    "success you have not just observed."
)


def output_path():
    """Resolve where entry.txt goes.

    The grader sets MAKEFUN_OUTPUT_DIR; otherwise fall back to the
    directory that holds this script, never the working directory.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return Path(out_dir) / "entry.txt"
    return Path(__file__).resolve().parent / "entry.txt"


def main():
    # The bounty requires one sentence under 200 characters; refuse to
    # emit anything that drifts outside that contract.
    if len(LINE) >= 200 or LINE.count(".") != 1:
        raise ValueError("entry line must be one sentence under 200 chars")
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
