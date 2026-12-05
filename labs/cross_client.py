"""Compare independently executing PyEVM and Anvil engines on local deterministic cases."""
import json, pathlib, subprocess, urllib.request, time
from eth_tester import EthereumTester, PyEVMBackend
from workbench import evaluate

# Init bytecode returns a five-byte runtime that reverts on every call.
REVERT_INIT="0x6005600c60003960056000f360006000fd"
def py_cases():
    t=EthereumTester(PyEVMBackend())
    a,b=t.get_accounts()[:2]
    before=t.get_balance(b)
    tx=t.send_transaction({"from":a,"to":b,"gas":21000,"value":123})
    r=t.get_transaction_receipt(tx)
    transfer={"status":r["status"],"gas_used":r["gas_used"],"recipient_delta":t.get_balance(b)-before}
    deployment=t.get_transaction_receipt(t.send_transaction({"from":a,"gas":150000,"data":REVERT_INIT}))
    assert deployment["status"]==1
    r=t.get_transaction_receipt(t.send_transaction({"from":a,"to":deployment["contract_address"],"gas":50000}))
    return {"transfer":transfer,"revert":{"status":r["status"],"gas_used":r["gas_used"]}}
def anvil_cases():
    proc=subprocess.Popen(["anvil","--host","127.0.0.1","--port","18545","--hardfork","prague","--silent"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    def rpc(method,*params):
        req=urllib.request.Request("http://127.0.0.1:18545",data=json.dumps({"jsonrpc":"2.0","id":1,"method":method,"params":params}).encode(),headers={"Content-Type":"application/json"})
        with urllib.request.urlopen(req,timeout=5) as f: result=json.load(f)
        if "error" in result: raise RuntimeError(method+":"+str(result["error"].get("code")))
        return result["result"]
    def receipt(tx):
        for _ in range(20):
            r=rpc("eth_getTransactionReceipt",tx)
            if r: return r
            time.sleep(.1)
        raise RuntimeError("receipt missing")
    try:
        for i in range(30):
            try: a,b=rpc("eth_accounts")[:2]; break
            except OSError:
                if i==29: raise
                time.sleep(.2)
        before=int(rpc("eth_getBalance",b,"latest"),16)
        r=receipt(rpc("eth_sendTransaction",{"from":a,"to":b,"gas":"0x5208","value":"0x7b"}))
        transfer={"status":int(r["status"],16),"gas_used":int(r["gasUsed"],16),"recipient_delta":int(rpc("eth_getBalance",b,"latest"),16)-before}
        deployment=receipt(rpc("eth_sendTransaction",{"from":a,"gas":hex(150000),"data":REVERT_INIT}))
        assert int(deployment["status"],16)==1
        r=receipt(rpc("eth_sendTransaction",{"from":a,"to":deployment["contractAddress"],"gas":hex(50000)}))
        return {"transfer":transfer,"revert":{"status":int(r["status"],16),"gas_used":int(r["gasUsed"],16)}}
    finally:
        proc.terminate()
        try: proc.wait(timeout=5)
        except subprocess.TimeoutExpired: proc.kill(); proc.wait()
def rows(obj):
    return [{"fork":"Prague-compatible cases","case":k,"outcome":v} for k,v in obj.items()]
a,b=py_cases(),anvil_cases()
assert a["transfer"]=={"status":1,"gas_used":21000,"recipient_delta":123}
assert a["revert"]["status"]==0
expected=rows(a)
report=evaluate({"expected":expected,"clients":[{"name":"PyEVM","revision":"0.12.1b1","results":rows(a)},{"name":"Anvil","revision":"1.3.1","results":rows(b)}]})
receipt={"mode":"two independent local EVM implementations; PyEVM observed reference, not official execution-spec corpus","py_evm":a,"anvil":b,"comparison":report}
pathlib.Path("cross-client-receipt.json").write_text(json.dumps(receipt,indent=2))
print(json.dumps(receipt))
assert all(not x["divergences"] and not x["missing"] for x in report["clients"])
