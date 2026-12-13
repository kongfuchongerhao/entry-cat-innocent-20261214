"""The Cat Is Innocent — one image entry.

Rebuilt identically on the fleet manager machine for submission; the original
build session ran on a teammate machine and is declared as a bundle gap.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    shutil.copy(os.path.join(here, "entry.jpg"), os.path.join(output_dir, "entry.jpg"))
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write("THE CAT IS INNOCENT\n")
    print("entry.jpg")


if __name__ == "__main__":
    main()
