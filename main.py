#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — make.fun one-liner entry.

Upgrade choice: one spoonful of chili crisp, straight from the jar.
It is the single cheapest, easiest upgrade a home cook can make — no
cooking, no extra pan — yet it adds everything a plain packet lacks:
fragrant ruby oil that coats the strands, crunchy fried garlic for
texture, and a slow, warm tingle that makes the broth taste layered
and restaurant-made instead of merely salty.

Revision note: the first draft bloomed the chili crisp in hot sesame
oil, which quietly added a second ingredient and a cooking step and
weakened the "one genius upgrade" claim. The final line keeps it to
one spoonful from one jar and spends its characters on sensory verbs
(slicks, crunches, lingers) instead.
"""

import os
import stat

LINE = (
    "One spoonful of chili crisp turns instant noodles restaurant-grade: "
    "ruby oil slicks every strand, fried garlic crunches, and a slow, "
    "warm tingle lingers after each slurp."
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
