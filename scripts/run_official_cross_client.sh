#!/usr/bin/env bash
set -Eeuo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OUT="${1:-$ROOT/artifacts/official-cross-client}"
HIVE_SHA="28abc34dfd2a8199560f0faee3a847a411b88ab4"
EELS_SHA="391d8a05d5cb182542ac7e7330c858b6ee03f990"
GETH_SHA="d3ba1c855165511672968a391c4b51dbfc8db3a0"
RETH_SHA="749867fecaafa39bdc1b176976df0cee2c8f8f37"
EELS_RELEASE="v21.0.3"
GETH_RELEASE="v1.17.12"
RETH_RELEASE="v2.12.1"
SIMULATOR="ethereum/eels/consume-reorg"
TEST_PATTERN="${HIVE_TEST_PATTERN:-.*reorg.*/.*(test_fcu_rewind_to_canonical_ancestor_above_finalized|test_logs_follow_reorg|test_tx_reorg_shared_dropped_postponed_added)}"
SIM_TIME_LIMIT="${HIVE_SIM_TIME_LIMIT:-20m}"

mkdir -p "$OUT/logs"
OUT="$(cd "$OUT" && pwd)"
WORK_DIR="$(mktemp -d "${TMPDIR:-/tmp}/ethereum-engineering-hive.XXXXXX")"
trap 'rm -rf "$WORK_DIR"' EXIT
HIVE_SRC="$WORK_DIR/hive-source"
HIVE_BIN="$WORK_DIR/hive"

if ! command -v git >/dev/null 2>&1; then
  echo "git is required" >&2
  exit 2
fi
if ! command -v go >/dev/null 2>&1; then
  echo "Go 1.24+ is required" >&2
  exit 2
fi
if ! command -v docker >/dev/null 2>&1; then
  echo "Docker is required; Hive runs clients in containers" >&2
  exit 2
fi

if [[ ! -d "$HIVE_SRC/.git" ]]; then
  git clone --filter=blob:none --no-checkout https://github.com/ethereum/hive.git "$HIVE_SRC"
fi
git -C "$HIVE_SRC" fetch --depth 1 origin "$HIVE_SHA"
git -C "$HIVE_SRC" checkout --detach FETCH_HEAD
ACTUAL_HIVE_SHA="$(git -C "$HIVE_SRC" rev-parse HEAD)"
test "$ACTUAL_HIVE_SHA" = "$HIVE_SHA"

(
  cd "$HIVE_SRC"
  go build -trimpath -buildvcs=false -o "$HIVE_BIN" .
)

export ROOT OUT HIVE_SHA EELS_SHA GETH_SHA RETH_SHA EELS_RELEASE GETH_RELEASE RETH_RELEASE SIMULATOR TEST_PATTERN SIM_TIME_LIMIT
python - <<'PY'
import datetime, json, os, pathlib, platform, subprocess
out = pathlib.Path(os.environ["OUT"])
def version(*args):
    try:
        return subprocess.check_output(args, text=True, stderr=subprocess.STDOUT).strip()
    except Exception as exc:
        return f"unavailable: {exc}"
manifest = {
    "schema": "ethereum-engineering.cross-client-run.v1",
    "status": "running",
    "started_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "repository_head": version("git", "-C", os.environ["ROOT"], "rev-parse", "HEAD"),
    "hive": {
        "repository": "https://github.com/ethereum/hive",
        "commit": os.environ["HIVE_SHA"],
        "go_version": version("go", "version"),
        "built_binary": "hive"
    },
    "execution_specs": {
        "repository": "https://github.com/ethereum/execution-specs",
        "release": os.environ["EELS_RELEASE"],
        "commit": os.environ["EELS_SHA"],
        "simulator": os.environ["SIMULATOR"]
    },
    "clients": [
        {"name": "Geth", "release": os.environ["GETH_RELEASE"], "commit": os.environ["GETH_SHA"]},
        {"name": "Reth", "release": os.environ["RETH_RELEASE"], "commit": os.environ["RETH_SHA"]}
    ],
    "selected_fixture_pattern": os.environ["TEST_PATTERN"],
    "simulation_time_limit": os.environ["SIM_TIME_LIMIT"],
    "host": {"platform": platform.platform(), "docker": version("docker", "--version")},
    "result": None
}
(out / "run-manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
PY

echo "Pinned Hive: $ACTUAL_HIVE_SHA"
echo "Official EELS fixture release: $EELS_RELEASE ($EELS_SHA)"
echo "Clients: Geth $GETH_RELEASE ($GETH_SHA); Reth $RETH_RELEASE ($RETH_SHA)"
echo "Fixture filter: $TEST_PATTERN"

set +e
(
  cd "$HIVE_SRC"
  "$HIVE_BIN" \
    --config "$ROOT/fixtures/official-reorg-hive.yaml" \
    --sim "$SIMULATOR" \
    --sim.limit "$TEST_PATTERN" \
    --sim.timelimit "$SIM_TIME_LIMIT" \
    --results-root "$OUT/logs" \
    --docker.pull \
    --docker.output
) 2>&1 | tee "$OUT/hive-run.log"
RUN_EXIT=${PIPESTATUS[0]}
set -e

# A zero-test pytest session can make Hive return exit code 0. Treat it as a
# failed qualification: no selected fixture means no client evidence exists.
if [[ "$RUN_EXIT" -eq 0 ]]; then
  if ! grep -Eq 'pytest-regex selected [1-9][0-9]* tests to run' "$OUT/hive-run.log"; then
    echo "ERROR: EELS selected no tests; refusing a false-green qualification." | tee -a "$OUT/hive-run.log"
    RUN_EXIT=65
  fi
  if grep -Eq 'pytest-regex selected 0 tests to run|no tests ran' "$OUT/hive-run.log"; then
    echo "ERROR: EELS reported a zero-test session; refusing a false-green qualification." | tee -a "$OUT/hive-run.log"
    RUN_EXIT=65
  fi
  if ! grep -Eq '[1-9][0-9]* passed' "$OUT/hive-run.log"; then
    echo "ERROR: No positive pytest pass summary found; refusing a false-green qualification." | tee -a "$OUT/hive-run.log"
    RUN_EXIT=65
  fi
fi

export RUN_EXIT
python - <<'PY'
import datetime, json, os, pathlib, re
out = pathlib.Path(os.environ["OUT"])
path = out / "run-manifest.json"
manifest = json.loads(path.read_text())
log = (out / "hive-run.log").read_text(errors="replace")
selected = [int(x) for x in re.findall(r"pytest-regex selected (\\d+) tests to run", log)]
passed = [int(x) for x in re.findall(r"(?m)^.*?(\\d+) passed(?:,| in |$)", log)]
zero_selection = bool(re.search(r"pytest-regex selected 0 tests to run|no tests ran", log))
has_selection = bool(selected) and all(x > 0 for x in selected)
has_passed = any(x > 0 for x in passed)
exit_code = int(os.environ["RUN_EXIT"])
manifest["status"] = "passed" if exit_code == 0 and has_selection and has_passed and not zero_selection else "failed"
manifest["finished_at_utc"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
manifest["result"] = {
    "hive_exit_code": exit_code,
    "pytest_selected_test_counts": selected,
    "pytest_passed_test_counts": passed,
    "zero_selection_detected": zero_selection,
    "evidence_valid": manifest["status"] == "passed"
}
path.write_text(json.dumps(manifest, indent=2) + "\\n")
PY

exit "$RUN_EXIT"
