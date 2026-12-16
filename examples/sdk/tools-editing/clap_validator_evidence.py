"""Capture independent CLAP lifecycle validation for the sidechain module."""

from argparse import ArgumentParser
from hashlib import sha256
import json
from pathlib import Path
import platform
import subprocess


VALIDATOR_VERSION = "clap-validator 0.4.1"
PLUGIN_ID = "org.ostf.portable-dsp.sidechain-preview"
REQUIRED = {
    "plugin-library": {"query-nonexistent-factory", "create-id-with-trailing-garbage"},
    "plugin-instance": {
        "descriptor-consistency", "process-audio-basic-out-of-place", "process-audio-denormals", "process-random-block-sizes",
        "process-varying-block-sizes", "process-varying-sample-rates", "process-reset-reactivate",
        "param-set-events", "state-invalid-empty", "state-invalid-random", "state-reproducibility-basic",
        "state-reproducibility-binary", "state-reproducibility-buffered", "transport-fuzz-sample-accurate",
    },
}


def identity(data):
    return {"byteLength": len(data), "sha256": sha256(data).hexdigest()}


def summarize(data, module_name):
    report = json.loads(data)
    rows = report.get("results") if isinstance(report, dict) else None
    if not isinstance(rows, list) or not rows:
        raise ValueError("The independent validator did not return any cases.")
    observed = {}
    passed = {scope: set() for scope in REQUIRED}
    skipped = []
    for row in rows:
        test = row["test"]
        if len(test) != 1:
            raise ValueError("Expected one test identity per result.")
        scope, reference = next(iter(test.items()))
        name = reference["test"]
        if (scope not in REQUIRED or Path(reference["path"]).name != module_name
                or (scope == "plugin-instance" and reference.get("plugin_id") != PLUGIN_ID)):
            raise ValueError("The validator reported a different module, instance or test scope.")
        key = (scope, name)
        if key in observed:
            raise ValueError(f"Duplicate validator result for {name}.")
        status = row["status"]
        code = status["code"]
        if code == "success":
            passed[scope].add(name)
        elif code == "skipped" and isinstance(status.get("details"), str) and status["details"]:
            skipped.append({"scope": scope, "test": name, "reason": status["details"]})
        else:
            raise ValueError(f"Independent validator result for {name} is {code}.")
        observed[key] = code
    for scope, required in REQUIRED.items():
        missing = required - passed[scope]
        if missing:
            raise ValueError(f"Required {scope} checks did not pass: {', '.join(sorted(missing))}.")
    return {"passed": sum(len(cases) for cases in passed.values()), "skipped": skipped,
            "confirmedTests": {scope: sorted(cases) for scope, cases in passed.items()}}


def capture(validator, module, output):
    binaries = {"validator": identity(validator.read_bytes()), "module": identity(module.read_bytes())}
    version = subprocess.check_output([validator, "--version"], timeout=15).decode("utf-8").strip()
    if version != VALIDATOR_VERSION:
        raise ValueError(f"Unexpected validator version: {version}.")
    result = subprocess.run([validator, "validate", "--json", "--hide-output", "--plugin-id", PLUGIN_ID, module.name],
                            cwd=module.parent, capture_output=True, timeout=120)
    output.mkdir()
    (output / "validator.json").write_bytes(result.stdout)
    (output / "validator.stderr").write_bytes(result.stderr)
    capture_identity = {"version": 1, "operatingSystem": platform.platform(), "architecture": platform.machine(),
                        "validatorVersion": version, "pluginId": PLUGIN_ID, "moduleName": module.name,
                        "binaries": binaries, "result": identity(result.stdout), "transcript": identity(result.stderr)}
    try:
        failure_stage = "validator-exit"
        result.check_returncode()
        failure_stage = "binary-review"
        if binaries != {"validator": identity(validator.read_bytes()), "module": identity(module.read_bytes())}:
            raise ValueError("Validator or module changed during capture.")
        failure_stage = "result-review"
        summary = summarize(result.stdout, module.name)
    except (OSError, subprocess.CalledProcessError, ValueError, KeyError, TypeError) as error:
        rejection = {**capture_identity, "exitCode": result.returncode, "stage": failure_stage,
                     "reason": (f"The validator exited with status {result.returncode}."
                                if failure_stage == "validator-exit" else str(error))}
        (output / "rejected.json").write_text(json.dumps(rejection, indent=2) + "\n", encoding="utf-8")
        raise
    receipt = {**capture_identity, **summary}
    (output / "receipt.json").write_bytes((json.dumps(receipt, indent=2) + "\n").encode("utf-8"))
    return receipt


def verify(validator, module, output):
    receipt = json.loads((output / "receipt.json").read_bytes())
    raw = (output / "validator.json").read_bytes()
    transcript = (output / "validator.stderr").read_bytes()
    module_name = receipt["moduleName"]
    if (receipt["version"] != 1 or not isinstance(module_name, str) or Path(module_name).name != module_name
            or not module_name.endswith(".clap") or receipt["pluginId"] != PLUGIN_ID
            or receipt["validatorVersion"] != VALIDATOR_VERSION or receipt["result"] != identity(raw)
            or receipt["transcript"] != identity(transcript)
            or receipt["binaries"] != {"validator": identity(validator.read_bytes()), "module": identity(module.read_bytes())}):
        raise ValueError("The independent validator evidence does not match its receipt or binaries.")
    summary = summarize(raw, module_name)
    if any(receipt[field] != value for field, value in summary.items()):
        raise ValueError("The recorded result summary differs from the validator evidence.")
    return receipt


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("validator", type=Path)
    parser.add_argument("module", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    run = verify if args.verify else capture
    receipt = run(args.validator.resolve(strict=True), args.module.resolve(strict=True), args.output)
    print(f"{receipt['passed']} validator checks passed, {len(receipt['skipped'])} skipped.")


if __name__ == "__main__":
    main()
