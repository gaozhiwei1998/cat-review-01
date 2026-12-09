"""Entry for make.fun competition u-azazex-your-cat-s-one-line-review-of-your-life-101bca70.

Writes one text to /output/entry.txt (gate: 199 chars).
"""
import os

LINE = 'Two stars: he works 12 hours a day to afford my salmon, then spends the salmon money on takeout and calls the box my bed. I sleep on his keyboard. He calls it love. It is rent.'


def write_entry(line, out_dir):
    """Validate the entry line and write it to entry.txt, returning its path."""
    text = line.strip()
    if not text:
        raise ValueError("entry line is empty")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(LINE, out_dir)


if __name__ == "__main__":
    main()
