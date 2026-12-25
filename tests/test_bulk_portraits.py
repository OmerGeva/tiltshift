import os
import runpy
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

MODULE = runpy.run_path(str(Path(__file__).resolve().parents[1] / "scripts/bulk-portraits.py"))


class BulkPortraits(unittest.TestCase):
    def test_round_trip_and_stale_renderer_or_geometry(self):
        with tempfile.TemporaryDirectory() as tmp:
            before = Path.cwd()
            self.addCleanup(os.chdir, before)
            os.chdir(tmp)
            for path in ("tiles.json", "tests/engine.mjs", "tests/website/portraits.mjs",
                         "tiles/test/city.json", "tiles/test/landmarks/tower.bkm",
                         "tiles/test/landmarks/tower/source.json"):
                p = Path(path)
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_bytes(b"checked")
            renderer = Path(".cache/model-review-site")
            renderer.mkdir(parents=True)
            for name in ("render.html", "tiltshift.js", "worker.js", "webgpu.js", "mesh.bin"):
                (renderer / name).write_bytes(b"renderer")

            original, archive = Path("lots.zip"), Path("release.zip")
            with ZipFile(original, "w") as z:
                z.writestr("lot/receipt.json", "{}")
            models = ["test/tower"]
            dest = Path("restored")
            self.assertFalse(MODULE["restore"](original, dest, models))

            cards = Path("cards/test")
            cards.mkdir(parents=True)
            for theme in ("day", "night"):
                size = (799).to_bytes(3, "little") + (959).to_bytes(3, "little")
                body = b"WEBPVP8X" + (10).to_bytes(4, "little") + b"\0" * 4 + size + theme.encode()
                (cards / ("tower-" + theme + ".webp")).write_bytes(b"RIFF" + len(body).to_bytes(4, "little") + body)
            MODULE["pack"](original, archive, cards.parent, models)
            self.assertTrue(MODULE["restore"](archive, dest, models))
            self.assertEqual((dest / "test/tower-night.webp").read_bytes(),
                             (cards / "tower-night.webp").read_bytes())
            for path in (renderer / "worker.js", Path("tiles/test/landmarks/tower.bkm")):
                previous = path.read_bytes()
                path.write_bytes(b"changed")
                with self.assertRaisesRegex(ValueError, "differ"):
                    MODULE["restore"](archive, dest, models)
                path.write_bytes(previous)
