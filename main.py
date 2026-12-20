import os
from pathlib import Path

# Candidates considered:
# 1. A tired router resenting movies, games, and video calls.
# 2. A router cutting the climax after being blamed for buffering.
# 3. A router keeping a nightly appointment with a gossiping smart fridge.
# Winner: candidate 3, because the precise time and appliance grudge are
# specific, absurd, deadpan, and easy to grasp in two seconds.
ENTRY = "Fine: I die at 11:47 every night because your smart fridge trades me gossip, and you only visit when Netflix buffers."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
