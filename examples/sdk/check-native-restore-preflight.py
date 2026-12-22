# SPDX-License-Identifier: MIT
"""Compare native restore admission in the Python and JavaScript plug-in SDKs."""

from base64 import b64encode
from copy import copy
from hashlib import sha256
from importlib import import_module
from io import BytesIO
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from ostf_sdk import OstfpLimits, SdkError, inspect_edition_ostfp
from ostf_sdk.plugin import assess_ostfp_native_restore


def fixture():
    reference = import_module("check-instrument-preset-transfer")
    score = import_module("check-instrument-preset-map-fallback").audition_score()
    return reference.package(score, b"OSTF reference state")


def edit_device(archive, **fields):
    result = BytesIO()
    with ZipFile(BytesIO(archive)) as source, ZipFile(result, "w") as destination:
        manifest = json.loads(source.read("manifest.json"))
        production = json.loads(source.read("production.json"))
        for name, value in fields.items():
            if value is None:
                del production["devices"][0][name]
            else:
                production["devices"][0][name] = value
        production_bytes = json.dumps(production).encode("utf-8")
        manifest["documents"][0]["sha256"] = sha256(production_bytes).hexdigest()
        changes = {"manifest.json": json.dumps(manifest).encode("utf-8"), "production.json": production_bytes}
        for info in source.infolist():
            destination.writestr(copy(info), changes[info.filename] if info.filename in changes else source.read(info))
    return result.getvalue()


def main():
    original = fixture()
    limits = OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=8)
    project = inspect_edition_ostfp(original, limits)
    renderer = dict(project.inspect_production_device_chain("lead-channel")[0].plugin)
    versioned = {**renderer, "version": "1.2.0"}
    namespaced = {**renderer, "namespace": "fixture-vendor"}
    archives = {"original": original, "versioned": edit_device(original, plugin=versioned),
                "namespaced": edit_device(original, plugin=namespaced),
                "bypassed": edit_device(original, bypass=True), "disabled": edit_device(original, enabled=False),
                "stateless": edit_device(original, stateAssetId=None)}
    projects = {name: inspect_edition_ostfp(data, limits) for name, data in archives.items()}
    default = {"channelId": "lead-channel", "deviceId": "instrument", "renderer": renderer}
    cases = {
        "matched": ("original", {}, "requires-check", "apply-and-verify-native-state"),
        "missing": ("original", {"renderer": None}, "blocked", "renderer-unavailable"),
        "wrongId": ("original", {"renderer": {**renderer, "pluginId": "another-instrument"}}, "blocked", "renderer-mismatch"),
        "wrongFormat": ("original", {"renderer": {**renderer, "format": "vst3"}}, "blocked", "renderer-mismatch"),
        "wrongChannel": ("original", {"channelId": "another-channel"}, "blocked", "channel-unresolved"),
        "wrongDevice": ("original", {"deviceId": "another-device"}, "blocked", "device-unresolved"),
        "staleArchive": ("versioned", {"expectedArchiveSha256": sha256(original).hexdigest()},
                         "blocked", "archive-review-required"),
        "bypassed": ("bypassed", {}, "blocked", "device-inactive"),
        "disabled": ("disabled", {}, "blocked", "device-inactive"),
        "stateless": ("stateless", {}, "blocked", "state-unresolved"),
        "matchingNamespace": ("namespaced", {"renderer": namespaced}, "requires-check", "apply-and-verify-native-state"),
        "missingNamespace": ("namespaced", {}, "blocked", "renderer-mismatch"),
        "matchingVersion": ("versioned", {"renderer": versioned}, "requires-check", "apply-and-verify-native-state"),
        "missingVersion": ("versioned", {}, "requires-check", "renderer-version-review-required"),
        "differentVersion": ("versioned", {"renderer": {**versioned, "version": "2.0.0"}},
                             "requires-check", "renderer-version-review-required"),
    }
    requests, reports = {}, {}
    for name, (archive, overrides, status, reason) in cases.items():
        selected = projects[archive]
        request = {**default, "expectedArchiveSha256": selected.original.identify().sha256, **overrides}
        report = assess_ostfp_native_restore(selected, request)
        if (report["status"], report["reason"]) != (status, reason):
            raise ValueError(f"Unexpected native restore assessment for {name}.")
        if selected.original.copy_bytes() != archives[archive]:
            raise ValueError("The native restore check changed the source.")
        requests[name] = {"archive": archive, "request": request}
        reports[name] = report
    if reports["staleArchive"]["findings"][0]["pointer"] != "/expectedArchiveSha256":
        raise ValueError("Expected the stale archive pin before inspecting a device.")
    if reports["missingNamespace"]["findings"][0]["pointer"] != "/renderer/namespace":
        raise ValueError("Expected a diagnostic for the missing renderer namespace.")
    if reports["matched"]["savedState"] != reports["missing"]["savedState"]:
        raise ValueError("The renderer absence must preserve the saved asset identity.")
    matched = reports["matched"]
    if matched["savedState"] != {"assetId": "instrument-state", "sha256": sha256(b"OSTF reference state").hexdigest(),
                                 "byteLength": len(b"OSTF reference state")}:
        raise ValueError("Expected verified state fingerprint without the state payload.")
    if any(key in reports["staleArchive"] for key in ("savedRenderer", "savedState")):
        raise ValueError("A stale archive must be refused before reading the target state.")
    if matched["archiveIdentity"] != project.original.identify().as_dict() or matched["findings"]:
        raise ValueError("A matched renderer still requires a host check of this exact archive.")
    request = requests["matched"]["request"]
    invalid = [
        ({**request, "expectedArchiveSha256": sha256(original).hexdigest() + "\n"}, "/expectedArchiveSha256"),
        ({key: value for key, value in request.items() if key != "renderer"}, "/renderer"),
        ({**request, "renderer": {**renderer, "version": ""}}, "/renderer"),
        ({**request, "channelId": ""}, "/channelId"),
    ]
    for malformed, pointer in invalid:
        try:
            assess_ostfp_native_restore(project, malformed)
        except SdkError as error:
            if (error.diagnostic.code, error.pointer) != ("SDK.INVALID_ARGUMENT", pointer):
                raise
        else:
            raise ValueError(f"The Python SDK accepted an invalid request at {pointer}.")
    inputs = {"entries": requests, "invalid": invalid, "archives": {name: b64encode(data).decode("ascii") for name, data in archives.items()}}
    with TemporaryDirectory(prefix="ostf-native-restore-") as tmp:
        file = Path(tmp) / "requests.json"
        file.write_text(json.dumps(inputs), encoding="utf8")
        response = subprocess.check_output(["node", Path(__file__).with_suffix(".mjs"), file], timeout=60)
    if json.loads(response) != reports:
        raise ValueError("Python and JavaScript native restore assessments differ.")
    print(json.dumps(reports, indent=2))


if __name__ == "__main__":
    main()
