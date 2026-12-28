"""Compare native PyEVM and Anvil results with checked-in Prague expectations."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import time
import urllib.request
from importlib.metadata import version

from eth.vm.forks.prague import PragueVM
from eth_tester import EthereumTester, PyEVMBackend

from workbench import evaluate


FIXTURE_PATH = Path(__file__).resolve().parents[1] / "fixtures" / "cross-client-prague.json"


def init_bytecode(runtime):
    # Copy the short fixture runtime immediately after this 12-byte prefix.
    size = len(bytes.fromhex(runtime.removeprefix("0x")))
    return f"0x60{size:02x}600c60003960{size:02x}6000f3{runtime.removeprefix('0x')}"


def py_cases(cases):
    tester = EthereumTester(PyEVMBackend(vm_configuration=((0, PragueVM),)))
    sender, recipient = tester.get_accounts()[:2]

    def send(**transaction):
        return tester.get_transaction_receipt(tester.send_transaction({"from": sender, **transaction}))

    transfer = cases["transfer"]
    before = tester.get_balance(recipient)
    receipt = send(to=recipient, gas=transfer["gas_limit"], value=transfer["value_wei"])
    outcomes = {"transfer": {
        "status": receipt["status"],
        "gas_used": receipt["gas_used"],
        "recipient_delta": tester.get_balance(recipient) - before,
    }}
    for name in ("revert", "storage_rollback"):
        case = cases[name]
        deployment = send(gas=150000, data=init_bytecode(case["runtime"]))
        if deployment["status"] != 1:
            raise RuntimeError(f"PyEVM fixture deployment failed: {name}")
        address = deployment["contract_address"]
        slot = case.get("storage_slot")
        before = int(tester.get_storage_at(address, hex(slot)), 16) if slot is not None else None
        receipt = send(to=address, gas=case["gas_limit"])
        outcome = {"status": receipt["status"], "gas_used": receipt["gas_used"]}
        if slot is not None:
            outcome.update(storage_before=before, storage_after=int(tester.get_storage_at(address, hex(slot)), 16))
        outcomes[name] = outcome
    return outcomes


def anvil_cases(cases, fork):
    proc = subprocess.Popen(
        ["anvil", "--host", "127.0.0.1", "--port", "18545", "--hardfork", fork.lower(), "--silent"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )

    def rpc(method, *params):
        req = urllib.request.Request(
            "http://127.0.0.1:18545",
            data=json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode(),
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=5) as response:
            result = json.load(response)
        if "error" in result:
            raise RuntimeError(f"{method}: {result['error'].get('code')}")
        return result["result"]

    def send(**transaction):
        tx = rpc("eth_sendTransaction", {"from": sender, **transaction})
        for _ in range(20):
            receipt = rpc("eth_getTransactionReceipt", tx)
            if receipt:
                return receipt
            time.sleep(0.1)
        raise RuntimeError("Anvil receipt missing")

    def balance(address):
        return int(rpc("eth_getBalance", address, "latest"), 16)

    def storage(address, slot):
        return int(rpc("eth_getStorageAt", address, hex(slot), "latest"), 16)

    try:
        for attempt in range(30):
            if proc.poll() is not None:
                raise RuntimeError("Anvil exited before accepting fixture requests")
            try:
                sender, recipient = rpc("eth_accounts")[:2]
                break
            except OSError:
                if attempt == 29:
                    raise
                time.sleep(0.2)

        transfer = cases["transfer"]
        before = balance(recipient)
        receipt = send(to=recipient, gas=hex(transfer["gas_limit"]), value=hex(transfer["value_wei"]))
        outcomes = {"transfer": {
            "status": int(receipt["status"], 16),
            "gas_used": int(receipt["gasUsed"], 16),
            "recipient_delta": balance(recipient) - before,
        }}
        for name in ("revert", "storage_rollback"):
            case = cases[name]
            deployment = send(gas=hex(150000), data=init_bytecode(case["runtime"]))
            if int(deployment["status"], 16) != 1:
                raise RuntimeError(f"Anvil fixture deployment failed: {name}")
            address = deployment["contractAddress"]
            slot = case.get("storage_slot")
            before = storage(address, slot) if slot is not None else None
            receipt = send(to=address, gas=hex(case["gas_limit"]))
            outcome = {"status": int(receipt["status"], 16), "gas_used": int(receipt["gasUsed"], 16)}
            if slot is not None:
                outcome.update(storage_before=before, storage_after=storage(address, slot))
            outcomes[name] = outcome
        return outcomes
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait()


def main():
    fixture_bytes = FIXTURE_PATH.read_bytes()
    fixture = json.loads(fixture_bytes)
    fork, cases = fixture["fork"], fixture["cases"]
    if fork != PragueVM.fork.capitalize():
        raise ValueError(f"Fixture fork is not configured in PyEVM: {fork}")

    def rows(outcomes):
        return [{"fork": fork, "case": name, "outcome": outcome} for name, outcome in outcomes.items()]

    py_evm_revision = version("py-evm")
    anvil_version = subprocess.check_output(["anvil", "--version"], text=True).strip()
    py_evm, anvil = py_cases(cases), anvil_cases(cases, fork)
    expected = rows({name: case["expected"] for name, case in cases.items()})
    report = evaluate({
        "expected": expected,
        "clients": [
            {"name": "PyEVM", "revision": py_evm_revision, "results": rows(py_evm)},
            {"name": "Anvil", "revision": anvil_version.splitlines()[0], "results": rows(anvil)},
        ],
    })
    # evaluate() is also used by an offline comparison tool. This runner executed both engines.
    report["independent_execution"] = True
    receipt = {
        "mode": "native local execution against repository-authored expectations",
        "source_sha": os.environ.get("GITHUB_SHA"),
        "fixture_sha256": hashlib.sha256(fixture_bytes).hexdigest(),
        "fixture_provenance": fixture["provenance"],
        "fork": fork,
        "expected": expected,
        "py_evm": py_evm,
        "anvil": anvil,
        "anvil_version": anvil_version,
        "comparison": report,
    }
    Path("cross-client-receipt.json").write_text(json.dumps(receipt, indent=2) + "\n")
    print(json.dumps(receipt))
    if any(client[key] for client in report["clients"] for key in ("missing", "divergences", "unexpected")):
        raise SystemExit("Native client outcomes differ from the fixture expectations")


if __name__ == "__main__":
    main()
