# SPDX-License-Identifier: MIT
"""Retain and replay each measured shared-endpoint conversion against its own control."""

from argparse import ArgumentParser, Namespace
from importlib import import_module
import json
from pathlib import Path
import re

from preset_map_inputs import read_bounded, unique_object

rate_control = import_module("check-saved-gain-rate-control")
captures = import_module("replay-saved-gain-captures")
device = rate_control.device
evidence = captures.evidence


def read_route(bundle, row, files):
    if not isinstance(row, dict) or set(row) != {
        "id", "host", "hostVersion", "os", "architecture", "hostBinary", "moduleBinary", "controlFormat", "callbackIndex",
        "hostKind",
    }:
        raise ValueError("Invalid shared-endpoint route metadata.")
    route_id = row["id"]
    if not isinstance(route_id, str) or not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,47}", route_id):
        raise ValueError("Invalid shared-endpoint route ID.")
    for name in ("host", "hostVersion", "os", "architecture"):
        captures.recorded_text(row[name])
    for name in ("hostBinary", "moduleBinary"):
        evidence.receipt_identity(row[name])
    index = row["callbackIndex"]
    if (type(index) is not int or not 0 <= index <= 99 or row["controlFormat"] not in ("wave", "raw")
            or row["hostKind"] not in ("daw", "reference-host")):
        raise ValueError("Invalid shared-endpoint host kind, callback index or control format.")
    route = bundle / route_id
    active = route / "active"
    control = route / "control"
    if any(folder.is_symlink() for folder in (bundle, route, active, control)):
        raise ValueError("Expected ordinary shared-endpoint evidence directories.")
    control_filename = "control.wav" if row["controlFormat"] == "wave" else "control.f32le"
    source = evidence.evidence_file(route, control_filename)
    files[Path(route_id) / control_filename] = read_bounded(source, 65536 + 2 * max(device.callback.RATES) * 8)
    identities = []
    for name, location in (("active", active), ("control", control)):
        filenames = {"endpoint.json": 1048576, "endpoint.f32le": 10 * max(device.callback.RATES) * 8}
        if row["hostKind"] == "reference-host":
            filenames["native.json"] = 131072
        if name == "active":
            filenames[f"basic-graph-{index}.json"] = 1048576
            filenames[f"basic-graph-{index}.f32"] = captures.MAX_PCM
        for filename, limit in filenames.items():
            files[Path(route_id) / name / filename] = read_bounded(evidence.evidence_file(location, filename), limit)
        receipt = device.read_document(location / "endpoint.json")
        identities.append((receipt["processId"], receipt["packetClock"]["captureReadyQpc"]))
    return active, control, source, identities


def reference_host_receipts(active, control, *, abi, rate, output_rate, control_frames):
    observations = {}
    for role, path, fixture, frames in (
        ("active", active, "clap-gain-filter-delay", rate * 2),
        ("control", control, "saved-graph-reference-pcm", control_frames),
    ):
        receipt = device.read_document(path / "native.json")
        expected = {"status": "observed", "fixture": fixture, "abiVersion": abi, "sampleRateHz": rate,
                    "endpointMixRateHz": output_rate, "sharedModeRateConversion": True, "channels": 2,
                    "savedGraphFrames": frames, "silentSubmission": False, "preparedPcmMatched": True}
        if not isinstance(receipt, dict) or any(
                type(receipt.get(key)) is not type(value) or receipt[key] != value for key, value in expected.items()):
            raise ValueError(f"The {role} reference host receipt contradicts the measured route.")
        observations[role] = receipt
    return observations


def replay(series, bundle):
    manifest = read_bounded(evidence.evidence_file(bundle, "routes.json"), 32768)
    metadata = json.loads(manifest, object_pairs_hook=unique_object)
    if (not isinstance(metadata, dict) or set(metadata) != {"version", "projectRateHz", "origin", "routes"}
            or type(metadata["version"]) is not int or metadata["version"] != 1
            or type(metadata["projectRateHz"]) is not int or metadata["projectRateHz"] not in device.callback.RATES
            or type(metadata["origin"]) is not int or not 0 <= metadata["origin"] < 2 * metadata["projectRateHz"]
            or not isinstance(metadata["routes"], list) or not 1 <= len(metadata["routes"]) <= 8):
        raise ValueError("Expected a version 1 shared-endpoint conversion manifest.")
    rate, origin = metadata["projectRateHz"], metadata["origin"]
    probe = evidence.evidence_file(bundle, "endpoint-probe.json")
    files = {Path("routes.json"): manifest, Path("endpoint-probe.json"): read_bounded(probe, 1048576)}
    oracle = device.callback.series.verify(series)
    *_, reference = device.callback.fixture(series, origin, rate=rate)
    route_ids, observations = set(), set()
    reports = []
    for row in metadata["routes"]:
        active, control, source, identities = read_route(bundle, row, files)
        if row["id"] in route_ids or len(set(identities)) != 2 or not observations.isdisjoint(identities):
            raise ValueError("A shared-endpoint route or capture was reused.")
        route_ids.add(row["id"])
        observations.update(identities)
        report = rate_control.verify(Namespace(series=series, origin=origin, rate=rate, active=active, control=control,
                                               control_input=source, control_raw=row["controlFormat"] == "raw",
                                               endpoint_probe=probe, callback_index=row["callbackIndex"]), reference)
        if report["status"] != "matched" or report["directComparisonStatus"] != "rate-mismatch":
            raise ValueError(f"The measured output for {row['id']} differs from its route's control.")
        if row["hostKind"] == "reference-host":
            report["nativeReceipts"] = reference_host_receipts(
                active, control, abi=oracle["abiVersion"], rate=rate, output_rate=report["captureRateHz"],
                control_frames=len(reference) // device.packets.STRIDE)
        reports.append({**row, "observation": report})
    return {
        "scope": "saved-gain-shared-endpoint-route-evidence", "sdkVersion": oracle["sdkVersion"],
        "abiVersion": oracle["abiVersion"], "oracleLibrarySha256": oracle["librarySha256"],
        "hostIdentityScope": "recorded-identities", "routes": reports,
    }, files


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("series", type=Path)
    parser.add_argument("bundle", type=Path)
    parser.add_argument("--retain", type=Path)
    args = parser.parse_args()
    try:
        report, files = replay(args.series, args.bundle)
        if args.retain is not None:
            args.retain.mkdir()
            for relative, data in files.items():
                target = args.retain / relative
                target.parent.mkdir(exist_ok=True, parents=True)
                target.write_bytes(data)
            report, _ = replay(args.series, args.retain)
    except (OSError, KeyError, TypeError, ValueError) as error:
        parser.exit(2, f"{error}\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
