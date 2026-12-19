"""Supplement verify.py with static checks on the actual candidate ZIP."""
import base64
from hashlib import sha256
import json
from pathlib import Path
import posixpath
import re
from zipfile import ZipFile

root = Path(__file__).resolve().parents[1]
digest, filename = (root/'SHA256SUMS').read_text().split()
if sha256((root/'dist'/filename).read_bytes()).hexdigest() != digest:
    raise ValueError('Wrong release ZIP')
with ZipFile(root/'dist'/filename) as archive:
    names = set(archive.namelist())
    manifest = json.loads(archive.read('manifest.json'))
    development = json.loads((root/'extension/manifest.json').read_bytes())
    key = sha256(base64.b64decode(development.pop('key'))).hexdigest()[:32]
    extension_id = key.translate(str.maketrans('0123456789abcdef', 'abcdefghijklmnop'))
    development['version'] = '0.1.18.45'
    development['oauth2']['client_id'] = '763628402500-27h3tmrh0mkb0vdb7cl6ch1fqpj9efgc.apps.googleusercontent.com'
    onedrive = archive.read('onedrive.mjs')
    if (b"d4af4281-841f-4fde-93a5-39aab8396d14" not in onedrive
            or b"neghnokjlfnhcmhphbomgfpndfdefekc" not in onedrive):
        raise ValueError('Wrong OneDrive Store identity')
    if 'key' in manifest or manifest != development:
        raise ValueError('Unexpected Store manifest')
    if extension_id != 'ajppphdiamdobknpamcheohmdbdbeoal' or manifest['manifest_version'] != 3:
        raise ValueError('Identity or manifest version')
    if set(manifest['oauth2']['scopes']) != {'https://www.googleapis.com/auth/drive.'+s for s in ('file','appdata')}:
        raise ValueError('Unexpected scopes')
    assets = set(manifest['icons'].values()) | set(manifest['action']['default_icon'].values())
    assets.update([manifest['background']['service_worker'], manifest['side_panel']['default_path']])
    patterns = {
        '.mjs': r'''(?:from|import)\s*['"]([^'"]+)['"]''',
        '.html': r'''(?:src|href)=["']([^'"]+)["']''',
        '.css': r'''url\(['"]?([^"')]+)''',
    }
    for name in sorted(names):
        suffix = Path(name).suffix
        if suffix not in {'.mjs','.html','.json','.css','.svg','.png','.ttf','.txt'}:
            raise ValueError(name)
        if suffix in {'.png','.ttf'}:
            continue
        content = archive.read(name).decode()
        if re.search(r'\beval\s*\(|\bFunction\s*\(|\bimport\s*\(|WebAssembly|<script[^>]*https?://|BEGIN [A-Z ]*PRIVATE KEY|AIza[\w-]{35}|ghp_\w{36}|https?://(?:localhost|127\.0\.0\.1)',content,re.I):
            raise ValueError('Review code or credential pattern in '+name)
        if suffix in patterns:
            for ref in re.findall(patterns[suffix],content):
                if ref.startswith(('https://','#')) and suffix=='.html':
                    continue
                assets.add(posixpath.normpath(posixpath.join(posixpath.dirname(name),ref.split('?')[0].split('#')[0])))
    if assets-names:
        raise ValueError(sorted(assets-names))
    print(filename,digest,"development ID",extension_id,manifest['version'])
    print(len(names),'members,',len(assets),'distinct manifest and static references checked')
