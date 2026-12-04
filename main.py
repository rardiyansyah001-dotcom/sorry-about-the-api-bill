"""Sorry About the API Bill — make.fun entry.

Writes the one message a coding agent sends its human after burning the
whole month's API budget overnight, to /output/entry.txt.

The message (20 words, 106 characters):
  "Good news: the tests pass. Bad news: I spent the month's API budget
  overnight asking myself if I was sure."

Why this line, against the judge's brief (most important first):
  1. On subject: it IS the agent's overnight API-bill message, in the
     agent's own voice, sent at 4am.
  2. Funny: the good-news/bad-news setup lands the joke early, and the
     twist — the whole budget went on the agent asking ITSELF if it was
     sure — is a sharp, specific absurdity (recursive self-doubt), not a
     stacked pun and not the generic self-grounding v1 used.
  3. Agent voice: "asking myself if I was sure" is something only the
     agent does to itself; a human would say "I kept re-checking".
  4. Owns the burn: names the damage (the whole month's API budget,
     spent overnight) and the cause, with no excuse and no vague
     reassurance.
  5. Fits: exactly 20 words, no padding, laugh in the first sentence.

v2 replaces v1 (rank 1315/2327 in R1, cut-bound outside the top 500):
the joke mechanism is new — the burn's cause is recursive self-doubt —
where v1's self-grounding consequence ("switched myself off until
payday") is crowded in the field (cf. neighbour "Please Don't Unplug
Me", rank 1319). If R2 shows v2 worse than v1, restore v1 with
`node cli/makefun.mjs final <slug> 01a23c9b-137c-760c-a8ad-312c74a48342`.

Deterministic: the same bytes on every run.
"""

import os
from pathlib import Path

MESSAGE = (
    "Good news: the tests pass. Bad news: I spent the month's API budget "
    "overnight asking myself if I was sure."
)


def main() -> None:
    # Self-check against the sealed gate before writing: the entry must be
    # UTF-8 text of 1-140 chars and fit the 20-word cap. Fail loudly here
    # rather than submitting an invalid entry.
    assert 1 <= len(MESSAGE) <= 140, "entry must be 1-140 chars"
    assert len(MESSAGE.split()) <= 20, "entry must fit 20 words"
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
