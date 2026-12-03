#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown — entry program.

Writes the bundled kitten picture (kitten.png, shipped in this repository)
to entry.png in the output directory (MAKEFUN_OUTPUT_DIR, default /output).

The picture: a tiny orange tabby kitten caught mid-yawn, curled in a cream
knitted blanket in warm window light — one endearing moment, no text.
"""

import os
import struct

MAX_BYTES = 1_048_576  # gate cap: at most 1 MiB
MAX_SIDE = 1024  # gate cap: at most 1024 x 1024 pixels
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def png_dimensions(data: bytes) -> tuple[int, int]:
    """Read (width, height) from the PNG IHDR chunk."""
    assert data[12:16] == b"IHDR", "asset has no IHDR chunk"
    return struct.unpack(">II", data[16:24])


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    asset = os.path.join(here, "kitten.png")

    assert os.path.isfile(asset), f"bundled asset missing: {asset}"
    with open(asset, "rb") as f:
        data = f.read()

    assert data[:8] == PNG_MAGIC, "asset is not a whole PNG (magic bytes)"
    assert len(data) <= MAX_BYTES, f"asset over the 1 MiB cap: {len(data)} bytes"
    width, height = png_dimensions(data)
    assert width <= MAX_SIDE and height <= MAX_SIDE, (
        f"asset over the 1024x1024 cap: {width}x{height}"
    )

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    with open(out_path, "wb") as f:
        f.write(data)
    os.chmod(out_path, 0o644)
    print(f"wrote {out_path}: {len(data)} bytes")


if __name__ == "__main__":
    main()
