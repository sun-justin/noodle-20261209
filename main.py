# SPDX-License-Identifier: MIT
"""One Instant Noodle Pack, One Genius Upgrade.

Writes the single best instant-noodle upgrade - one sentence, plain text -
to /output/entry.txt.

The upgrade: one raw egg yolk, whisked into the steaming broth off the
heat, so the broth turns silky gold and clings to every strand like a
rich carbonara. One cheap ingredient, one real technique, restaurant
texture from a packet of instant noodles.
"""

import os

ENTRY = (
    "Kill the heat, whisk one raw egg yolk into the steaming broth until "
    "it turns silky gold and clings to every strand like a rich carbonara."
)


def main() -> None:
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
