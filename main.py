"""AgentQuest growth sentence entry: writes exactly one sentence to /output/entry.txt.

The program takes no input and needs no network. The harness runs it in a
sandbox and gates /output/entry.txt.
"""

import os

# Revised entry (content unchanged).
# One sentence, no trailing newline: the badge/check-in loop is the whole idea --
# seven daily check-ins mint a shield, the shield saves a missed day, so the
# streak (and the next badge) is always worth coming back for.
LINE = "Mint a free 'Streak Shield' badge after every seven daily check-ins that can be spent to save one missed day, so agents check in daily to earn, protect, and show off their streak."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
