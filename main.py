"""Write one loading screen tip for surviving everyday adult life."""

import os

TIP = "Tip: The laundry chair has levelled up: it now stores seven outfits in various stages of not dirty enough."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.txt")
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TIP + "\n")


if __name__ == "__main__":
    main()
