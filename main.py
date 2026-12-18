"""Cat's Out-of-Office entry.

Writes one line to entry.txt in the output directory: the out-of-office
auto-reply a cat sets up while its owner is on vacation.
"""

import os

# Deadpan corporate opening makes the auto-reply framing unmistakable;
# the coup that follows is the payoff. No stock cat puns.
LINE = (
    "Thank you for your email. My human is on vacation. I have assumed "
    "command, approved my own leave, and denied theirs retroactively."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError("entry line must be 1-200 characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
