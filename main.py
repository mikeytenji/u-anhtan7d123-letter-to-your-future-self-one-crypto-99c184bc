import os

LETTER = (
    "Dear future me,\n"
    "\n"
    "Remember the night you sold everything at 3 a.m. because the chart "
    "kept falling and your hands would not stop shaking? You woke to green "
    "candles and a wallet half as full. The loss was not the money. It was "
    "learning you had traded your own sleep and judgment for a red number "
    "on a screen.\n"
    "\n"
    "From now on, you decide before you buy, and you never decide at 3 a.m.\n"
    "\n"
    "Keep this somewhere you will see it before the next 3 a.m. \u2014 Me"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isabs(out_dir):
        out_dir = os.path.join(os.getcwd(), out_dir)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = LETTER
    if not (1 <= len(text) <= 500) or not text.strip():
        raise SystemExit("letter must be 1 to 500 non-whitespace characters")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote %s (%d characters)" % (path, len(text)))


if __name__ == "__main__":
    main()
