"""Verify the shipped and rebuilt runtimes against the upstream receipt."""
from package import store_member, STORE_VERSION, STORE_GOOGLE
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
from zipfile import ZipFile

root = Path(__file__).resolve().parent
def digest(data):
    return hashlib.sha256(data).hexdigest()

def check(ok, context):
    if not ok:
        raise ValueError(context)

receipt = json.loads((root / 'build-receipt.json').read_bytes())
expected = {item['path']: item['sha256'] for item in receipt['members']}
check(len(expected) == len(receipt['members']), 'duplicate receipt entry')
for folder in ('extension', 'dist/unpacked'):
    base = root / folder
    files = list(base.rglob('*'))
    check(not any(p.is_symlink() for p in files), folder)
    check({p.relative_to(base).as_posix(): digest(p.read_bytes())
           for p in files if p.is_file()} == expected, folder)
sha, name = (root / 'SHA256SUMS').read_text().split()
dev = root / 'dist' / f"redown-mini-{receipt['version']}-unpacked.zip"
store = root / 'dist' / name
for file in (dev, store):
    baseline = json.loads((root / 'src/manifest.json').read_bytes())
    if file == store:
        del baseline['key']
        baseline['version'] = STORE_VERSION
        baseline['oauth2']['client_id'] = STORE_GOOGLE
        check(name == f'ReDown-{STORE_VERSION}-store.zip', name)
        check(digest(file.read_bytes()) == sha, file)
    else:
        check(digest(file.read_bytes()) == 'a8afff32bb3309bf0792a1970bff05de040dd822b49de7d44c1cd18a66d8c5d0', file)
    with ZipFile(file) as z:
        check(z.namelist() == list(expected), 'file order or inventory')
        for entry in z.infolist():
            path = PurePosixPath(entry.filename)
            check(not path.is_absolute() and '..' not in path.parts and
                  '\\' not in entry.filename and entry.external_attr >> 16 == 0o100644, path)
            data = z.read(entry)
            if file == store:
                original = (root / 'extension' / entry.filename).read_bytes()
                check(data == store_member(entry.filename, original), path)
            else:
                check(digest(data) == expected[entry.filename], path)
            if path.suffix in {'.html','.mjs','.json','.css','.svg'}:
                check(not re.search(rb'BEGIN (?:RSA |EC )?PRIVATE KEY|(?:sk|rk)_(?:live|test)_\w{8,}|whsec_\w{8,}|\beval\s*\(|new Function\s*\(|<script[^>]*src=["\x27]https?://', data), path)
        manifest = json.loads(z.read('manifest.json'))
        check(manifest == baseline, 'manifest')
        check(manifest['version'] == (STORE_VERSION if file == store else receipt['version']), 'version')
print(len(expected), 'members verified', sha)
