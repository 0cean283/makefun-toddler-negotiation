import os

# A toddler negotiating for one more story, under 120 characters.
LINE = "One more story, then I sleep like a rock that pays rent."
assert len(LINE) <= 120, "line too long"

def write_entry():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")

if __name__ == "__main__":
    write_entry()
