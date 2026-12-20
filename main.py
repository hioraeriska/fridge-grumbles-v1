import os

# The fridge's 2 AM grumble, kept verbatim as the submitted entry text.
ENTRY_LINE = (
    "2:26am. You drank straight from the milk carton, then apologized "
    "to it, like a priest in pajamas. I heard confession."
)


def write_entry(out_dir, text):
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(out_dir, ENTRY_LINE)


if __name__ == "__main__":
    main()
