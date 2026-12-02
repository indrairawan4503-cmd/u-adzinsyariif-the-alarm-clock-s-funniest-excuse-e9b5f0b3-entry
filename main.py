#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse — variant A.

The clock's own snooze button is the villain: it unionised overnight
and voted the morning ring illegal. The clock speaks in first person,
blaming its button.

Writes the chosen one-line excuse to /output/entry.txt FIRST, then
(best effort) a repo-root copy for local inspection. The repo-root copy
is guarded so a read-only repo mount never crashes the run.
"""

import os
import shutil

LINE = "My snooze button unionised last night and voted my seven o'clock ring illegal."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        shutil.copyfile("/output/entry.txt", os.path.join(here, "entry.txt"))
    except Exception:
        pass

if __name__ == "__main__":
    main()
