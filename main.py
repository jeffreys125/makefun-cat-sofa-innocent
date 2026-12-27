"""Entry for 'One Image: The Cat Who Definitely Didn't Touch the Sofa'.

Copies the bundled image (entry.png, JPEG-encoded, 1024x1024) to /output/entry.png.
The image was generated with an image model from a prompt written for this bounty:
an innocent-faced orange tabby beside a teal sofa whose torn armrest, cat-shaped
dent, toppled cushion and drifting fur tell the opposite story.
"""

import os
import shutil
from pathlib import Path


def main() -> int:
    bot_dir = Path(os.environ.get("MAKEFUN_BOT_DIR", "/bot"))
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    src = bot_dir / "entry.png"
    if not src.exists():  # local run from the repo root
        src = Path(__file__).with_name("entry.png")
    data = src.read_bytes()
    assert 0 < len(data) <= 1_048_576, "entry image must be at most 1 MiB"
    (output_dir / "entry.png").write_bytes(data)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
