"""Exceeds Expectations at Apologizing -- houseplant performance review.

Candidate reasoning (drafted 8, first discarded as the canonical
neglect line every entrant writes):
 0 DISCARDED: "Performance review: needs improvement; watered me twice
   this year, forgot me for a month, and I am recommending termination."
   -- canonical grievance, no counted history, flat verdict.
 1 CHOSEN: appraisal opening verbatim ("Exceeds expectations at..."),
   counted history (214 days, nine waterings, three yellow leaves),
   named owner (Dana), ends on action still in progress: a PIP plus
   interviewing the neighbor as her replacement. One beat, ASCII.
 2 "watering inconsistent, light placement a rumor..." -- good vocab,
   but termination/interviewing is the generic closer without a person.
 3 roots reached her water glass -- strong reveal, weaker appraisal frame.
 4 cat as interim manager -- funny, but the PIP beat is buried mid-line.
 5 transfer to windowsill next door -- neat, "core competency is leaving"
   is attitude over evidence.
 6 spider plant training replacement -- 198B, crowded, two clauses too many.
 7 HR (the cat) opened the role -- strong closer, watering-by-weather
   opener dilutes the neglect evidence.
Gate verified from the bounty rules: /output/entry.txt must be UTF-8
text of 1 to 200 characters, not only white space.
"""

import os

LINE = (
    "Exceeds expectations at apologizing to a fern: 214 days, nine "
    "waterings, three yellow leaves. I have placed Dana on a PIP and "
    "interviewed the neighbor as her replacement."
)


def main():
    # Gate: 1-200 characters, not only white space (verified rules).
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip()
    assert "\n" not in LINE
    out_dir = (
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"entry.txt: {len(LINE)} chars, {len(LINE.encode())} bytes -> {path}")


if __name__ == "__main__":
    main()
