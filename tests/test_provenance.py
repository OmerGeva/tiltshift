"""Provenance checks must run before an executable recipe is loaded."""
import copy
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from threading import Thread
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
        place = dict(id='tower',name='Tower',center=[0,0],zoom=17,pitch=60,bearing=10,
                     altitude=12,group='detail',frame=520,order=1)
        self.item = dict(**place,file='landmarks/tower.bkm',overview='landmarks/tower-small.bkm')
        manifest = dict(version=1,id='test',landmarks=[self.item])
        (self.out/'city.json').write_text(json.dumps(manifest))
        self.catalog = self.out.parent/'catalog.json'
        self.links = dict(version=1,cities=[dict(id='test',places=[place])])
        self.catalog.write_text(json.dumps(self.links))
        for key in ('file','overview'):
            (self.out/self.item[key]).write_bytes(key.encode())
        write_receipt(self.recipe,self.record,self.out,self.item)

    def save(self,doc):
        (self.folder/'source.json').write_text(json.dumps(doc))

    def check(self):
        return audit(True,self.root,self.root/'tiles')

    def test_audit_is_data_only(self):
        self.assertEqual(self.check(),1)

    def test_release_includes_direct_links_and_rejects_duplicate_cities(self):
        entry = self.links['cities'][0]
        place = entry['places'][0]
        for places in ([], [place,place], [place|dict(zoom=12)]):
            self.catalog.write_text(json.dumps(dict(version=1,cities=[entry|dict(places=places)])))
            with self.assertRaisesRegex(ValueError,'place links'):
                self.check()
        self.catalog.write_text(json.dumps(dict(version=1,cities=[entry,entry])))
        with self.assertRaisesRegex(ValueError,'duplicate cities'):
            self.check()

    def test_preview_checks_every_file_and_never_uses_remote_links(self):
        sent = []
        files = {"/project/"+file.relative_to(self.root).as_posix():file.read_bytes()
                 for file in self.out.parent.rglob('*') if file.is_file()}

        class Preview(BaseHTTPRequestHandler):
            protocol_version = 'HTTP/1.1'

            def do_GET(self):
                sent.append((self.path,self.headers.get('Cache-Control')))
                data = files.get(self.path)
                self.send_response(200 if data is not None else 302)
                if data is None:
                    self.send_header('Location','/project/tiles/catalog.json')
                self.send_header('Content-Length',str(len(data or b'')))
                self.end_headers()
                self.wfile.write(data or b'')

            def log_message(self,*args):
                pass

        server = HTTPServer(('127.0.0.1',0),Preview)
        worker = Thread(target=server.serve_forever,args=(.01,),daemon=True)
        worker.start()
        self.addCleanup(server.server_close)
        self.addCleanup(worker.join)
        self.addCleanup(server.shutdown)
        url = f'http://127.0.0.1:{server.server_port}/project/'
        self.assertEqual(audit(root=self.root,output=self.out.parent,preview=url),1)
        self.assertCountEqual(sent,[(path,'no-cache') for path in files])
        for path in list(files):
            with self.subTest(path=path):
                old = files[path]
                files[path] = b'!' + old[1:]
                with self.assertRaisesRegex(ValueError,'differs from the release'):
                    audit(root=self.root,output=self.out.parent,preview=url)
                files[path] = old
        path = '/project/tiles/test/landmarks/tower-small.bkm'
        del files[path]
        with self.assertRaisesRegex(ValueError,'HTTP 302'):
            audit(root=self.root,output=self.out.parent,preview=url)
        self.assertEqual(sent[-1][0],path)
        sent.clear()
        self.recipe.write_text('changed without rebuilding')
        with self.assertRaisesRegex(ValueError,'Stale receipt'):
            audit(root=self.root,output=self.out.parent,preview=url)
        self.assertEqual(sent,[])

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

    def test_wikidata_positions(self):
        from provenance import validate
        url = "https://www.wikidata.org/wiki/Special:EntityData/Q183536.json?revision=2585473906"
        row = dict(name="Tokyo Tower", terms="CC0-1.0", use="WGS84 position",
                   termsUrl="https://www.wikidata.org/wiki/Wikidata:Licensing",
                   url=url, sha256={"Q183536.json": "a"*64})

        def check(**changes):
            doc = dict(version=1, city=self.city.name, checked="2025-12-01",
                       scope="Single position for a standalone tower",
                       datasets={"tower-position":dict(row, **changes)})
            (self.city/"source.json").write_text(json.dumps(doc))
            return register(self.city)

        table = check()
        record = "Q183536 revision 2585473906, P625 statement 988DEFF7-9FB3-4065-AD2D-BD4F8FBDD4ED"
        src = data_source(table, "tower-position", record, "WGS84 center")
        validate(dict(self.record, sources=[src]), self.record["id"], table)
        for bad in (record.replace("Q183536", "Q243"), record.replace("2585473906", "1"),
                    record.replace("P625", "P2048"), record[:-1], "A general reference"):
            with self.subTest(bad=bad), self.assertRaisesRegex(ValueError, "P625 statement"):
                validate(dict(self.record, sources=[dict(src, record=bad)]), self.record["id"], table)

        for change in (dict(url=url.split("?")[0]), dict(url=url+"#fragment"),
                       dict(url=url.replace(".org/", ".org.example.com/")),
                       dict(url=url.replace("Q183536", "P625")),
                       dict(url=url.replace("2585473906", "0")),
                       dict(termsUrl="https://www.wikidata.org/"),
                       dict(sha256={"Q243.json": "a"*64}), dict(sha256={"Q183536.json": "bad"}),
                       dict(sha256=dict(row["sha256"], extra="a"*64))):
            with self.subTest(change=change), self.assertRaises(ValueError):
                check(**change)

    def test_district_grant_is_specific_to_the_reviewed_layer(self):
        from dc_sources import SURVEYS, LICENSE
        from provenance import validate
        layer = SURVEYS["dc-places"]
        row = dict(self.entry, name=layer.name, url=layer.url, terms="CC-BY-4.0",
                   termsUrl=LICENSE, credit=layer.credit)
        def save(path, key, entry):
            doc = dict(version=1, city=path.name, checked="2026-12-23", datasets={key:entry},
                       scope="Reviewed geographic inputs for the District")
            path.mkdir(exist_ok=True)
            (path/"source.json").write_text(json.dumps(doc))
            return register(path)

        dc = self.city.parent/"washington-dc"
        table = save(dc, "dc-places", row)
        item = data_source(table, "dc-places", "OBJECTID 542", "Location check")
        self.assertEqual(item["credit"], layer.credit)
        validate(dict(self.record, sources=[item]), self.record["id"], table)
        item.pop("credit")
        with self.assertRaisesRegex(ValueError, "rights must match"):
            validate(dict(self.record, sources=[item]), self.record["id"], table)
        for path, key, change in [
                (self.city, "dc-places", {}),
                (dc, "dc-unknown", {}),
                (dc, "dc-places", {"url":SURVEYS["dc-footprints"].url}),
                (dc, "dc-places", {"credit":"ArcGIS"}),
                (dc, "dc-places", {"termsUrl":layer.url})]:
            with self.subTest(key=key, change=change), self.assertRaises(ValueError):
                save(path, key, row | change)
