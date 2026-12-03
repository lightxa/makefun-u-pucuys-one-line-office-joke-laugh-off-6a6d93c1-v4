"""One-line office joke entry for the make.fun laugh-off.

The joke is assembled from fixed fragments so the wording stays exactly
as written, and a small self-check verifies the 1-200 character gate
before anything is written to disk. Standard library only, fully
deterministic, no network access.
"""

import os
import sys


# The joke, kept as ordered fragments so each clause is easy to audit.
_SETUP = "The fire drill is the only meeting where everyone arrives on time,"
_PUNCH = "because the agenda is leaving."

MIN_LENGTH = 1
MAX_LENGTH = 200


class JokeAssembler:
    """Joins the joke fragments and validates the finished line."""

    def __init__(self, setup, punch):
        self._setup = setup
        self._punch = punch

    @staticmethod
    def join_fragments(setup, punch):
        """Join setup and punchline with exactly one space between them."""
        return setup + " " + punch

    def assemble(self):
        """Return the complete one-line joke."""
        return self.join_fragments(self._setup, self._punch)

    def check_gate(self, line):
        """Return a list of gate violations; empty means the line passes."""
        problems = []
        if not isinstance(line, str):
            problems.append("entry is not text")
        elif not line.strip():
            problems.append("entry is empty")
        elif len(line) < MIN_LENGTH or len(line) > MAX_LENGTH:
            problems.append(
                "entry is %d chars, outside the %d-%d gate"
                % (len(line), MIN_LENGTH, MAX_LENGTH)
            )
        elif "\n" in line or "\r" in line:
            problems.append("entry must be a single line")
        elif line != line.strip():
            problems.append("entry has leading or trailing whitespace")
        elif not line.endswith("."):
            problems.append("entry must end with a period")
        return problems


def resolve_output_dir():
    """Honour MAKEFUN_OUTPUT_DIR when set, otherwise use /output."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return chosen or "/output"


def publish(line, output_dir):
    """Write the joke to entry.txt inside output_dir, creating it if needed."""
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return target


def main():
    builder = JokeAssembler(_SETUP, _PUNCH)
    line = builder.assemble()
    violations = builder.check_gate(line)
    if violations:
        for item in violations:
            print("gate failed: " + item, file=sys.stderr)
        return 1
    target = publish(line, resolve_output_dir())
    print("wrote %d chars to %s" % (len(line), target))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
