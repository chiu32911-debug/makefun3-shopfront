"""Copy the 1024x1024 shopfront picture (drawn by draw.py) to /output/entry.png."""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    out_dir = "/output" if os.access("/", os.W_OK) else "output"
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(os.path.join(HERE, "entry.png"), os.path.join(out_dir, "entry.png"))
    print("BORROWED WEATHER, number 251")


if __name__ == "__main__":
    main()
