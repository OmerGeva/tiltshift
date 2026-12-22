"""Provenance checks must run before an executable recipe is loaded."""
import copy
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'compiler'))
from provenance import audit, data_source, provenance, register, write_receipt


class SourceTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.city = self.root/'cities'/'test'
        self.folder = self.city/'landmarks'/'tower'
        self.folder.mkdir(parents=True)
        self.out = self.root/'tiles'/'test'
        (self.out/'landmarks').mkdir(parents=True)
        self.recipe = self.folder/'model.py'
        self.recipe.write_text("raise RuntimeError('do not execute')")
        (self.city/'city.json').write_text('{}')
        self.entry = dict(name="NYC", url="https://data.cityofnewyork.us/d/5zhs-2jue",
                          terms="NYC-Open-Data", termsUrl="https://www.nyc.gov/opendata/get-started/FAQs",
                          use="Roof height", sha256={"r.csv":"1"*64})
        doc = dict(version=1, city='test', checked='2025-12-01', datasets={'ny':self.entry},
                   scope="Reviewed geographic inputs for this example")
        for directory in (self.city,self.out):
            (directory/'source.json').write_text(json.dumps(doc))
        src = data_source(register(self.city),'ny','BIN 1016278','Roof line and elevation')
        self.record = dict(version=1,id='test/tower',license='MIT',origin='survey',checked='2025-12-01',
                           description='Original tower using an open survey.',sources=[src])
        self.save(self.record)
        self.item = dict(id='tower',file='landmarks/tower.bkm',overview='landmarks/tower-small.bkm')
        (self.out/'city.json').write_text(json.dumps(dict(landmarks=[self.item])))
        for key in ('file','overview'):
            (self.out/self.item[key]).write_bytes(key.encode())
        write_receipt(self.recipe,self.record,self.out,self.item)

    def save(self,doc):
        (self.folder/'source.json').write_text(json.dumps(doc))

    def check(self):
        return audit(True,self.root,self.root/'tiles')

    def test_audit_is_data_only(self):
        self.assertEqual(self.check(),1)

    def test_singular_file_required(self):
        (self.folder/'source.json').rename(self.folder/'sources.json')
        with self.assertRaisesRegex(ValueError,'source.json'):
            self.check()

    def test_fail_closed(self):
        for key,bad in [('terms','ODbL'),('terms','MIT'),('url','https://unreviewed.org/data'),
                        ('termsUrl','https://example.com'),('dataset','missing'),('record',''),
                        ('kind','reference'),('use','pending')]:
            with self.subTest(key=key,bad=bad),self.assertRaises(ValueError):
                doc = copy.deepcopy(self.record)
                doc['sources'][0][key] = bad
                self.save(doc)
                provenance(self.folder)
        for change in (dict(id='wrong'),dict(sources=[]),dict(origin='draft'),dict(checked='bad'),
                       dict(origin='invented'),dict(license='CC0'),dict(description='')):
            with self.subTest(change=change),self.assertRaises(ValueError):
                self.save(self.record|change)
                provenance(self.folder)

    def test_unreviewed_publisher(self):
        path = self.city/'source.json'
        doc = json.loads(path.read_text())
        doc['datasets']['ny']['url'] = 'https://data.cityofnewyork.us.foreign.com/d/5zhs-2jue'
        path.write_text(json.dumps(doc))
        with self.assertRaisesRegex(ValueError,'publisher'):
            register(self.city)

    def test_stale_binary_and_recipe(self):
        for path in (self.recipe,self.out/self.item['overview'],self.out/self.item['file']):
            before = path.read_bytes()
            path.write_bytes(b'changed')
            with self.assertRaisesRegex(ValueError,'Stale receipt'):
                self.check()
            path.write_bytes(before)

    def test_extra_artifact(self):
        (self.out/'landmarks/forgotten.bkm').write_bytes(b'forgotten')
        with self.assertRaisesRegex(ValueError,'Unexpected'):
            self.check()

    def test_reference_never_satisfies_placement(self):
        ref = dict(kind='reference',url='https://www.nps.gov/',terms='reference-only',use='Check color')
        self.save(self.record|dict(sources=[ref]))
        with self.assertRaises(ValueError):
            provenance(self.folder)
        self.save(self.record|dict(sources=[self.record['sources'][0],ref]))
        provenance(self.folder)
