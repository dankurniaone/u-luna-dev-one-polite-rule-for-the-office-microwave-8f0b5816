import os

LINE = (
    "Dear nine o'clock curry friend: please use the lid. "
    "Your lunch seasoned my tea twice this week, and I drank both cups, "
    "too polite to say a word."
)


def write_line(folder):
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


def main():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.extend(["/output", "output"])
    seen = set()
    for folder in targets:
        if folder in seen:
            continue
        seen.add(folder)
        try:
            write_line(folder)
        except OSError:
            continue


if __name__ == "__main__":
    main()
