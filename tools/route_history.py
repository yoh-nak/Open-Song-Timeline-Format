"""Local, content-addressed history of reviewed Lite timing experiments."""
import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import platform
import re
import subprocess
import tempfile

import capability_routes as cr
import check_route_timing as timing
import compare_route_timing
import lite_timing_oracle
from compare_route_timing import compare, delayed_reader

STORE = cr.ROOT / "artifacts/route-history"
CONTRACT = "local-route-history/1"
LIMIT = 2 << 20
EXPERIMENTS = {
    "recovery": ("synthetic-delay", "sdk"),
    "regression": ("sdk", "synthetic-delay"),
    "control": ("sdk", "sdk"),
    "interrupted": ("synthetic-refusal", "sdk"),
}


def encode(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()


def identity():
    sdk = cr.ROOT / "sdk/python/src/ostf_sdk"
    if Path(cr.sdk.__file__).resolve() != (sdk / "__init__.py").resolve():
        raise ValueError("expected checkout SDK")
    tools = [Path(__file__), Path(cr.__file__), Path(timing.__file__),
             Path(lite_timing_oracle.__file__), Path(compare_route_timing.__file__)]
    files = {p.resolve().relative_to(cr.ROOT).as_posix(): cr.digest(p.read_bytes())
             for p in [*tools, *sdk.rglob("*.py")]}
    inputs = [dict(name=name, sha256=cr.digest(data), windows=windows)
              for name, data, windows in timing.fixtures()]
    return dict(files=files, inputs=inputs, profileSha256=cr.digest(cr.sdk.describe_capabilities()),
                python=platform.python_version(), runtime=platform.python_implementation(),
                system=platform.system(), machine=platform.machine())


def refuse(data, window):
    raise cr.sdk.SdkError("SDK.RESOURCE_LIMIT", "synthetic refusal")


def run(name, context):
    variants = {"sdk": {}, "synthetic-delay": {cr.LOCAL[-1].feature: delayed_reader},
                "synthetic-refusal": {"lite.expand": refuse}}
    before, after = EXPERIMENTS[name]
    report = compare(variants[before], variants[after])
    for side in ("baseline", "candidate"):
        audit = report[side]
        observed = [dict(name=x["file"], sha256=x["sha256"],
                         windows=[w["window"] for w in x["windows"]]) for x in audit["results"]]
        expected = [dict(x, name=f"routes-{x['name']}.ostfl") for x in context["inputs"]]
        if encode(observed) != encode(expected) or audit["profileSha256"] != context["profileSha256"]:
            raise ValueError("experiment inputs changed")
    if identity() != context:
        raise ValueError("implementation changed during experiment")
    return report


def save(name, directory=STORE):
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=cr.ROOT, text=True).strip()
    context = identity()
    report = run(name, context)
    data = encode(dict(contract=CONTRACT, baseCommit=head, recorded=datetime.now(timezone.utc).isoformat(),
                       experiment=name, variants=EXPERIMENTS[name], context=context, report=report))
    if len(data) > LIMIT:
        raise ValueError("record too large")
    key = cr.digest(data)
    directory.mkdir(parents=True, exist_ok=True)
    # Publish only a complete file, without replacing an existing record.
    with tempfile.TemporaryDirectory(dir=directory) as tmp:
        staged = Path(tmp) / "record"
        staged.write_bytes(data)
        os.link(staged, directory / f"{key}.json")
    return dict(id=key, experiment=name, decision=report["decision"])


def read(key, directory):
    if not re.fullmatch("[0-9a-f]{64}", key):
        raise ValueError("invalid record ID")
    path = directory / f"{key}.json"
    if path.is_symlink() or not path.is_file():
        raise ValueError("missing or linked record")
    with path.open("rb") as stream:
        data = stream.read(LIMIT + 1)
    if len(data) > LIMIT or cr.digest(data) != key:
        raise ValueError("record integrity failure")
    item = json.loads(data)
    if not isinstance(item, dict) or item.get("contract") != CONTRACT or encode(item) != data:
        raise ValueError("invalid history record")
    name = item.get("experiment")
    if not isinstance(name, str) or name not in EXPERIMENTS or item.get("variants") != list(EXPERIMENTS[name]):
        raise ValueError("unknown experiment")
    return item


def history(decision=None, directory=STORE):
    current = encode(identity())
    for path in sorted(directory.glob("*.json")):
        item = read(path.stem, directory)
        outcome = item["report"]["decision"]
        if decision is None or decision == outcome:
            yield dict(id=path.stem, recorded=item["recorded"], experiment=item["experiment"],
                       decision=outcome, contextMatches=encode(item["context"]) == current)


def replay(key, directory=STORE):
    item = read(key, directory)
    current = identity()
    if encode(item["context"]) != encode(current):
        raise ValueError("stale implementation, runtime or fixtures")
    measured = run(item["experiment"], current)
    if encode(measured) != encode(item["report"]):
        raise ValueError("comparison result not reproduced")
    return dict(id=key, reproduced=True, decision=measured["decision"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest="action", required=True)
    actions.add_parser("save").add_argument("experiment", choices=EXPERIMENTS)
    actions.add_parser("list").add_argument("--decision", choices=(
        "review", "reject", "no-measured-gain", "incomplete-baseline"))
    actions.add_parser("replay").add_argument("id")
    args = parser.parse_args()
    try:
        if args.action == "save":
            result = save(args.experiment)
        elif args.action == "list":
            result = list(history(args.decision))
        else:
            result = replay(args.id)
    except (ValueError, OSError, KeyError, TypeError, subprocess.CalledProcessError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2))
