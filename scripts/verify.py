#!/usr/bin/env python3
"""Read-only config integrity and optional exact XBE/loader identity checks.

Standard library only. Never patches, renames, uploads or executes input files.
"""
import argparse
import hashlib
import json
from pathlib import Path
import struct
import sys

ROOT = Path(__file__).resolve().parents[1]
CONFIG_NAME = "55530001_402B6C596A7E04A0.bin"
CONFIG_SHA = "542561b5102f1a894cb4ecd01702e993d3d5586d753f6b4a83df37d346b22f2a"
XBE_SHA = "c61dc8ccccb7c4c85f6dc7cb828c34fc0d3cdc1a00e1a20f912e0f0688d75253"
LOADER_SHA = "a35ae948f5d57fb27c2fc55d34fc43b009aea9ac733c0f858bd4730bd73a6f62"


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def config_check():
    path = ROOT / "Configs" / CONFIG_NAME
    data = path.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    if len(data) != 136 or digest != CONFIG_SHA:
        raise ValueError("Config is not the reviewed 136-byte PAL payload")
    fields = struct.unpack(">34I", data)
    patches = [list(fields[i:i + 3]) for i in range(14, 26, 3)]
    expected = [[0xDF9E0 + i, 1, value]
                for i, value in enumerate((0xB0, 0x01, 0xC3, 0x90))]
    if patches != expected or fields[6] != 4:
        raise ValueError("Unexpected config patch entries")
    manifest = (ROOT / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines()
    if manifest != [CONFIG_SHA + "  Configs/" + CONFIG_NAME]:
        raise ValueError("Config checksum manifest differs from the reviewed release")
    return {"result": "PASS", "file": CONFIG_NAME, "bytes": len(data),
            "sha256": digest, "patches": 4}


def xbe_check(path):
    data = path.read_bytes()
    if len(data) < 0x124 or data[:4] != b"XBEH":
        raise ValueError("Input is not a valid XBE header")
    base = struct.unpack_from("<I", data, 0x104)[0]
    certificate = struct.unpack_from("<I", data, 0x118)[0] - base
    if certificate < 0 or certificate + 12 > len(data):
        raise ValueError("XBE certificate address is outside the input file")
    title_id = f"{struct.unpack_from('<I', data, certificate + 8)[0]:08X}"
    identifier = data[8:16].hex().upper()
    digest = hashlib.sha256(data).hexdigest()
    matches = (title_id == "55530001" and identifier == "402B6C596A7E04A0"
               and digest == XBE_SHA)
    return {"result": "PASS" if matches else "UNVERIFIED_BUILD",
            "title_id": title_id, "filename_identifier": identifier,
            "sha256": digest, "exact_tested_build": matches}


def loader_check(path):
    size = path.stat().st_size
    digest = sha256(path)
    matches = size == 663552 and digest == LOADER_SHA
    return {"result": "PASS" if matches else "UNVERIFIED_LOADER",
            "bytes": size, "sha256": digest, "exact_tested_loader": matches}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--xbe", type=Path, help="Your extracted default.xbe; read only")
    parser.add_argument("--loader", type=Path, help="Your separately obtained config loader; read only")
    args = parser.parse_args()
    try:
        report = {"config": config_check()}
        if args.xbe:
            report["xbe"] = xbe_check(args.xbe)
        if args.loader:
            report["loader"] = loader_check(args.loader)
    except (OSError, ValueError, struct.error) as error:
        print("Verification failed: " + str(error), file=sys.stderr)
        return 1
    print(json.dumps(report, indent=2))
    if any(item["result"] != "PASS" for item in report.values()):
        print("A supplied dependency/build is unverified. Keep it unchanged and consult the version guide.", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
