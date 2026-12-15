# SPDX-License-Identifier: MIT
"""Compare two native save/reopen observations with a reviewed DAWproject export."""

import argparse
from fractions import Fraction
from importlib import import_module
import json
import math
from pathlib import Path

EXPORT = import_module("export-visit-dawproject")
FIXTURE = Path(__file__).with_name("musicxml-playback") / "notation-multipart"
PHASES = ("before", "after")


def identity(data):
    return {"sha256": EXPORT.digest(data), "byteLength": len(data)}


def read_bounded(path, limit):
    with path.open("rb") as stream:
        data = stream.read(limit + 1)
    if len(data) > limit:
        raise ValueError(f"{path.name}: evidence exceeds the byte limit")
    return data


def note_gates(track):
    return sorted(tuple(note[key] for key in ("start", "end", "pitch", "velocity")) for note in track["notes"])


def verify_isolation(source, preview):
    routing = preview["overlapRouting"]
    original = EXPORT.preview(source, preview["planId"])
    ungrouped = {track["trackId"]: note_gates(track) for track in original["tracks"]}
    moves = {row["isolatedTrackId"]: row["sourceTrackId"] for row in routing["routes"]}
    regrouped = {identifier: [] for identifier in ungrouped}
    for track in preview["tracks"]:
        identifier = track["trackId"]
        gates = note_gates(track)
        regrouped[moves.get(identifier, identifier)].extend(gates)
        ends = {}
        for start, end, pitch, _ in gates:
            if start < ends.get(pitch, 0):
                raise ValueError(f"{track['name']}: same-pitch gates still overlap on one exported track")
            ends[pitch] = end
    if {identifier: sorted(gates) for identifier, gates in regrouped.items()} != ungrouped:
        raise ValueError("Split tracks differ from the source performance gates.")


def verify(directory, retain=None, *, reviewed_score=False):
    files = {}

    def read(name):
        data = read_bounded(directory / name, EXPORT.LIMITS.max_archive_bytes)
        files[name] = data
        return data

    receipt = json.loads(read("review.json"))
    source = read("source.ostfp")
    project = read("handoff.dawproject")
    isolated = "overlapRouting" in receipt
    if isolated and not reviewed_score:
        raise ValueError("Use --reviewed-score for an overlap-isolated export.")
    preview = EXPORT.preview(source, receipt["planId"], isolate_overlaps=isolated)
    project_hash = identity(project)["sha256"]
    if receipt != {**preview, "dawprojectSha256": project_hash} or project != EXPORT.write_bundle(preview):
        raise ValueError("DAWproject bytes or reviewed preview differ from regeneration")

    if isolated:
        verify_isolation(source, preview)
    oracle = None if reviewed_score else json.loads((FIXTURE / "expected.json").read_bytes())
    if oracle is not None:
        midi_hash = identity((FIXTURE / "playback.mid").read_bytes())["sha256"]
        if midi_hash != oracle["midiSha256"]:
            raise ValueError("Notation MIDI fixture identity changed")
    ppq = preview["ppq"]
    expected = {}
    for track in preview["tracks"]:
        rows = note_gates(track)
        if oracle is not None:
            onsets = sorted((Fraction(start, ppq), pitch) for start, _, pitch, _ in rows)
            if onsets != sorted((Fraction(start, oracle["ppq"]), pitch)
                                for start, pitch in oracle["noteOnsetsByTrack"][track["trackId"]]):
                raise ValueError(f"{track['name']}: preview differs from notation MIDI onsets")
        expected[track["name"]] = rows
    if len(expected) != len(preview["tracks"]):
        raise ValueError("Observation requires distinct track names")

    hosts = {}
    for role in ("primary", "peer"):
        observation = json.loads(read(f"{role}/observation.json"))
        host = observation["implementation"]
        if not isinstance(host, str) or not host.strip() or host in hosts:
            raise ValueError("Supply two distinct host implementation identities")
        if observation["dawprojectSha256"] != project_hash or set(observation["phases"]) != set(PHASES):
            raise ValueError(f"{role}: observation does not identify the imported bytes and both phases")
        observed_ppq = observation["ppq"]
        if type(observed_ppq) is not int or observed_ppq <= 0:
            raise ValueError(f"{role}: invalid observation PPQ")
        native = {}
        for phase in PHASES:
            row = observation["phases"][phase]
            label = f"{role}/{phase}"
            native[phase] = identity(read(f"{label}.project"))
            if row["nativeSha256"] != native[phase]["sha256"]:
                raise ValueError(f"{label}: native project identity differs")
            if row["meter"] != preview["meter"] or not math.isclose(row["tempoBpm"], preview["tempo"], rel_tol=0, abs_tol=1e-12):
                raise ValueError(f"{label}: project clock differs")
            if set(row["noteGates"]) != set(expected):
                raise ValueError(f"{label}: track names differ")
            for name, notes in row["noteGates"].items():
                if len(notes) != len(expected[name]) or any(len(note) != 4 or any(type(v) is not int for v in note) for note in notes):
                    raise ValueError(f"{label}: invalid note gates on {name}")
                normalized = sorted((Fraction(start * ppq, observed_ppq), Fraction(end * ppq, observed_ppq),
                                     pitch, velocity) for start, end, pitch, velocity in notes)
                if normalized != expected[name]:
                    raise ValueError(f"{label}: saved note gates differ on {name}")
        hosts[host] = {"observation": identity(files[f"{role}/observation.json"]), "native": native}

    if retain is not None:
        retain.mkdir()
        for name, data in files.items():
            destination = retain / name
            destination.parent.mkdir(exist_ok=True)
            destination.write_bytes(data)
    result = {"scope": "direct-import-note-and-clock-reopen", "source": identity(source), "dawproject": identity(project),
              "tracks": {name: len(notes) for name, notes in expected.items()}, "tempoBpm": preview["tempo"],
              "meter": preview["meter"], "hosts": hosts}
    if reviewed_score:
        result["reference"] = "reviewed-ostfp"
        if isolated:
            result["overlapRouting"] = preview["overlapRouting"]
    else:
        result["notationMidiSha256"] = midi_hash
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--retain", type=Path)
    parser.add_argument("--reviewed-score", action="store_true",
                        help="Compare with the supplied reviewed OSTFP instead of the notation test fixture.")
    args = parser.parse_args()
    try:
        print(json.dumps(verify(args.directory, args.retain, reviewed_score=args.reviewed_score), indent=2))
    except (KeyError, OSError, TypeError, ValueError, EXPORT.SdkError) as error:
        parser.exit(1, f"{error}\n")
