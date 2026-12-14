#!/usr/bin/env python3
"""Import the approved Garden of Dew v1.0 PNGs without modifying any bytes."""
import argparse
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile

root = Path(__file__).resolve().parents[1]
target = root / "assets" / "garden-of-dew"
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("archive", type=Path, help="Approved RIFTLINGS_Garden_of_Dew_001-018_v1.0.zip")
args = parser.parse_args()
manifest = json.loads((target / "manifest.json").read_text(encoding="utf-8"))
verified = []
with ZipFile(args.archive) as z:
    for m in manifest["monsters"]:
        path = m["file"]
        raw = z.read(path)
        if hashlib.sha256(raw).hexdigest() != m["sha256"]:
            raise SystemExit(f"SHA-256 mismatch: {path}")
        if raw[:8] != b"\x89PNG\r\n\x1a\n":
            raise SystemExit(f"Not a PNG: {path}")
        dst = target / path
        if dst.exists() and dst.read_bytes() != raw:
            raise SystemExit(f"Refusing to overwrite a different file: {dst}")
        verified.append((dst, raw))
for dst, raw in verified:
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_bytes(raw)
print(f"Verified and imported {len(verified)} original PNGs.")
