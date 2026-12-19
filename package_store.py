"""Bind the accepted .43 ZIP to the assigned Store identity without editing development files."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZipInfo

DEV = "ajppphdiamdobknpamcheohmdbdbeoal"
STORE = "neghnokjlfnhcmhphbomgfpndfdefekc"
DIST = Path(__file__).resolve().parent / "dist"
BASE = DIST / "ReDown-0.1.18.43-store.zip"
DIGEST = "a6e39639594d4f41d5b48c8b174da118c334ba7e9a1e1d620b4e53b87816aca8"
VERSION = "0.1.18.44"
BINDINGS = {"onedrive.mjs", "shelf.mjs", "observation.html"}


def package(client, destination):
    if sha256(BASE.read_bytes()).hexdigest() != DIGEST:
        raise ValueError("Expected the accepted .43 Store ZIP")
    with ZipFile(BASE) as source, TemporaryDirectory(dir=destination) as tmp:
        manifest = json.loads(source.read("manifest.json"))
        if (not re.fullmatch(r"763628402500-[a-z0-9-]+\.apps\.googleusercontent\.com", client)
                or client == manifest["oauth2"]["client_id"]):
            raise ValueError("Supply the separate Store Chrome Extension client ID in the existing Google project")
        manifest["oauth2"]["client_id"] = client
        manifest["version"] = VERSION
        output = destination / f"ReDown-{VERSION}-store.zip"
        stage = Path(tmp) / output.name
        with ZipFile(stage, "w") as archive:
            for name in source.namelist():
                data = source.read(name)
                if name == "manifest.json":
                    data = (json.dumps(manifest, indent=2, ensure_ascii=False) + "\n").encode()
                elif name in BINDINGS:
                    if data.count(DEV.encode()) != 1:
                        raise ValueError(name)
                    data = data.replace(DEV.encode(), STORE.encode())
                info = ZipInfo(name)
                info.create_system = 3
                info.external_attr = 0o100644 << 16
                archive.writestr(info, data)
        with ZipFile(stage) as check:
            if check.testzip() or check.namelist() != source.namelist():
                raise ValueError("Invalid archive")
            for name in check.namelist():
                data = check.read(name)
                if name == "manifest.json":
                    if "key" in manifest or json.loads(data) != manifest:
                        raise ValueError(name)
                else:
                    if name in BINDINGS:
                        data = data.replace(STORE.encode(), DEV.encode())
                    if data != source.read(name):
                        raise ValueError(name)
        stage.replace(output)
        return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("google_client_id")
    path = package(parser.parse_args().google_client_id, DIST)
    print(sha256(path.read_bytes()).hexdigest(), path)
