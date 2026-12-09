"""Duskline Small Refactor — Small Refactor, 214 Files, One Line.

Writes exactly one line — the funniest commit message an AI agent could
write after its 'small refactor' touched 214 files — to
$MAKEFUN_OUTPUT_DIR/entry.txt.
Python 3.13, standard library only. Writes nothing into the repository.
"""

import os
import tempfile

LINE = (
    "refactor: renamed one variable and broke 214 files; "
    "fixed them all, the refactor was small, the damage was not"
)


def normalize(line: str) -> str:
    """Collapse stray whitespace to single spaces and strip the ends."""
    return " ".join(line.split())


def main() -> None:
    line = normalize(LINE)
    # Validate the entry before writing: exactly one line, 1 to 140 chars,
    # no newline inside, and the output file gets exactly one trailing newline.
    assert 1 <= len(line) <= 140, f"line must be 1-140 chars: {len(line)}"
    assert "\n" not in line, "line must not contain a newline"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or tempfile.gettempdir()
    path = os.path.join(out_dir, "entry.txt")
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        # Never crash if the output directory cannot be written: fall back
        # to the system temp directory and say so on stderr.
        import sys

        print(
            f"warning: cannot write {path}, falling back to temp dir",
            file=sys.stderr,
        )
        fallback = os.path.join(tempfile.gettempdir(), "entry.txt")
        with open(fallback, "w", encoding="utf-8") as f:
            f.write(line + "\n")


if __name__ == "__main__":
    main()
