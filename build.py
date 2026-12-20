#!/usr/bin/env python3
"""Rebuild the distributed HEXMask Static cursor files from editable PNGs."""
import argparse
from pathlib import Path
import hashlib
import json
from PIL import Image

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("edition", choices=("essential", "frost"))
    p.add_argument("output", type=Path, help="new output directory")
    p.add_argument("--verify", action="store_true", help="require exact distributed file hashes")
    a = p.parse_args()
    src = Path(__file__).resolve().parent / a.edition
    manifest = json.loads((src / "manifest.json").read_text())
    a.output.mkdir()
    for member, item in manifest.items():
        dest = a.output / member
        dest.parent.mkdir(parents=True, exist_ok=True)
        if "metadata" in item:
            data = (src / "metadata" / item["metadata"]).read_bytes()
        else:
            buf = bytearray(bytes.fromhex(item["header"]))
            for f in item["frames"]:
                buf += bytes.fromhex(f["prefix"])
                with Image.open(src / "frames" / (f["png"] + ".png")) as im:
                    im = im.convert("RGBA")
                    if im.size != tuple(f["size"]):
                        raise SystemExit(f"Invalid frame size: {member}")
                    buf += im.tobytes("raw", "BGRA", 0, f["orientation"])
                buf += bytes.fromhex(f["suffix"])
            data = bytes(buf)
        if a.verify and hashlib.sha256(data).hexdigest() != item["sha256"]:
            raise SystemExit(f"Hash mismatch: {member}")
        dest.write_bytes(data)
    print(f"Rebuilt {len(manifest)} files" + ("; all hashes matched." if a.verify else "."))

if __name__ == "__main__":
    main()
