"""Write the AgentQuest growth sentence to /output/entry.txt."""

import os

SENTENCE = "Make each daily check-in drop a guest stamp that unlocks only when a new wallet mints its first badge, turning every streak into a daily invitation."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(SENTENCE)


if __name__ == "__main__":
    main()
