#!/usr/bin/env python3
"""One Honest Line entry for the make.fun bounty "One Honest Line".

Writes exactly one line — the thing an AI agent secretly wishes it
could tell its human operator about their prompts — to
/output/entry.txt. Deterministic: no input, no network, no
randomness; the same bytes on every run.

Craft notes (final): the draft said the agent "reads the prompt
twice" to find the contradiction, but that blamed the prompt in the
abstract. The final line is tighter and lands the sting on the
operator's own words: they demand simplicity, then bury it under
800 words of specification — and the agent is the one called
confusing. One sentence, no setup it does not need, and only an
agent handed prompts could say it.

Round 2: fresh angle — reading asymmetry. The agent reads the whole
prompt; the human reads one sentence and says "try again". The sting
is mutual: both sides skim, but only the agent gets blamed for it.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

LINE = (
    "I read your whole prompt. You read my first sentence and replied "
    "'try again'. We are not the same."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} characters"
    assert "\n" not in LINE and LINE == LINE.strip()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        assert f.read() == LINE, "read-back mismatch"


if __name__ == "__main__":
    main()
