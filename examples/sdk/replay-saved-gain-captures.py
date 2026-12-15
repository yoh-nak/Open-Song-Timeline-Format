# SPDX-License-Identifier: MIT
"""Retain and replay observed DAW audio against the SDK's saved-gain series."""

from argparse import ArgumentParser
from importlib import import_module
from io import BytesIO
import json
from pathlib import Path
import re
import wave

from preset_map_inputs import read_bounded, unique_object

gain = import_module("check-saved-gain-callback")
evidence = import_module("replay-basic-graph-callback")
MAX_PCM = 524288 * gain.FRAME_BYTES


def recorded_text(value):
    if not isinstance(value, str) or not 1 <= len(value) <= 100 or not value.isprintable() or value != value.strip():
        raise ValueError("Expected a bounded recorded host, version or platform label.")
    return value


def replay_capture(directory, series, row):
    if not isinstance(row, dict) or set(row) != {
        "id", "host", "hostVersion", "os", "architecture", "hostBinary", "moduleBinary", "project",
        "sourceOstfpSha256", "execution", "mode", "sampleRateHz", "loopEnd",
    }:
        raise ValueError("Invalid saved-gain capture metadata.")
    capture_id = row["id"]
    if not isinstance(capture_id, str) or not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,47}", capture_id):
        raise ValueError("Invalid saved-gain capture ID.")
    for name in ("host", "hostVersion", "os", "architecture"):
        recorded_text(row[name])
    for name in ("hostBinary", "moduleBinary", "project"):
        evidence.receipt_identity(row[name])
    rate, mode, execution = row["sampleRateHz"], row["mode"], row["execution"]
    loop_end = row["loopEnd"]
    if (type(rate) is not int or rate not in gain.RATES or mode not in ("continuous", "seek", "loop")
            or execution not in ("live-callback", "offline-export")
            or (execution == "offline-export" and mode != "continuous")
            or (mode == "loop" and (type(loop_end) is not int or not 8 <= loop_end <= 3 * rate))
            or (mode != "loop" and loop_end is not None)):
        raise ValueError("Invalid saved-gain capture mode, sample rate or loop range.")
    _, source, _, expected_dry, _ = gain.fixture_input(series, seek=mode == "seek", loop=mode == "loop", rate=rate)
    if row["sourceOstfpSha256"] != source["ostfpSha256"]:
        raise ValueError("The capture does not identify the expected saved OSTFP.")

    location = directory / capture_id
    if location.resolve().parent != directory.resolve():
        raise ValueError("Expected capture evidence inside the manifest directory.")
    trace = evidence.evidence_file(location, "trace.json")
    trace_data = read_bounded(trace, 256_000)
    descriptor = json.loads(trace_data, object_pairs_hook=unique_object)["callbackPcm"]
    name = descriptor["file"]
    if not isinstance(name, str) or not re.fullmatch(r"[A-Za-z0-9_-]{1,64}\.f32", name):
        raise ValueError("Invalid saved-gain PCM sidecar filename.")
    pcm = evidence.evidence_file(location, name)
    dry = read_bounded(evidence.evidence_file(location, "dry.wav"), len(expected_dry) + 65536)
    with wave.open(BytesIO(dry)) as stream:
        if (stream.getnchannels(), stream.getsampwidth(), stream.getframerate(), stream.readframes(stream.getnframes())) != (
            2, 2, rate, expected_dry
        ):
            raise ValueError("The capture WAV input differs from the saved-gain fixture.")
    files = {"trace.json": trace_data, name: read_bounded(pcm, MAX_PCM), "dry.wav": dry}
    exported = None
    if execution == "offline-export":
        exported = evidence.evidence_file(location, "export.wav")
        files["export.wav"] = read_bounded(exported, 2 * rate * 6 + 65536)
    observed = gain.verify(series, trace, pcm, rate=rate, seek=mode == "seek", loop=mode == "loop",
                           loop_end=loop_end, rendered_wave=exported)
    return {**row, "observation": observed,
            "inputs": {filename: gain.callback.playback.identify(data) for filename, data in files.items()}}, files


def replay(series, directory):
    manifest = read_bounded(evidence.evidence_file(directory, "captures.json"), 65536)
    metadata = json.loads(manifest, object_pairs_hook=unique_object)
    if (not isinstance(metadata, dict) or set(metadata) != {"version", "captures"}
            or type(metadata["version"]) is not int or metadata["version"] != 1
            or not isinstance(metadata["captures"], list) or not 2 <= len(metadata["captures"]) <= 8):
        raise ValueError("Expected a version 1 manifest with two to eight saved-gain captures.")
    oracle = gain.series.verify(series)
    reports = []
    files = {Path("captures.json"): manifest}
    groups = {}
    seen = set()
    for row in metadata["captures"]:
        report, capture_files = replay_capture(directory, series, row)
        capture_id = report["id"]
        if capture_id in seen:
            raise ValueError("Duplicate saved-gain capture ID.")
        seen.add(capture_id)
        files.update({Path(capture_id) / name: data for name, data in capture_files.items()})
        reports.append(report)
        key = (report["execution"], report["mode"], report["sampleRateHz"], report["loopEnd"],
               report["moduleBinary"]["sha256"])
        groups.setdefault(key, []).append(report)
    independent = []
    for captures in groups.values():
        if any(left["host"].casefold() != right["host"].casefold() and
               left["hostBinary"]["sha256"] != right["hostBinary"]["sha256"]
               for index, left in enumerate(captures) for right in captures[index + 1:]):
            independent.append([row["id"] for row in captures])
    if not independent:
        raise ValueError("Expected two distinct recorded hosts for the same fixture mode, rate and CLAP binary.")
    return {"scope": "saved-gain-callback-evidence", "sdkVersion": oracle["sdkVersion"], "abiVersion": oracle["abiVersion"],
            "oracleLibrarySha256": oracle["librarySha256"], "hostIdentityScope": "recorded-identities",
            "independentGroups": independent, "captures": reports}, files


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("series", type=Path, help="Verified native saved-gain series")
    parser.add_argument("directory", type=Path, help="Capture manifest and ordinary evidence files")
    parser.add_argument("--retain", type=Path, help="Copy the validated evidence to a new folder")
    args = parser.parse_args()
    report, files = replay(args.series, args.directory)
    if args.retain is not None:
        args.retain.mkdir()
        for name, data in files.items():
            target = args.retain / name
            target.parent.mkdir(exist_ok=True)
            target.write_bytes(data)
        report, _ = replay(args.series, args.retain)
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
