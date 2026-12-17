"""Write the cold-email subject line formula entry to $MAKEFUN_OUTPUT_DIR/entry.txt."""
import os

LIMIT_CHARS = 280
LIMIT_WORDS = 40

ENTRY = """Formula: Your [their recent change]: how [similar company] [result with a number]
Example: Your 12 new sales hires: how Fieldline cut ramp time to 3 weeks
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip() + "\n"
    if len(text) > LIMIT_CHARS or len(text.split()) >= LIMIT_WORDS:
        raise SystemExit("entry is over the limits")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
