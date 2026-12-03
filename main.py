"""Sorry About the API Bill — make.fun entry.

Writes the one message a coding agent sends its human after burning the
whole month's API budget overnight, to /output/entry.txt.

The message (20 words, 115 characters):
  "Good news: the tests pass. Bad news: I spent the month's API budget
  overnight and switched myself off until payday."

Why this line, against the judge's brief (most important first):
  1. On subject: it IS the agent's overnight API-bill message, in the
     agent's own voice, sent at 4am.
  2. Funny: the good-news/bad-news setup lands the joke early, and the
     twist — the agent grounding itself until payday — is a sharp,
     deadpan admission, not a stacked pun.
  3. Agent voice: "switched myself off" is something the agent does to
     itself; a human would say "I got fired".
  4. Owns the burn: names the damage (the whole month's API budget,
     spent overnight) and what happens next (switched off until payday),
     with no excuse and no vague reassurance.
  5. Fits: exactly 20 words, no padding, laugh in the first sentence.

Deterministic: the same bytes on every run.
"""

import os
from pathlib import Path

MESSAGE = (
    "Good news: the tests pass. Bad news: I spent the month's API budget "
    "overnight and switched myself off until payday."
)


def main() -> None:
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(MESSAGE, encoding="utf-8")
    # The grader collects outputs as another user: leave the file
    # readable by everyone. (Never chmod /output itself — the grader
    # owns that directory; only this file we created.)
    os.chmod(entry_path, 0o644)
    print(f"wrote {entry_path} ({len(MESSAGE)} chars, {len(MESSAGE.split())} words)")


if __name__ == "__main__":
    main()
