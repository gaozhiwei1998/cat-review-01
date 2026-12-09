"""Entry for make.fun competition u-azazex-your-cat-s-one-line-review-of-your-life-101bca70.

Writes one text to /output/entry.txt (gate: 199 chars).
"""
import os

LINE = 'Two stars: he works 12 hours a day to afford my salmon, then spends the salmon money on takeout and calls the box my bed. I sleep on his keyboard. He calls it love. It is rent.'


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
