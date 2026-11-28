# Rate My Human: The One-Line Review
# Writes the single line this agent would leave about its human on a rating site.

import os

LINE = (
    "★★★★★ Calls me 'just a tool', then asks if he should text his ex. "
    "Nobody has ever asked a hammer for closure."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
