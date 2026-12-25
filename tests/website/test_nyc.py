"""Regression checks for the NYC records shown on the license page."""
import json
import subprocess
import unittest
import urllib.parse
from pathlib import Path
from unittest.mock import patch

import audit


class BuildingNumbers(unittest.TestCase):
    def test_audit_and_gallery_agree(self):
        cases = {
            "BIN 4615049, DOITT ID 1107938, object 1062220": ["4615049"],
            "DOITT 1234567, BIN 4467715, lot 1234567890": ["4467715"],
            "BINs 1035440 (DOITT 648852) and 1035441 (DOITT 409223)": ["1035440", "1035441"],
            "OBJECTID: 7654321, DOITT #1234567": [],
            "BIN 1084824, 1037561 and 1037562": ["1084824", "1037561", "1037562"],
        }
        self.assertEqual([audit.building_numbers(r) for r in cases], list(cases.values()))
        program = """
            import {buildingNumbers} from './nyc.mjs';
            const records=JSON.parse(process.argv[1]);
            console.log(JSON.stringify(records.map(buildingNumbers)));
        """
        actual = subprocess.check_output(["node", "--input-type=module", "-e", program, json.dumps(list(cases))],
                                         cwd=Path(__file__).parent, text=True)
        self.assertEqual(json.loads(actual), list(cases.values()))

    def test_live_batches_are_complete(self):
        ids = [str(n) for n in range(1000000, 1000511)]
        source = {"dataset": "nyc-footprints", "record": "BINs " + ", ".join(ids)}
        requested = []

        def fetch(url):
            self.assertLess(len(url), 4096)
            numbers = audit.building_numbers(urllib.parse.unquote(url))
            requested.extend(numbers)
            return [{"bin": b} for b in numbers]

        with patch.object(audit, "get", fetch):
            result = audit.live([{"sources": [source, source]}], {})
        self.assertEqual(requested, ids)
        self.assertEqual(result["cited"], len(ids))
        self.assertEqual(sorted(result["buildings"]), ids)


if __name__ == "__main__":
    unittest.main()
