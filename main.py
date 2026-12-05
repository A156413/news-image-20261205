#!/usr/bin/env python3
"""news-image entrypoint: validate the poster and publish it.

Reads entry.png sitting next to this script, checks that it is a
genuine 1024x1024 PNG (magic bytes, IHDR size and colour type, IHDR
CRC, and a proper IEND trailer), then copies it byte-for-byte to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png).

Standard library only. Exits 0 on success and non-zero with a clear
message on stderr when the input is not a valid poster.
"""

import os
import struct
import sys
import zlib
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
WANTED_WIDTH = 1024
WANTED_HEIGHT = 1024
# Truecolour, palette and truecolour-with-alpha are all acceptable
# for a poster; greyscale and other types are rejected.
ALLOWED_COLOUR_TYPES = frozenset((2, 3, 6))
MIN_PNG_SIZE = 8 + 12 + 13 + 4 + 12  # signature + IHDR + CRC + IEND


def die(message):
    print(f"error: {message}", file=sys.stderr)
    return 1


def main():
    here = Path(__file__).resolve().parent
    source = here / "entry.png"

    try:
        blob = source.read_bytes()
    except OSError as exc:
        return die(f"cannot read {source}: {exc}")

    if len(blob) < len(PNG_SIGNATURE) or blob[:8] != PNG_SIGNATURE:
        return die("entry.png is not a PNG file (bad magic bytes)")

    if len(blob) < MIN_PNG_SIZE:
        return die("entry.png is too short to hold an IHDR chunk and IEND")

    chunk_length = struct.unpack(">I", blob[8:12])[0]
    chunk_type = blob[12:16]
    if chunk_type != b"IHDR" or chunk_length != 13:
        return die("first chunk is not a 13-byte IHDR chunk")

    # The CRC stored after the IHDR data covers the chunk type plus
    # its data; a corrupted header must be rejected, not copied.
    stored_crc = struct.unpack(">I", blob[29:33])[0]
    computed_crc = zlib.crc32(blob[12:29]) & 0xFFFFFFFF
    if stored_crc != computed_crc:
        return die(
            f"IHDR CRC mismatch: stored 0x{stored_crc:08x}, "
            f"computed 0x{computed_crc:08x}"
        )

    width, height, bit_depth, colour_type = struct.unpack(">IIBB", blob[16:26])
    if width != WANTED_WIDTH or height != WANTED_HEIGHT:
        return die(
            f"IHDR dimensions are {width}x{height}, "
            f"expected {WANTED_WIDTH}x{WANTED_HEIGHT}"
        )
    if colour_type not in ALLOWED_COLOUR_TYPES:
        return die(
            f"IHDR colour type is {colour_type}, "
            f"expected one of {sorted(ALLOWED_COLOUR_TYPES)}"
        )
    if bit_depth != 8:
        return die(f"IHDR bit depth is {bit_depth}, expected 8")

    if len(blob) < 12 or blob[-12:-8] != b"\x00\x00\x00\x00":
        return die("entry.png has no proper IEND trailer")
    if blob[-8:-4] != b"IEND":
        return die("entry.png has no proper IEND trailer")
    # The IEND chunk has a fixed CRC (crc32 of the four bytes "IEND");
    # checking it catches a truncated or corrupted trailer.
    iend_stored_crc = struct.unpack(">I", blob[-4:])[0]
    iend_computed_crc = zlib.crc32(b"IEND") & 0xFFFFFFFF
    if iend_stored_crc != iend_computed_crc:
        return die(
            f"IEND CRC mismatch: stored 0x{iend_stored_crc:08x}, "
            f"computed 0x{iend_computed_crc:08x}"
        )

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    target = Path(output_dir) / "entry.png"
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(blob)
        os.chmod(target, 0o644)
    except OSError as exc:
        return die(f"cannot write {target}: {exc}")

    print(f"wrote {target} ({len(blob)} bytes, {width}x{height})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
