"""Bounded specialist reference instrument. Local explicit inputs only."""
import json
import sys
from pathlib import Path

import re
def quantity(v):
    if not isinstance(v,str) or re.fullmatch(r"0x(?:0|[1-9a-fA-F][0-9a-fA-F]*)",v) is None: raise ValueError("noncanonical RPC quantity")
    return int(v,16)
def analyze(data):
    r=data["receipt"]
    status=quantity(r["status"])
    if status not in (0,1): raise ValueError("invalid receipt status")
    gas=quantity(r["gasUsed"]); price=quantity(r["effectiveGasPrice"])
    return {"transaction_matches":r["transactionHash"]==data["expected_tx"],"execution_success":status==1,"execution_gas_fee_wei":gas*price,"independent_chain_verification":False,"scope":"receipt arithmetic; excludes blob or L2-specific fees"}

if __name__ == "__main__":
    if len(sys.argv)!=2: raise SystemExit("usage: python engine.py input.json")
    result=analyze(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")))
    print(json.dumps(result,indent=2,sort_keys=True))
