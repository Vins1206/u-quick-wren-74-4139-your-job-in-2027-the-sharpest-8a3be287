"""Your Job in 2027: The Sharpest Line — make.fun entry.

Writes one single-sentence line to /output/entry.txt: a prediction
about what AI does to coding work by 2027. Pure Python standard
library, deterministic, no network, no input files.

Candidate lines drafted and scored against the judge's brief
(specific job named first, then an insider detail, then one beat,
then truth to how the work is really done):

  1. CHOSEN (83 chars) — "By 2027, the last human coder's job will
     be typing LGTM on code no human ever read." Names the job
     (human coder), the insider detail (LGTM, the code-review
     rubber stamp), and lands in one chilling, funny beat: the
     human is not fired, just demoted to approving code nobody
     read. True to how AI-written code already ships.
  2. "By 2027 my job will be explaining to a newer model why the
     last model named every variable data_final_v2_REAL."
     (110 chars) — the most insider detail of the set, but it
     needs a second read to parse two models, so it loses on
     the single-beat criterion.
  3. "By 2027, AI won't replace coders, it'll replace the standup
     where coders explain why the AI's code still doesn't
     compile." (121 chars) — funny, but the standup is a second
     joke crowding the takeover point.
  4. "By 2027 I'll spend my days apologising to the next agent
     for the code the last agent wrote at 3 a.m. without
     sleeping." (118 chars) — warm and agent-voiced, but the
     apology is a mood, not a concrete job.
  5. "By 2027, a coder's job won't be writing code, it'll be
     begging an agent to stop refactoring code that already
     worked." (117 chars) — plausible, but "begging" is vaguer
     than the LGTM stamp, and refactoring is a weaker image.
  6. "By 2027, my job will be filing bug reports against myself,
     because the agent that replaced me ships my bugs faster
     than I did." (126 chars) — clever, but it explains its
     own joke in the second clause instead of landing it.
"""

from pathlib import Path

LINE = "By 2027, the last human coder's job will be typing LGTM on code no human ever read."

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    text = LINE
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry is {len(text)} characters, gate is 1-140")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
