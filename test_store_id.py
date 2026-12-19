from pathlib import Path
from tempfile import TemporaryDirectory
import json
import unittest
from zipfile import ZipFile
from package_store import BASE, DEV, STORE, package


class StoreIdentity(unittest.TestCase):
    def test_store_only(self):
        with TemporaryDirectory() as tmp, ZipFile(BASE) as original:
            before = json.loads(original.read('manifest.json'))
            for invalid in ('', 'wrong-project', before['oauth2']['client_id']):
                with self.assertRaises(ValueError):
                    package(invalid, Path(tmp))
            client = '763628402500-fixture.apps.googleusercontent.com'
            with ZipFile(package(client, Path(tmp))) as output:
                before['version'] = '0.1.18.44'
                before['oauth2']['client_id'] = client
                self.assertEqual(json.loads(output.read('manifest.json')), before)
                changed = {n for n in original.namelist() if original.read(n) != output.read(n)}
                self.assertEqual(changed, {'manifest.json', 'onedrive.mjs', 'shelf.mjs', 'observation.html'})
                for name in changed - {'manifest.json'}:
                    self.assertEqual(output.read(name), original.read(name).replace(DEV.encode(), STORE.encode()))
