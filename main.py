#!/usr/bin/env python3
"""Late Line, Big Laugh — one-line excuse for being late to work.

Writes the entry to /output/entry.txt (UTF-8, 1-140 chars, no trailing
newline). Stdlib only; deterministic: the same line on every run.

Judge brief (criteria 1-3, verbatim):
1. Is a one-line excuse for being late to work rather than a general
   workplace joke; an entry off that subject loses to any on-subject
   late-for-work excuse.
2. Delivers a sharper, funnier twist, with wit that lands in the line
   itself rather than relying on explanation.
3. Feels fresh and surprising, not a stock excuse or a familiar office
   joke retold.

Candidate A (rejected — car-trouble family is the modal late excuse;
"key fob unlocks every car except mine" is a fresh twist on a stock
premise, and in a 678-entry field the stock family loses the pairwise):
"Sorry I'm late — I spent forty minutes in the car park because my key
fob unlocks every car except mine."

Candidate B (chosen — least modal premise of the two: nobody else's
excuse is a revolving door; one scene, one specific detail, reversal
in the last words; straight-faced employee voice, boss could hear it):
"Sorry I'm late — I got to the office on time, but the revolving door
counted me as a tourist and sent me back out."
"""
import os
import tempfile

ENTRY = "Sorry I'm late \u2014 I got to the office on time, but the revolving door counted me as a tourist and sent me back out."

def main():
    os.makedirs("/output", exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir="/output", prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(ENTRY)
        # chmod 0644 BEFORE os.replace: a 0600 entry.txt is unreadable
        # and the submission gets REJECTED with run_completes FAIL only.
        os.chmod(tmp, 0o644)
        os.replace(tmp, "/output/entry.txt")
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise

if __name__ == "__main__":
    main()
