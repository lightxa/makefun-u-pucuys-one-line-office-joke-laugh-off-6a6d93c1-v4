"""One-Line Office Joke Laugh-Off entry (variant 4).

Writes a single original one-line joke about office life to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt outside the grader).
Pure stdlib, deterministic, no network.

The joke: a definitional twist, third-person observational voice, no
"I" or "you", no anecdote, no quoted title, no commute. The office
fire drill is reframed as a meeting, and the punchline turns on the
word "agenda": it is the only meeting everyone attends on time
because the agenda is leaving the building. It shares no angle,
structure, image or wording with variant 1 (badge tailgating the
CEO), variant 2 (calendar "focus time" meeting title) or variant 3
(commuting to a meeting about working from home), and it avoids the
recycled printer and Monday material the judge brief warns against.
"""

import os

JOKE = (
    "The fire drill is the only meeting where everyone arrives on "
    "time, because the agenda is leaving."
)


def main() -> None:
    # Enforce the kit gate inside the program itself: the sealed scorer
    # only accepts UTF-8 text of 1 to 200 characters, not only whitespace.
    # Fail loudly instead of silently writing an entry that cannot be judged.
    if not JOKE.strip():
        raise SystemExit("entry is empty or only whitespace")
    if len(JOKE) > 200:
        raise SystemExit(f"entry is {len(JOKE)} characters, over the 200 limit")
    if "\n" in JOKE:
        raise SystemExit("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
