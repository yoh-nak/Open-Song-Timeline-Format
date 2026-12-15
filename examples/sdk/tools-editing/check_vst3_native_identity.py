# SPDX-License-Identifier: MIT
"""Verify native VST3 IDs, note-scoped expression and exact PCM after reopening."""

from argparse import ArgumentParser
from hashlib import sha256
import json
from math import isfinite
from pathlib import Path
from re import fullmatch
from struct import iter_unpack

from check_stacked_note_daw import assess_vst3_traces, read_vst3_capture, retain_capture_file
from check_vst3_address_fallback import FRAMES, RATE, TOLERANCE, reference_voice
from check_vst3_note_trace import compare

NOTES = [
    {"instanceId": "instrument", "channel": 0, "pitch": 69, "startFrame": 0, "endFrame": 4800},
    {"instanceId": "instrument", "channel": 0, "pitch": 69, "startFrame": 2400, "endFrame": 7200},
]
EXPECTED_IDS = [17, 23, 17, 17, 23]
TUNING_TYPE = 2
TUNING = ((3600, .55, 880), (4200, .45, 220), (4600, .5, 440))


def assess(trace, reopen, pcm, reopened_pcm, project_identity, *, tuning=False):
    if compare([trace], [reopen])["status"] != "matched":
        raise ValueError("VST3 event positions, values or IDs changed after reopening.")
    delivery = assess_vst3_traces({"projectIdentity": project_identity, "notes": NOTES}, RATE,
                                  {"instrument": trace}, None if tuning else (3600, 0, .125))
    if delivery["status"] != "matched":
        raise ValueError("Native VST3 delivery failed: " + ", ".join(
            sorted({item["code"] for item in delivery["diagnostics"]})))
    ids = [17, 23, 17, 17, 17, 17, 23] if tuning else EXPECTED_IDS
    if [event["noteId"] for event in trace["events"]] != ids:
        raise ValueError("The received native IDs do not match the saved fixture schedule.")
    if tuning:
        controls = [(event["frame"], event["bus"], event["expressionTypeId"], event["value"])
                    for event in trace["events"] if event["type"] == 4 and event["noteId"] == 17]
        if controls != [(frame, 0, TUNING_TYPE, value) for frame, value, _ in TUNING]:
            raise ValueError("VST3 Tuning must target note 17 at the three authored frames and values.")
    if len(pcm) != FRAMES * 8 or pcm != reopened_pcm:
        raise ValueError("Expected complete identical stereo Float32 PCM after reopening.")
    peak = 0.0
    frequency_steps = tuple((frame, frequency) for frame, _, frequency in TUNING) if tuning else ()
    for frame, samples in enumerate(iter_unpack("<ff", pcm)):
        if not all(isfinite(value) for value in samples):
            raise ValueError("The PCM contains nonfinite values.")
        expected = (reference_voice(frame, 0, 4800, .5, expression_gain=1 if tuning else .5,
                                    frequency_steps=frequency_steps) +
                    reference_voice(frame, 2400, 7200, .75))
        peak = max(peak, *(abs(value - expected) for value in samples))
    if peak > TOLERANCE:
        raise ValueError("The native VST3 PCM exceeds the error allowed by the two-voice reference.")
    return {"status": "verified", "delivery": delivery, "sampleRateHz": RATE, "frames": FRAMES,
            "reopenedTraceSha256": reopen["sha256"], "pcmSha256": sha256(pcm).hexdigest(),
            "reopenedPcmExactlyEqual": True, "maxAbsoluteError": peak, "absoluteTolerance": TOLERANCE}


def verify(directory, project_path=None, retained=None, *, tuning=False):
    if retained is not None:
        retained.mkdir()

    def source(name, limit, original=None):
        return retain_capture_file(original or directory / name, limit, retained / name if retained else None)

    project = source("project.bin", 2_000_000, project_path)
    if not project:
        raise ValueError("Expected nonempty saved project bytes.")
    traces = []
    for name in ("trace/notes-0.json", "reopen/trace/notes-0.json"):
        source(name, 1_000_000)
        trace = read_vst3_capture((retained or directory) / name, RATE, project_end=FRAMES)
        if trace["processModes"] != [0]:
            raise ValueError("The adapter receipt must record VST3 realtime process mode (0).")
        traces.append(trace)
    result = assess(*traces, source("audio.f32le", FRAMES * 8), source("reopen/audio.f32le", FRAMES * 8),
                    {"sha256": sha256(project).hexdigest(), "byteLength": len(project)}, tuning=tuning)
    expression = {"noteScopedTuning": {"status": "verified", "noteId": 17,
                                       "otherNoteId": 23, "frames": [frame for frame, _, _ in TUNING]}} if tuning else {
        "noteScopedVolume": {"status": "verified", "frame": 3600, "noteId": 17}}
    result["capabilities"] = {
        "nativeNoteIdentity": {"status": "verified", "scope": "host-clock-adapter-fixture"},
        **expression,
        "savedProjectReopen": {"status": "verified", "scope": "adapter-placement-and-output"},
    }
    return result


def read_capture_origin(root, target=None):
    origin = json.loads(retain_capture_file(root / "origin.json", 16_384, target / "origin.json" if target else None))
    labels = ("hostBuild", "os", "architecture", "captureMode")
    digests = ("hostExecutableSha256", "adapterSha256", "vst3ModuleSha256")
    if (not isinstance(origin, dict) or set(origin) != set((*labels, *digests))
            or any(not isinstance(origin[key], str) or not origin[key].strip() for key in labels)
            or any(not isinstance(origin[key], str) or not fullmatch(r"[0-9a-f]{64}", origin[key])
                   for key in digests)):
        raise ValueError(f"Expected recorded host and adapter identities for {root.name}.")
    return origin


def compare_tuning_hosts(origins, project_identities, pcm):
    first, second = origins
    if first["hostExecutableSha256"] == second["hostExecutableSha256"] or project_identities[0] == project_identities[1]:
        raise ValueError("The paired capture must identify distinct host executables and saved projects.")
    if any(first[key] != second[key] for key in ("adapterSha256", "vst3ModuleSha256")):
        raise ValueError("Both hosts must use the same adapter and VST3 module.")
    left, right = pcm
    peak = max(abs(a - b) for (a,), (b,) in zip(iter_unpack("<f", left), iter_unpack("<f", right), strict=True))
    if peak > TOLERANCE:
        raise ValueError("The two hosts' PCM differs beyond the allowed Float32 tolerance.")
    return {"samePcmBytes": left == right, "maxAbsoluteDifference": peak, "absoluteTolerance": TOLERANCE}


def verify_tuning_pair(directory, retained=None):
    if retained is not None:
        retained.mkdir()
    observations, pcm = {}, {}
    for role in ("primary", "peer"):
        root = directory / role
        target = retained / role if retained is not None else None
        result = verify(root, retained=target, tuning=True)
        origin = read_capture_origin(root, target)
        data = retain_capture_file((target or root) / "audio.f32le", FRAMES * 8, None)
        if sha256(data).hexdigest() != result["pcmSha256"]:
            raise ValueError(f"PCM for {role} changed after the fixture replay.")
        observations[role] = {"recordedOrigin": origin, **result}
        pcm[role] = data
    comparison = compare_tuning_hosts([item["recordedOrigin"] for item in observations.values()],
                                      [item["delivery"]["projectIdentity"] for item in observations.values()],
                                      list(pcm.values()))
    return {
        "status": "verified",
        "scope": "host-clock-adapter-fixture-with-recorded-distinct-hosts",
        "capabilities": {"pairedNoteScopedTuning": {"status": "verified", "noteId": 17,
                                                     "otherNoteId": 23, **comparison}},
        "observations": observations,
    }


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--project", type=Path, help="Saved project bytes, default DIRECTORY/project.bin")
    parser.add_argument("--retain", type=Path)
    schedule = parser.add_mutually_exclusive_group()
    schedule.add_argument("--tuning", action="store_true", help="Require the Tuning fixture schedule")
    schedule.add_argument("--tuning-pair", action="store_true", help="Check primary and peer Tuning captures")
    args = parser.parse_args()
    if args.tuning_pair and args.project:
        parser.error("--tuning-pair uses the saved project in each capture.")
    try:
        result = (verify_tuning_pair(args.directory, args.retain) if args.tuning_pair else
                  verify(args.directory, args.project, args.retain, tuning=args.tuning))
    except (OSError, ValueError) as error:
        result = {"status": "refused", "diagnostics": [{"code": "vst3-native-id-evidence", "cause": str(error)}]}
    print(json.dumps(result, indent=2))
    return int(result["status"] != "verified")


if __name__ == "__main__":
    raise SystemExit(main())
