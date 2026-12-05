import copy
import json
import unittest
from pathlib import Path
from engine import analyze
FIXTURE=json.loads((Path(__file__).resolve().parents[1]/"fixtures"/"example.json").read_text())
class SpecialistTests(unittest.TestCase):
    def test_fee(self):
        r=analyze(FIXTURE); self.assertEqual(r["execution_gas_fee_wei"],21000000000000); self.assertFalse(r["independent_chain_verification"])
    def test_revert(self):
        d=copy.deepcopy(FIXTURE); d["receipt"]["status"]="0x0"
        self.assertFalse(analyze(d)["execution_success"])
    def test_noncanonical(self):
        d=copy.deepcopy(FIXTURE); d["receipt"]["gasUsed"]="0x00"
        with self.assertRaises(ValueError): analyze(d)
