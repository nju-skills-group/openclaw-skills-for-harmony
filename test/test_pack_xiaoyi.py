import hashlib
import importlib.util
import io
import json
from pathlib import Path
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location('pack_xiaoyi', ROOT / 'tools' / 'pack-xiaoyi.py')
PACK = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(PACK)


class XiaoyiTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.slug = 'demo-skill'
        self.candidate = self.root / 'candidates' / 'xiaoyi-platform' / self.slug
        self.payload = self.candidate / 'package'
        self.payload.mkdir(parents=True)
        (self.candidate / 'evidence').mkdir()
        for rel in ('README.md', 'SOURCE.md', 'LICENSE', 'evidence/verification.md'):
            (self.candidate / rel).write_text('synthetic fixture', encoding='utf-8')
        (self.payload / 'SKILL.md').write_bytes(b'---\nname: demo-skill\ndescription: Demo\nlicense: MIT-0\n---\n\nExample.\n')
        (self.payload / 'module.json').write_bytes(b'{"version":"0.1.0"}\n')
        self.manifest = {'schema_version': 1, 'type': 'xiaoyi-platform', 'status': 'candidate', 'slug': self.slug, 'version': '0.1.0', 'license': 'MIT-0'}
        self.rehash()

    def rehash(self):
        self.manifest['files'] = {name: {'bytes': len(b), 'sha256': hashlib.sha256(b).hexdigest()} for name in PACK.RUNTIME for b in [(self.payload / name).read_bytes()]}
        (self.candidate / 'manifest.json').write_text(json.dumps(self.manifest), encoding='utf-8')

    def test_archive_deterministic_and_exact(self):
        version, data = PACK.load_package(self.root, self.slug, candidate=True)
        self.assertEqual(version, '0.1.0')
        archive = PACK.archive_bytes(self.slug, data)
        self.assertEqual(archive, PACK.archive_bytes(self.slug, data))
        with zipfile.ZipFile(io.BytesIO(archive)) as z:
            self.assertEqual(z.namelist(), ['demo-skill/SKILL.md', 'demo-skill/module.json'])
            self.assertEqual(z.read('demo-skill/SKILL.md'), data['SKILL.md'])
            self.assertIsNone(z.testzip())

    def test_default_cannot_pack_candidate(self):
        with self.assertRaisesRegex(ValueError, 'Missing regular directory'):
            PACK.load_package(self.root, self.slug)

    def test_status_mismatch(self):
        self.manifest['status'] = 'published'
        self.rehash()
        with self.assertRaisesRegex(ValueError, 'status'):
            PACK.load_package(self.root, self.slug, candidate=True)

    def test_invalid_slug(self):
        for name in ('../bad', 'a/b', 'a--b', 'A', 'a' * 65):
            with self.subTest(name=name), self.assertRaisesRegex(ValueError, 'Invalid Skill name'):
                PACK.load_package(self.root, name, candidate=True)

    def test_tampered_file(self):
        (self.payload / 'SKILL.md').write_bytes(b'changed')
        with self.assertRaisesRegex(ValueError, 'hash/size mismatch'):
            PACK.load_package(self.root, self.slug, candidate=True)

    def test_extra_payload(self):
        (self.payload / 'secret.txt').write_text('synthetic extra', encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'unexpected or missing runtime files'):
            PACK.load_package(self.root, self.slug, candidate=True)

    def test_module_version_mismatch_even_with_matching_hash(self):
        (self.payload / 'module.json').write_bytes(b'{"version":"1.0.0"}\n')
        self.rehash()
        with self.assertRaisesRegex(ValueError, 'matching version'):
            PACK.load_package(self.root, self.slug, candidate=True)

    def test_frontmatter_name_mismatch_even_with_matching_hash(self):
        skill = self.payload / 'SKILL.md'
        skill.write_bytes(skill.read_bytes().replace(b'name: demo-skill', b'name: other-skill'))
        self.rehash()
        with self.assertRaisesRegex(ValueError, 'name mismatch'):
            PACK.load_package(self.root, self.slug, candidate=True)

    def test_symlink_payload_rejected(self):
        skill = self.payload / 'SKILL.md'
        outside = self.root / 'outside.md'
        skill.rename(outside)
        try:
            skill.symlink_to(outside)
        except OSError:
            self.skipTest('Symlinks unavailable on this platform')
        with self.assertRaisesRegex(ValueError, 'Symlink rejected'):
            PACK.load_package(self.root, self.slug, candidate=True)

    def test_refuses_overwrite(self):
        out = self.root / 'output.zip'
        PACK.write_archive(out, b'first')
        with self.assertRaises(FileExistsError):
            PACK.write_archive(out, b'second')
        self.assertEqual(out.read_bytes(), b'first')

    def test_real_published_fixed_blobs(self):
        slug = 'release-notes-generator'
        version, files = PACK.load_package(ROOT, slug)
        self.assertEqual(version, '0.1.0')
        expected = {'SKILL.md': '78300fc892cef36ad1bae41e73efae942de57366', 'module.json': '6a3252ea8dfb45eb34284a133945256ab8979e74'}
        for name, data in files.items():
            self.assertEqual(hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest(), expected[name])
        self.assertFalse((ROOT / 'candidates' / 'xiaoyi-platform' / slug).exists())
        with self.assertRaisesRegex(ValueError, 'Missing regular directory'):
            PACK.load_package(ROOT, slug, candidate=True)
        self.assertEqual(hashlib.sha256(PACK.archive_bytes(slug, files)).hexdigest(),
                         'b268733213eae43eb0dea805fe649b047f5db589ed123d79880fb56d87e34634')
        cases = (ROOT / 'skills' / slug / 'tests' / 'cases.json').read_bytes()
        self.assertEqual(hashlib.sha1(b'blob '+str(len(cases)).encode()+b'\0'+cases).hexdigest(), '00c1227b2fa51b937a927659bce38c88b2f1a623')
        self.assertEqual([x['id'] for x in json.loads(cases)], [f'T{i:02}' for i in range(1, 10)])


if __name__ == '__main__':
    unittest.main()
