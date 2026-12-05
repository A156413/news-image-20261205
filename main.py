#!/usr/bin/env python3
"""news-image entrypoint: validate and copy the committed poster.

Reads entry.png next to this file, validates that it is a real
1024x1024 PNG poster (magic bytes, IHDR dimensions and colour type,
IEND trailer), then copies it byte-for-byte to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png).

Pure Python standard library only. Exit 0 on success, non-zero
with a clear error message on bad input.
"""

import os
import struct
import sys
import zlib
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
ACCEPTED_COLOUR_TYPES = {2, 3, 6}


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    return 1


def main():
    here = Path(__file__).resolve().parent
    source = here / "entry.png"

    try:
        data = source.read_bytes()
    except OSError as exc:
        return fail(f"cannot read {source}: {exc}")

    if len(data) < 8 or data[:8] != PNG_MAGIC:
        return fail("entry.png is not a PNG file (bad magic bytes)")

    if len(data) < 8 + 8 + 13 + 4:
        return fail("entry.png is too short to contain an IHDR chunk")

    ihdr_len = struct.unpack(">I", data[8:12])[0]
    ihdr_type = data[12:16]
    if ihdr_type != b"IHDR" or ihdr_len != 13:
        return fail("first chunk is not a 13-byte IHDR chunk")

    # CRC32 over the IHDR chunk type + data must match the stored CRC,
    # so a corrupted header is rejected instead of silently copied.
    stored_crc = struct.unpack(">I", data[29:33])[0]
    actual_crc = zlib.crc32(data[12:29]) & 0xFFFFFFFF
    if stored_crc != actual_crc:
        return fail(
            f"IHDR CRC mismatch: stored 0x{stored_crc:08x}, "
            f"computed 0x{actual_crc:08x}"
        )

    width, height, bit_depth, colour_type = struct.unpack(
        ">IIBB", data[16:26]
    )
    if width != EXPECTED_WIDTH or height != EXPECTED_HEIGHT:
        return fail(
            f"IHDR dimensions are {width}x{height}, "
            f"expected {EXPECTED_WIDTH}x{EXPECTED_HEIGHT}"
        )
    if colour_type not in ACCEPTED_COLOUR_TYPES:
        return fail(
            f"IHDR colour type is {colour_type}, "
            f"expected one of {sorted(ACCEPTED_COLOUR_TYPES)}"
        )

    if len(data) < 12 or data[-12:-8] != b"\x00\x00\x00\x00":
        return fail("entry.png has no proper IEND trailer")
    if data[-8:-4] != b"IEND":
        return fail("entry.png has no proper IEND trailer")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_path = Path(output_dir) / "entry.png"
    try:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_bytes(data)
        os.chmod(output_path, 0o644)
    except OSError as exc:
        return fail(f"cannot write {output_path}: {exc}")

    print(f"wrote {output_path} ({len(data)} bytes, {width}x{height})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
