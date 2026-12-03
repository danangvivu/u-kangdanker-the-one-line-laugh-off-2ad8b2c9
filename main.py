#!/usr/bin/env python3
"""The One-Line Laugh-Off — one funny line, written to /output/entry.txt.

Entry for make.fun competition u-kangdanker-the-one-line-laugh-off-2ad8b2c9.
The program writes exactly one line: the speaker pays $80 for a trainer to
watch a single push-up; the trainer films it and charges the speaker's wife
$40 to delete the video. The trainer monetises the same failure twice, and
the speaker pays in cash and in humiliation.
"""

import os

# Final v2 (revised twice): 98 chars (gate: 1-200). Kept the two prices
# ($80 / $40), the single push-up, and the extortion twist — the trainer
# films the failure and charges the wife to delete it.
LINE = "I paid $80 for a trainer to watch one push-up \u2014 he filmed it and charged my wife $40 to delete it."


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} chars to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()
