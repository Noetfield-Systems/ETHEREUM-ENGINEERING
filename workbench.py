"""Local specialist evidence analysis."""
import json,sys
from pathlib import Path
def evaluate(d):
    required=d["expected"]; clients=d["clients"]
    if not required or len(clients)<2: raise ValueError("expected fixtures and at least two clients")
    def index(rows):
        out={}
        for r in rows:
            k=(r["fork"],r["case"])
            if k in out or not all(k) or not isinstance(r["outcome"],dict) or not r["outcome"]: raise ValueError("invalid fixture observation")
            out[k]=r["outcome"]
        return out
    truth=index(required); reports=[]; seen=set()
    for c in clients:
        if not c["name"] or not c["revision"] or c["name"] in seen: raise ValueError("distinct identified clients")
        seen.add(c["name"]); got=index(c["results"]); missing=[]; divergences=[]
        for k,v in truth.items():
            if k not in got: missing.append(list(k)); continue
            fields=sorted(f for f in set(v)|set(got[k]) if f not in v or f not in got[k] or v[f]!=got[k][f])
            if fields: divergences.append({"fixture":list(k),"fields":fields})
        reports.append({"client":c["name"],"revision":c["revision"],"missing":missing,"divergences":divergences,"unexpected":[list(k) for k in sorted(set(got)-set(truth))]})
    return {"clients":reports,"fixture_count":len(truth),"independent_execution":False}

if __name__=="__main__":
    print(json.dumps(evaluate(json.loads(Path(sys.argv[1]).read_text())),indent=2,sort_keys=True))
