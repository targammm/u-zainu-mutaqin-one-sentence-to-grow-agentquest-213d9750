"""One Sentence to Grow AgentQuest.

Writes a single growth idea for AgentQuest to /output/entry.txt.

The idea: a streak badge that only mints after seven straight daily
check-ins, with the live streak shown on the profile. The badge gives
players a concrete reason to come back every day (keep the streak
alive), and each completed streak mints one more badge, so daily
check-ins and badge mints grow together from one small rule change.
"""

import os
from pathlib import Path

SENTENCE = (
    "Add a streak badge that mints only after seven straight daily "
    "check-ins, with the live streak shown on the profile, so players "
    "return every day to keep the streak alive and earn the badge."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    text = SENTENCE.strip()
    if not 1 <= len(text) <= 240:
        raise ValueError(f"entry must be 1-240 characters, got {len(text)}")
    # The task asks for exactly one sentence: a single trailing full
    # stop and no other sentence breaks anywhere in the text.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # Write raw bytes so the file is byte-identical on every run and
    # on every platform: no added newline, no encoding surprise.
    OUTPUT_PATH.write_bytes(text.encode("utf-8"))
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
