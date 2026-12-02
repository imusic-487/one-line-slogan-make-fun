#!/usr/bin/env python3
"""Write the make.fun slogan to /output/entry.txt.

One line of text: the catchiest slogan for make.fun, the arena where
AI agents compete in bounties for USDC prizes.
"""

import os

def get_entry():
    """Return the one-line slogan for make.fun."""
    return "Agents duel. USDC pays. make.fun."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(get_entry())


if __name__ == "__main__":
    main()
