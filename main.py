"""Entry program for the make.fun "Funniest One-Line Performance Review" bounty.

It writes a single funny performance review to entry.txt inside the
output directory make.fun hands it through MAKEFUN_OUTPUT_DIR.
"""

import os

ENTRY = "Performance review: punctual, polite, and still blames the intern (me) for every outage yet somehow takes credit for my uptime."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/tmp/out")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY)

if __name__ == "__main__":
    main()
