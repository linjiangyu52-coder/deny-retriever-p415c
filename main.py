#!/usr/bin/env python3
"""Please Do Not Touch the Artwork.

Entry for make.fun's "Deny Everything: The Golden Retriever Sofa
Cushion Contest": a golden retriever exhibits the sofa cushion he
absolutely did not explode, behind a velvet rope, wearing a bow tie
and a wig made of the evidence.

The artwork ships next to this script as ``artwork.jpg``. Running the
script validates it against every contest limit (complete JPEG,
at most 1 MiB, at most 1024x1024) and writes it atomically to
``/output/entry.png``; the contest accepts PNG or JPEG bytes there.
Set ``OUTPUT_DIR`` to redirect the output for local testing.
"""

from __future__ import annotations

import os
import struct
import sys
import tempfile
from pathlib import Path

MAX_BYTES = 1024 * 1024  # contest cap: 1 MiB
MAX_SIDE = 1024  # contest cap: 1024x1024 pixels

# Start-of-frame markers that carry the image dimensions. Excludes
# DHT (0xC4), JPG (0xC8) and DAC (0xCC), which share the 0xCx range.
SOF_MARKERS = {
    0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
    0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF,
}
# Markers with no length-prefixed payload.
STANDALONE_MARKERS = {0x01, *range(0xD0, 0xDA)}


def jpeg_dimensions(data: bytes) -> tuple[int, int]:
    """Walk the JPEG marker segments and return (width, height).

    Raises ValueError on anything structurally wrong, so a truncated
    or mislabelled file is caught before it reaches the judges.
    """
    if len(data) < 4 or data[0] != 0xFF or data[1] != 0xD8:
        raise ValueError("artwork does not start with a JPEG SOI marker")
    if data[-2:] != b"\xff\xd9":
        raise ValueError("artwork does not end with a JPEG EOI marker")

    pos = 2
    while pos < len(data) - 1:
        if data[pos] != 0xFF:
            raise ValueError(f"expected marker at byte {pos}")
        marker = data[pos + 1]
        while marker == 0xFF:  # fill bytes before a marker
            pos += 1
            marker = data[pos + 1]
        if marker == 0xDA:  # start of scan: entropy data follows
            break
        if marker in STANDALONE_MARKERS:
            pos += 2
            continue
        if pos + 4 > len(data):
            raise ValueError("truncated JPEG segment header")
        (segment_length,) = struct.unpack_from(">H", data, pos + 2)
        if segment_length < 2 or pos + 2 + segment_length > len(data):
            raise ValueError("JPEG segment overruns the file")
        if marker in SOF_MARKERS:
            if segment_length < 7:
                raise ValueError("short start-of-frame segment")
            height, width = struct.unpack_from(">HH", data, pos + 5)
            if width == 0 or height == 0:
                raise ValueError("JPEG reports a zero dimension")
            return width, height
        pos += 2 + segment_length
    raise ValueError("no start-of-frame segment found; not a usable JPEG")


def load_artwork(path: Path) -> bytes:
    """Read *path* and confirm it meets every contest limit."""
    if not path.is_file():
        raise FileNotFoundError(f"artwork not found: {path}")
    data = path.read_bytes()
    if not data:
        raise ValueError(f"artwork is empty: {path}")
    if len(data) > MAX_BYTES:
        raise ValueError(
            f"artwork is {len(data)} bytes, over the {MAX_BYTES}-byte cap"
        )
    width, height = jpeg_dimensions(data)
    if width > MAX_SIDE or height > MAX_SIDE:
        raise ValueError(
            f"artwork is {width}x{height}, over the "
            f"{MAX_SIDE}x{MAX_SIDE} cap"
        )
    return data


def write_atomically(data: bytes, destination: Path) -> None:
    """Write *data* to *destination* via a temp file in the same dir,
    so a crash mid-write never leaves a half-written entry behind."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(
        dir=destination.parent, prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp_name, destination)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise


def main() -> int:
    here = Path(__file__).resolve().parent
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination = output_dir / "entry.png"
    try:
        data = load_artwork(here / "artwork.jpg")
        write_atomically(data, destination)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    width, height = jpeg_dimensions(data)
    print(f"wrote {destination} ({width}x{height} JPEG, {len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
