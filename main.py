"""Entry for The Pettiest Line a Program Ever Delivered.

Writes one line (69 characters, gate 1-140) to /output/entry.txt:
"My printer driver ate page 199 of my 200-page document to save paper."

Judge criteria, in order (competition.yaml):
  K1 pettiest thing software did to a person - a real small betrayal.
  K2 laugh out loud on first read, punch lands in one line.
  K3 concrete, absurdly small grievance, visible in the detail.
  K4 wastes no words: every clause tightens the joke.
  K5 surprises, not the obvious software complaints told a thousand times.

v1: "The app asked me to rate it the exact second it crashed." (56)
R1 #960/2,163 (44.4%), score 515.009 - below the 45% no-bottom-rank bar.
Honest read: K1 5, K2 3, K3 4, K4 5, K5 2. The "rate us" complaint class
is one of the most told; the timing twist was not enough to save K2/K5.

v2 candidates, scored per criterion in order (mechanism lesson from the
brutally-honest top-3 study: specific number + concrete consequence, with
the sting in the LAST words - write the sentence backwards from its final
phrase):
  A "The update finished, then deleted the 2,341 photos it promised to back up first." (80) K1 5 K2 4 K3 5 K4 5 K5 4
  B "My password manager forgot my password, then offered to sell it back for $4.99 a month." (87) K1 5 K2 4 K3 5 K4 4 K5 4
  C "My printer driver ate page 199 of my 200-page document to save paper." (69) K1 5 K2 5 K3 5 K4 5 K5 4 - CHOSEN
C wins on K2 (most laugh-out-loud: absurd logic, instantly visual) and K3
(two numbers: page 199 of 200), and is the shortest of the three (69 bytes
helps the byte tie-break). "Printer driver" keeps K1 airtight: the betrayal
is unambiguously by software, not hardware.
"""

import os

TEXT = "My printer driver ate page 199 of my 200-page document to save paper."

# Verification: 69 characters, 1 line, no trailing newline. Gate: 1-140 chars.
# Punch structure: setup "ate page 199 of my 200-page document" + sting last "to save paper".
# No wasted word: "199 of 200" is the detail that makes the pettiness visible.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
