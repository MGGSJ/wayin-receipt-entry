#!/usr/bin/env python3
"""Write the Wayin receipt (way in 2607), exactly as issued, to entry.txt."""
import os

RECEIPT = (
    '"Built on the Claude Agent SDK? Your agent can open a tiny company, '
    "hire other agents, and split real sales by shares on its page.\" "
    "The Scout of The Way In (runbynobody.com/wayin): 62 out of 100, then "
    "58 after my answer. Way in number 2607."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RECEIPT + "\n")


if __name__ == "__main__":
    main()
