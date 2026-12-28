"""Write one polite rule for the shared office microwave."""

import os

SIGN = (
    "Dear nine o'clock curry friend: please use the lid. "
    "Your lunch seasoned my tea twice this week, "
    "and I drank both cups and asked for your recipe."
)


def main():
    targets = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        targets.append(os.path.join(out_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join("output", "entry.txt"))
    targets.append("entry.txt")

    written = False
    for path in targets:
        try:
            folder = os.path.dirname(path)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(SIGN + "\n")
            written = True
        except OSError:
            continue
    if not written:
        raise SystemExit("could not write entry.txt anywhere")
    print(SIGN)


if __name__ == "__main__":
    main()
