# SPDX-License-Identifier: MIT
"""Replay retained DAWproject sidechain audio and normalized receiver routing observations."""

from argparse import ArgumentParser
from importlib import import_module
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from ostf_sdk import SDK_VERSION, SdkError
from preset_map_inputs import unique_object

checker = import_module("check-sidechain-dawproject-receiver")
evidence = import_module("replay-basic-graph-callback")
FORMAT = "OSTF-SidechainDawprojectRouting-1"
PHASES = {
    "mutedImport": "muted-import", "active": "active", "detached": "detached", "undo": "undo", "reopened": "reopened",
}


def verify_route(observation, report, measured):
    if (observation.get("format") != FORMAT or observation.get("archive") != report["archive"]
            or observation.get("dawproject") != report["dawproject"] or observation.get("clock") != report["clock"]):
        raise ValueError("The routing observation identifies a different handoff or playback range.")
    return verify_phases(observation, report, measured, tuple(PHASES))


def verify_phases(observation, report, measured, phase_names, *, tap_point="postFader"):
    host = observation["host"]
    if (set(host) != {"name", "version", "os", "architecture"}
            or any(not isinstance(text, str) or not 1 <= len(text) <= 100
                   or text.strip() != text or not text.isprintable() for text in host.values())):
        raise ValueError("Expected the receiving host name, version, OS and architecture.")
    phases = observation["phases"]
    if set(phases) != set(phase_names):
        raise ValueError("The required routing observations are missing or have extra phases.")
    tracks = phases[phase_names[0]]["tracks"]
    if (set(tracks) != {"program", "detector"}
            or any(not isinstance(value, str) or not 1 <= len(value) <= 128 for value in tracks.values())
            or tracks["program"] == tracks["detector"]):
        raise ValueError("Expected distinct receiver program and detector IDs.")
    device = {"format": report["port"]["format"], "pluginId": report["port"]["plugin_id"], "state": report["nativeState"]}
    route = {"sourceTrackId": tracks["detector"], "destination": "device-sidechain", "tapPoint": tap_point}
    for phase in phase_names:
        row = phases[phase]
        imported = phase == "mutedImport"
        if row["project"] != measured["savedProjects"][phase] or row["pcm"] != measured["captures"][phase]["output"]:
            raise ValueError(f"{phase}: the route observation does not identify the saved project and bounce.")
        if row["tracks"] != tracks:
            raise ValueError(f"{phase}: program and detector IDs changed.")
        if (row["detector"] != {"output": "main" if imported else "none", "muted": imported,
                                "faderGainDb": 0, "pan": 0, "otherDestinations": []}
                or row["detector"]["muted"] is not imported):
            raise ValueError(f"{phase}: the detector's audible output, mute, pan or gain differs.")
        if row["device"] != (None if imported else device):
            raise ValueError(f"{phase}: the receiving plug-in or saved state differs from the OSTFP.")
        if row["route"] != (route if phase in ("active", "undo", "reopened") else None):
            raise ValueError(f"{phase}: expected the saved detector to feed only the requested sidechain.")
    return host


def replay(directory):
    limits = {
        "source.ostfp": checker.exporter.LIMITS.max_archive_bytes,
        "handoff.dawproject": checker.exporter.LIMITS.max_archive_bytes,
        "export.json": 65536,
        "routing.json": 65536,
        **{f"{stem}.wav": 1024 * 1024 for stem in PHASES.values()},
        **{f"{stem}.project": 8 * 1024 * 1024 for stem in PHASES.values()},
    }
    files = {name: checker.exporter.bounded_file(evidence.evidence_file(directory, name), limit)
             for name, limit in limits.items()}
    review = json.loads(files["export.json"], object_pairs_hook=unique_object)
    routing = json.loads(files["routing.json"], object_pairs_hook=unique_object)
    with TemporaryDirectory() as temporary:
        snapshot = Path(temporary)
        for filename, data in files.items():
            (snapshot / filename).write_bytes(data)
        host = routing["host"]
        measured = checker.check(
            files["source.ostfp"], review, files["handoff.dawproject"],
            bounces={phase: snapshot / f"{stem}.wav" for phase, stem in PHASES.items()},
            projects={phase: snapshot / f"{stem}.project" for phase, stem in PHASES.items()},
            host_build=" ".join(host[key] for key in ("name", "version", "os", "architecture")),
        )
    host = verify_route(routing, review, measured)
    if not measured["matches"]:
        raise ValueError("The receiver bounces differ from the dry or sidechain PCM references.")
    return {"scope": "sidechain-dawproject-receiver-evidence", "sdkVersion": SDK_VERSION,
            "routingEvidence": "receiver-reported-with-artifact-identities", "host": host,
            "comparison": measured, "inputs": {name: checker.exporter.identity(data) for name, data in files.items()}}, files


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--retain", type=Path)
    args = parser.parse_args()
    try:
        result, files = replay(args.directory)
        if args.retain is not None:
            args.retain.mkdir()
            for name, data in files.items():
                (args.retain / name).write_bytes(data)
    except (KeyError, OSError, TypeError, ValueError, SdkError) as error:
        parser.exit(1, f"Could not replay saved sidechain DAWproject evidence: {error}\n")
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
