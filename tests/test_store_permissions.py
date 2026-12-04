import os
import stat
import tempfile
import unittest
from pathlib import Path

from brain.core import Brain, initialize, write


def mode(path):
    return stat.S_IMODE(path.stat().st_mode)


class StorePermissionTests(unittest.TestCase):
    def setUp(self):
        self.base = Path(tempfile.mkdtemp())
        self.old_umask = os.umask(0o022)

    def tearDown(self):
        os.umask(self.old_umask)

    def test_written_files_are_owner_only_under_permissive_umask(self):
        target = self.base / 'nested' / 'value.json'
        write(target, {'a': 1})
        self.assertEqual(mode(target), 0o600)
        self.assertEqual(mode(target.parent), 0o700)

    def test_initialize_tightens_an_existing_open_store_folder(self):
        root = self.base / 'store'
        root.mkdir(mode=0o755)
        os.chmod(root, 0o755)
        initialize(root)
        self.assertEqual(mode(root), 0o700)
        for name in ('projects', 'shared', 'archives'):
            self.assertEqual(mode(root / name), 0o700)
        for name in ('config.json', 'registry.json'):
            self.assertEqual(mode(root / name), 0o600)

    def test_ingested_snapshots_are_owner_only(self):
        source = self.base / 'source'
        source.mkdir()
        (source / 'README.md').write_text('# Decision: use SQLite\n')
        initialize(self.base / 'store')
        brain = Brain(self.base / 'store')
        brain.ingest(source)
        files = [p for p in (self.base / 'store' / 'projects').rglob('*') if p.is_file()]
        self.assertTrue(files)
        for path in files:
            with self.subTest(path=path.name):
                self.assertEqual(mode(path) & 0o077, 0)


if __name__ == '__main__':
    unittest.main()
