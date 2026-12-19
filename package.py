"""Create and independently verify the deterministic ReDown-Mini unpacked ZIP."""

from hashlib import sha256
import json
import os
from pathlib import Path
from tempfile import NamedTemporaryFile
from zipfile import ZIP_STORED, ZipFile, ZipInfo

DIST = Path(__file__).resolve().parent / "dist"


def digest(content):
    return sha256(content).hexdigest()


STORE_VERSION = "0.1.18.45"
STORE_GOOGLE = "763628402500-27h3tmrh0mkb0vdb7cl6ch1fqpj9efgc.apps.googleusercontent.com"
STORE_CLIENT = b"d4af4281-841f-4fde-93a5-39aab8396d14"
STORE_ID = b"neghnokjlfnhcmhphbomgfpndfdefekc"


def store_member(name, data):
    if name == "manifest.json":
        manifest = json.loads(data)
        del manifest["key"]
        manifest["version"] = STORE_VERSION
        manifest["oauth2"]["client_id"] = STORE_GOOGLE
        return (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode()
    if name in ("onedrive.mjs", "shelf.mjs", "observation.html"):
        replacements = [(b"ajppphdiamdobknpamcheohmdbdbeoal", STORE_ID)]
        if name == "onedrive.mjs":
            replacements.append((b"a8e034a8-6462-4022-b3f3-a79ffb6b1b84", STORE_CLIENT))
        for original, replacement in replacements:
            if data.count(original) != 1:
                raise ValueError("Unexpected OneDrive configuration in " + name)
            data = data.replace(original, replacement)
    return data


def package(store=False):
    receipt = json.loads((DIST / "build-receipt.json").read_bytes())
    members = receipt["members"]
    expected = {row["path"]: row for row in members}
    source = DIST / "unpacked"
    paths = list(source.rglob("*"))
    actual = {path.relative_to(source).as_posix() for path in paths if path.is_file()}
    if any(path.is_symlink() for path in paths) or len(expected) != len(members) or set(expected) != actual:
        raise ValueError("Unexpected or missing member")
    target = DIST / ("redown-mini-" + receipt["version"] + "-unpacked.zip")
    if store:
        target = DIST / f"ReDown-{STORE_VERSION}-store.zip"
    with NamedTemporaryFile(dir=DIST, delete=False) as handle:
        stage = Path(handle.name)
    try:
        with ZipFile(stage, "w", compression=ZIP_STORED) as archive:
            for name, row in expected.items():
                path = source / name
                if path.is_symlink() or not path.is_file() or (
                    os.name != "nt" and path.stat().st_mode & 0o777 != 0o644):
                    raise ValueError("Unexpected member type or mode: " + name)
                data = path.read_bytes()
                if len(data) != row["bytes"] or digest(data) != row["sha256"]:
                    raise ValueError("Build receipt differs: " + name)
                if store:
                    data = store_member(name, data)
                    row = dict(row, sha256=digest(data))
                    expected[name] = row
                info = ZipInfo(name, (1980, 1, 1, 0, 0, 0))
                info.create_system = 3
                info.external_attr = 0o100644 << 16
                archive.writestr(info, data)
        with ZipFile(stage) as archive:
            if archive.namelist() != list(expected) or archive.testzip() is not None:
                raise ValueError("ZIP integrity failed")
            for name, row in expected.items():
                if digest(archive.read(name)) != row["sha256"] or archive.getinfo(name).external_attr >> 16 != 0o100644:
                    raise ValueError("ZIP member mismatch: " + name)
        stage.chmod(0o644)
        stage.replace(target)
    finally:
        stage.unlink(missing_ok=True)
    print(json.dumps({"artifact": str(target), "bytes": target.stat().st_size, "sha256": digest(target.read_bytes()),
                      "sourceMembersSha256": receipt["membersSha256"]}, indent=2))


if __name__ == "__main__":
    package()
    package(store=True)
