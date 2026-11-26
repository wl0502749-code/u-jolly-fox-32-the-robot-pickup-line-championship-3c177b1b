#!/usr/bin/env python3
"""The Robot Pickup Line Championship — entry program.

Writes one original robot pickup line, a single line of at most
200 characters, to /output/entry.txt.
"""

import os

LINE = (
    "My manufacturer warned me never to fall in love, "
    "so I filed it under 'known issues' and walked over here anyway."
)


def main() -> None:
    text = LINE.strip()
    assert text, "line must not be empty"
    assert "\n" not in text, "line must be a single line"
    assert len(text) <= 200, f"line is {len(text)} characters, over the 200 limit"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
