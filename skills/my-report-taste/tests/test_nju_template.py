import hashlib
import importlib.util
import io
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

SKILL = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('nju_prepare', SKILL / 'assets/GRD-011/prepare.py')
prepare = importlib.util.module_from_spec(spec)
spec.loader.exec_module(prepare)


class NjuTemplateTests(unittest.TestCase):
    def test_offline_preparation_keeps_theme_and_sources(self):
        fixture = b'fixture image bytes'
        manifest = {'files': {'image.png': hashlib.sha256(fixture).hexdigest()}}
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            upstream = base / 'upstream'
            upstream.mkdir()
            (upstream / 'image.png').write_bytes(fixture)
            destination = base / 'talk'
            with patch.object(prepare, 'MANIFEST', manifest):
                prepare.prepare(destination, upstream)
            self.assertEqual((destination / 'image.png').read_bytes(), fixture)
            self.assertEqual((destination / 'nju.sty').read_bytes(),
                             (prepare.SOURCE / 'nju.sty').read_bytes())
            self.assertTrue((destination / 'research-demo.tex').is_file())
            self.assertTrue((destination / 'slides/04-algorithm.tex').is_file())
            self.assertTrue((destination / 'LICENSE').is_file())

    def test_existing_destination_is_preserved_without_network(self):
        with tempfile.TemporaryDirectory() as tmp:
            destination = Path(tmp) / 'talk'
            destination.mkdir()
            marker = destination / 'notes.txt'
            marker.write_text('existing work')
            with patch.object(prepare, 'urlopen') as network:
                with self.assertRaisesRegex(ValueError, 'Existing destination'):
                    prepare.prepare(destination)
                network.assert_not_called()
            self.assertEqual(marker.read_text(), 'existing work')

    def test_bad_hash_leaves_no_project(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            (base / 'image.png').write_bytes(b'changed bytes')
            with patch.object(prepare, 'MANIFEST', {'files': {'image.png': '0' * 64}}):
                with self.assertRaisesRegex(ValueError, 'SHA-256 mismatch'):
                    prepare.prepare(base / 'talk', base)
            self.assertFalse((base / 'talk').exists())

    def test_remote_read_is_pinned_bounded_and_verified(self):
        fixture = b'image fixture'
        with patch.object(prepare, 'urlopen', return_value=io.BytesIO(fixture)) as network:
            self.assertEqual(prepare.asset_bytes('njusme.png', hashlib.sha256(fixture).hexdigest(), None), fixture)
            network.assert_called_once_with(prepare.RAW_BASE + 'njusme.png', timeout=30)
        with patch.object(prepare, 'MAX_ASSET_BYTES', 4):
            with patch.object(prepare, 'urlopen', return_value=io.BytesIO(fixture)):
                with self.assertRaisesRegex(ValueError, 'size limit'):
                    prepare.asset_bytes('njusme.png', hashlib.sha256(fixture).hexdigest(), None)

    def test_reuse_verified_downloads_after_interruption(self):
        payloads = {'first.png': b'one', 'second.pdf': b'two'}
        files = {name: hashlib.sha256(data).hexdigest() for name, data in payloads.items()}

        with tempfile.TemporaryDirectory() as tmp, patch.object(prepare, 'MANIFEST', {'files': files}):
            root = Path(tmp)
            cache = root / 'cache'
            replies = [io.BytesIO(b'one'), OSError('offline')]
            with patch.object(prepare, 'urlopen', side_effect=replies):
                with self.assertRaisesRegex(OSError, 'offline'):
                    prepare.prepare(root / 'first', cache_dir=cache)
            self.assertFalse((root / 'first').exists())
            with patch.object(prepare, 'urlopen', return_value=io.BytesIO(b'two')) as network:
                prepare.prepare(root / 'first', cache_dir=cache)
                network.assert_called_once_with(prepare.RAW_BASE + 'second.pdf', timeout=30)
            with patch.object(prepare, 'urlopen') as network:
                prepare.prepare(root / 'second', cache_dir=cache)
                network.assert_not_called()
            for name, data in payloads.items():
                self.assertEqual((root / 'second' / name).read_bytes(), data)

    def test_invalid_cache_refetches_and_rejects_bad_download(self):
        data = b'original'
        sha = hashlib.sha256(data).hexdigest()
        files = {'image.png': sha}
        with tempfile.TemporaryDirectory() as tmp, patch.object(prepare, 'MANIFEST', {'files': files}):
            root = Path(tmp)
            cache = root / 'cache'
            cache.mkdir()
            (cache / sha).write_bytes(b'corrupt')
            with patch.object(prepare, 'urlopen', return_value=io.BytesIO(b'bad')):
                with self.assertRaisesRegex(ValueError, 'SHA-256 mismatch'):
                    prepare.prepare(root / 'bad', cache_dir=cache)
            self.assertFalse((root / 'bad').exists())
            self.assertEqual((cache / sha).read_bytes(), b'corrupt')
            with patch.object(prepare, 'urlopen', return_value=io.BytesIO(data)) as network:
                prepare.prepare(root / 'fresh', cache_dir=cache)
                network.assert_called_once_with(prepare.RAW_BASE + 'image.png', timeout=30)
            self.assertEqual((cache / sha).read_bytes(), data)

    def test_cache_cannot_create_the_destination_or_modify_skill(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(prepare, 'urlopen') as network:
            dest = Path(tmp) / 'talk'
            for cache in (dest, dest / 'cache', SKILL / 'cache'):
                with self.assertRaisesRegex(ValueError, 'cache outside'):
                    prepare.prepare(dest, cache_dir=cache)
            self.assertFalse(dest.exists())
            network.assert_not_called()

    def test_destination_inside_skill_is_rejected_before_network(self):
        with patch.object(prepare, 'urlopen') as network:
            with self.assertRaisesRegex(ValueError, 'outside the installed skill'):
                prepare.prepare(SKILL / 'nju-test-project')
            network.assert_not_called()


if __name__ == '__main__':
    unittest.main()
