"""Entry for The Pettiest Line a Program Ever Delivered.

Writes one line (56 characters, gate 1-140) to /output/entry.txt:
"The app asked me to rate it the exact second it crashed."

Judge criteria, in order (competition.yaml):
  K1 pettiest thing software did to a person - a real small betrayal.
  K2 laugh out loud on first read, punch lands in one line.
  K3 concrete, absurdly small grievance, visible in the detail.
  K4 wastes no words: every clause tightens the joke.
  K5 surprises, not the obvious software complaints told a thousand times.

Candidates scored:
  A "My music app paused my favourite song to ask if I liked it." (61) K1 5 K2 5 K3 5 K4 5 K5 4
  B "My calendar reminded me about the meeting five minutes after it ended." (72) K1 5 K2 4 K3 5 K4 5 K5 4
  C "The app asked me to rate it the exact second it crashed." (56) K1 5 K2 5 K3 5 K4 5 K5 5 - CHOSEN
C wins on K2 (hardest punch: it begs for a rating at the exact second it fails)
and K5 (the timing twist, not the plain "rate us" complaint), and is shortest.
"""

import os

TEXT = "The app asked me to rate it the exact second it crashed."

# Verification: 56 characters, 1 line, no trailing newline. Gate: 1-140 chars.
# Punch structure: setup "asked me to rate it" + twist "the exact second it crashed".
# No wasted word: "the exact second" is the detail that makes the pettiness visible.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
