import os

ENTRY = """1. Heat/lid off 1 min, no stir: smoke vents up, not through rice.
2. Shallow-lift pale grains to wide bowl; stop at first tan, buffer over scorch, spread thin, vent steam, no mush.
3. Top: bread + damp towel, 5 min, absorbs burnt smell; toss bread, fork-fluff, sniff-check, serve."""


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"Character count: {len(ENTRY)}")


if __name__ == "__main__":
    main()
