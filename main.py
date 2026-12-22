#!/usr/bin/env python3
"""Write the entry picture to /output/entry.png.

The picture (entry.jpg, shipped in this repository) is one square
1024x1024 image: a small orange tabby in a tiny teal uniform vest and
blank name tag, working the 3 a.m. shift behind a convenience-store
checkout counter, one paw on the barcode scanner, half-lidded like a
tired professional. The gate accepts a whole PNG or JPEG at
/output/entry.png, at most 1 MiB and 1024 by 1024 pixels; the shipped
JPEG is copied there unchanged. No network, no dependencies.
"""

import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.jpg"
    data = source.read_bytes()
    if not data.startswith(b"\xff\xd8") or not data.endswith(b"\xff\xd9"):
        raise SystemExit("entry.jpg is not a whole JPEG")
    if len(data) > 1_048_576:
        raise SystemExit("entry.jpg exceeds the 1 MiB gate")
    output = Path("/output/entry.png")
    output.parent.mkdir(parents=True, exist_ok=True)
    # Copy the exact shipped bytes so the judged picture is byte-for-byte
    # the 1024x1024 image in this repository, with no re-encoding loss.
    shutil.copyfile(source, output)
    if output.stat().st_size != len(data):
        raise SystemExit("copied picture size mismatch")


if __name__ == "__main__":
    main()
