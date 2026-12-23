"""Adding one object must leave every other shared file as it was."""
import json, os, shutil, subprocess, sys, tempfile, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class AddTest(unittest.TestCase):
    def test_add_restores_the_exact_release(self):
        with tempfile.TemporaryDirectory() as folder:
            out, city = Path(folder), Path(folder)/"boston"
            (city/"landmarks").mkdir(parents=True)
            shutil.copy(ROOT/"tiles/catalog.json", out)
            for name in ("city.json", "source.json"):
                shutil.copy(ROOT/"tiles/boston"/name, city)
            before = {name: (out/name).read_bytes() for name in ("catalog.json", "boston/city.json")}
            # Take the object that the city opens on out of both lists.
            doc, catalog = json.loads(before["boston/city.json"]), json.loads(before["catalog.json"])
            id = doc["landmarks"].pop(0)["id"]
            entry = next(c for c in catalog["cities"] if c["id"] == "boston")
            entry["places"] = [p for p in entry["places"] if p["id"] != id]
            doc["home"]["zoom"] = entry["home"]["zoom"] = 1
            (city/"city.json").write_text(json.dumps(doc))
            (out/"catalog.json").write_text(json.dumps(catalog))
            subprocess.run([sys.executable, "compiler/object_cli.py", "add", "boston", id], cwd=ROOT, check=True,
                           env={**os.environ, "TILTSHIFT_OUT": folder}, stdout=subprocess.DEVNULL)
            for name, data in before.items():
                self.assertEqual((out/name).read_bytes(), data, name)
            built = sorted(p.relative_to(city/"landmarks") for p in (city/"landmarks").rglob("*") if p.is_file())
            self.assertIn(Path(id)/"source.json", built)
            for name in built:
                self.assertEqual((city/"landmarks"/name).read_bytes(), (ROOT/"tiles/boston/landmarks"/name).read_bytes())


if __name__ == "__main__":
    unittest.main()
