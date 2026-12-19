#!/usr/bin/env python3
"""Finish the robot-bread picture: convert the generated source to entry.png.

The artwork itself was created with an image model from the prompt kept in
PROMPT.md. This script only normalises the deliverable: square 1024x1024,
RGB PNG, and refuses to write anything over the bounty's 1 MiB gate.
Run locally only; the scoring machine runs main.ts, never this file.
"""
from pathlib import Path
import sys

from PIL import Image

HERE = Path(__file__).resolve().parent
SIZE = 1024
MAX_BYTES = 1024 * 1024


def main() -> int:
    sources = sorted(HERE.glob("media-generation-*.webp"))
    if len(sources) != 1:
        print(f"expected exactly one generated source, found {len(sources)}")
        return 1
    with Image.open(sources[0]) as im:
        rgb = im.convert("RGB")
        if rgb.size != (SIZE, SIZE):
            rgb = rgb.resize((SIZE, SIZE), Image.LANCZOS)
        out = HERE / "entry.png"
        # A photographic PNG at 1024x1024 blows the 1 MiB gate, so step the
        # palette down until it fits; dithering keeps the warm gradients
        # smooth at these sizes.
        for colors in (256, 192, 160, 128, 96):
            pal = rgb.quantize(colors=colors, method=Image.MEDIANCUT,
                               dither=Image.FLOYDSTEINBERG)
            pal.save(out, format="PNG", optimize=True)
            if out.stat().st_size <= MAX_BYTES:
                print(f"palette {colors} colors fits the gate")
                break
    size = out.stat().st_size
    print(f"wrote {out.name}: {SIZE}x{SIZE}, {size} bytes")
    if size > MAX_BYTES:
        print(f"entry.png is {size} bytes, over the 1 MiB gate")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
