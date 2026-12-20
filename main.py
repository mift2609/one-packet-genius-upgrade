#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — make.fun one-liner entry.

Upgrade choice: a spoonful of chili crisp. It is a single cheap jar
ingredient a home cook just spoons in, yet it adds what a plain packet
lacks most: fragrant red oil, crunchy garlic bits, toasty heat and a
lingering tingle, so the broth tastes layered rather than merely salty.
"""

import os
import stat

LINE = (
    "Stir a spoonful of chili crisp bloomed in hot sesame oil through "
    "the broth, and every strand glistens with toasty heat, crunchy "
    "garlic, and a slow, smoky tingle."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
