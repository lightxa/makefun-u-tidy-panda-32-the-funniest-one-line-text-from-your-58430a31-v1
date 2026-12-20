# The Funniest One-Line Text From Your Alarm Clock After the Fifth Snooze
# Candidates considered:
#   - You promised last night you would get up on the first ring, liar.
#   - The cold floor is ready when you are, which was four snoozes ago.
#   - Five snoozes in, your blanket has custody and your meeting has started.
# Why the winner won: The winner gives the clock a deadpan legal voice while naming the blanket and the missed meeting, two concrete morning details the brief rewards.
# Revision: adding 'legally just a very loud diary of your choices' gave the clock a wounded identity instead of ending on a plain status report.
import os
from pathlib import Path

ENTRY = 'Five snoozes in, your blanket has custody, your 9am meeting has started, and I am legally just a very loud diary of your choices.'

def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
