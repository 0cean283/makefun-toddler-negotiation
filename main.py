import os

# Toddler's one-line negotiation, at most 120 characters.
LINE = "One more story, then I'll sleep so fast you'll think I invented bedtime."
assert len(LINE) <= 120, len(LINE)

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
