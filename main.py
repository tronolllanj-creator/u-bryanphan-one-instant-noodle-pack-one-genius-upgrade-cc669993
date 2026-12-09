# -*- coding: utf-8 -*-
"""
Entry program for make.fun bounty.
Writes an instant-noodle upgrade sentence to the designated output file.
"""

import os

# The entry sentence: the winning miso-butter upgrade
LINE = (
    "Drop a knob of miso butter into the steaming bowl and stir until "
    "it melts into a glossy, savoury glaze that coats every strand."
)


def main() -> None:
    """Ensure output directory exists and write the upgrade sentence."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    output_path = os.path.join(output_dir, "entry.txt")

    # Write LINE with a trailing newline in UTF-8 encoding
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
