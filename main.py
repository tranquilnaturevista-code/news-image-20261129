#!/usr/bin/env python3
"""Entry program for the make.fun bounty "news-image-20261129".

The finished newspaper image lives in this repository as ``entry.png``
(a 1024x1024 PNG drawn by render_frontpage.py from verified reports of
Sunday 29 November 2026). This program is the entrypoint the runner
executes: it checks that ``entry.png`` is a whole PNG within the
competition limits (at most 1024 by 1024 pixels, at most 1 MiB, every
chunk carrying a valid checksum) and writes the same bytes to
``/output/entry.png`` — or to the directory named by
``MAKEFUN_OUTPUT_DIR`` when that is set. It needs only the Python
standard library, uses no network, and writes identical bytes on
every run, because the file it copies never changes.
"""

import hashlib
import os
import struct
import sys
import zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def check_png(data: bytes) -> tuple[int, int]:
    """Validate the PNG structure; return (width, height)."""
    if len(data) < 8 or data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    if len(data) > MAX_BYTES:
        raise ValueError(f"file is {len(data)} bytes, over the 1 MiB limit")
    pos = 8
    width = height = None
    seen_iend = False
    while pos + 8 <= len(data):
        (length,) = struct.unpack(">I", data[pos:pos + 4])
        ctype = data[pos + 4:pos + 8]
        end = pos + 12 + length
        if end > len(data):
            raise ValueError(f"chunk {ctype!r} runs past the end of file")
        chunk = data[pos + 4:end - 4]
        (stored_crc,) = struct.unpack(">I", data[end - 4:end])
        if zlib.crc32(chunk) & 0xFFFFFFFF != stored_crc:
            raise ValueError(f"chunk {ctype!r} has a bad checksum")
        if ctype == b"IHDR":
            width, height = struct.unpack(">II", chunk[4:12])
            if width > MAX_SIDE or height > MAX_SIDE:
                raise ValueError(f"image is {width}x{height}, over 1024x1024")
        if ctype == b"IEND":
            seen_iend = True
            if end != len(data):
                raise ValueError("trailing bytes after IEND")
            break
        pos = end
    if width is None:
        raise ValueError("no IHDR chunk found")
    if not seen_iend:
        raise ValueError("no IEND chunk found")
    return width, height


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    data = SOURCE.read_bytes()
    width, height = check_png(data)
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    target.write_bytes(data)
    digest = hashlib.sha256(data).hexdigest()
    print(f"entry.png: {width}x{height}, {len(data)} bytes, "
          f"sha256 {digest}")
    print(f"wrote {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
