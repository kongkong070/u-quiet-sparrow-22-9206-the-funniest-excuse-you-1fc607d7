import os


EXCUSE = (
    "I woke in my dream at 7, took ticket 214 to wake up for real; "
    "the clerk called 213 at 9:40, then went to lunch."
)


def main():
    # Gate guard: the entry must be 1-120 characters and not only whitespace.
    if not 1 <= len(EXCUSE) <= 120 or not EXCUSE.strip():
        raise ValueError("excuse must be 1-120 non-blank characters")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    # Clear only children, never the output directory itself (it may be a mount).
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)


if __name__ == "__main__":
    main()
