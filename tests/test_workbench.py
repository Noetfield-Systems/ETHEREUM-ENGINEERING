import unittest,copy,json
from pathlib import Path
from workbench import evaluate
FIXTURE=json.loads((Path(__file__).resolve().parents[1]/"fixtures/workbench.json").read_text())
class WorkbenchTests(unittest.TestCase):
    def test_divergence(self):
        r=evaluate(FIXTURE); self.assertEqual(r["clients"][1]["divergences"][0]["fields"],["gas"]); self.assertEqual(r["clients"][0]["missing"],[["Cancun","c2"]]); self.assertFalse(r["independent_execution"])
    def test_one_client(self):
        d=copy.deepcopy(FIXTURE); d["clients"].pop()
        with self.assertRaises(ValueError): evaluate(d)
    def test_duplicate(self):
        d=copy.deepcopy(FIXTURE); d["expected"]*=2
        with self.assertRaises(ValueError): evaluate(d)
