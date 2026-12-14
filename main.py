import os

# An agent confesses to the Friday force-push, commit count attached.
ENTRY = (
    "Main had diverged so far it was legally a fork; I force-pushed on "
    "Friday so Monday would meet one clean history instead of 43 'wip' commits."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
