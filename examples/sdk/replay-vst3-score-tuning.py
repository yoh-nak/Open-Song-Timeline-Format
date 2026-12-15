# SPDX-License-Identifier: MIT
"""Replay a saved score-driven Tuning audition without loading the DAW or plug-in."""

from argparse import ArgumentParser
from hashlib import sha256
from importlib import import_module
import json
from math import isfinite
from pathlib import Path
from struct import iter_unpack
import sys

from ostf_sdk import SdkError

planner = import_module("prepare-vst3-score-tuning")
sys.path.insert(0, str(Path(__file__).with_name("tools-editing")))
from check_stacked_note_daw import read_bounded, read_vst3_capture, retain_capture_file
from check_vst3_address_fallback import TOLERANCE, reference_voice
from check_vst3_native_identity import compare_tuning_hosts, read_capture_origin

FRAMES = 10000
VST3_EVENTS = {"note-on": 0, "note-off": 1, "tuning": 4}


def check_events(planned, recorded):
    if len(recorded) != len(planned):
        raise ValueError("The VST3 trace has a different event count from the prepared Score.")
    for expected, actual in zip(planned, recorded, strict=True):
        tuning = expected["kind"] == "tuning"
        address = (-1, -1, 2) if tuning else (0, expected["pitch"], -1)
        pairs = {"frame": expected["frame"], "type": VST3_EVENTS[expected["kind"]], "noteId": expected["noteId"],
                 "bus": 0, "channel": address[0], "key": address[1], "expressionTypeId": address[2], "blockError": 0}
        if any(actual[key] != value for key, value in pairs.items()) or abs(actual["value"] - expected["value"]) > 1e-7:
            visit = f" in Visit {expected['visitId']}" if "visitId" in expected else ""
            raise ValueError(f"VST3 event for {expected['sourceNoteId']}{visit} differs at frame {expected['frame']}.")


def replay(score, directory, track, clip, bend_range, *, retained=None, performance_plan=None):
    if performance_plan is None:
        state, plan = planner.prepare(score, track, clip, bend_range)
        frames = FRAMES
    else:
        state, plan = planner.prepare_visits(score, track, clip, bend_range, performance_plan)
        frames = planner.capture_frames(plan["events"])
    events = plan["events"]
    if max(event["frame"] for event in events) + planner.RELEASE_FRAMES > frames:
        raise ValueError(f"A complete release must fit within the {frames}-frame reference audition.")
    identity = {}
    pcm_by_phase = []
    for phase in ("first", "reopen"):
        folder = directory / phase
        destination = retained / phase if retained is not None else None

        def capture_file(name, limit):
            return retain_capture_file(folder / name, limit, destination / name if destination is not None else None)

        if capture_file("state.bin", len(state)) != state:
            raise ValueError(f"{phase}: extracted adapter state differs from the state prepared from the Score.")
        trace_name = "trace/notes-0.json"
        if destination is not None:
            capture_file(trace_name, 1_000_000)
        trace = read_vst3_capture((destination or folder) / trace_name, planner.RATE, project_end=frames)
        check_events(events, trace["events"])
        pcm = capture_file("audio.f32le", frames * 8)
        if len(pcm) != frames * 8:
            raise ValueError(f"{phase}: expected {frames} stereo Float32 frames.")
        pcm_by_phase.append(pcm)
        identity[phase] = {"traceSha256": trace["sha256"], "pcmSha256": sha256(pcm).hexdigest()}
    if pcm_by_phase[0] != pcm_by_phase[1]:
        raise ValueError("The reopened PCM differs byte-for-byte from the original.")
    peak = score_pcm_error(events, pcm_by_phase[0], frames)
    return {**plan, "status": "verified", "captures": identity, "frames": frames,
            "reopenPcmExactlyEqual": True, "absoluteTolerance": TOLERANCE, "maxAbsoluteError": peak}


def score_pcm_error(events, pcm, frames=FRAMES):
    if len(pcm) != frames * 8:
        raise ValueError(f"Expected {frames} stereo Float32 frames.")
    voices = {}
    for event in events:
        key = event["noteId"]
        if event["kind"] == "note-on":
            voices[key] = [event["frame"], None, event["value"], [], 440 * 2 ** ((event["pitch"] - 69) / 12)]
        elif event["kind"] == "note-off":
            voices[key][1] = event["frame"]
        else:
            frequency = voices[key][4] * 2 ** (20 * (event["value"] - .5))
            voices[key][3].append((event["frame"], frequency))
    peak = 0.0
    for frame, samples in enumerate(iter_unpack("<ff", pcm)):
        expected = sum(reference_voice(frame, begin, end, velocity, frequency_steps=steps, base_frequency=base)
                       for begin, end, velocity, steps, base in voices.values())
        if not all(isfinite(sample) for sample in samples):
            raise ValueError(f"The captured PCM contains a nonfinite value at frame {frame}.")
        peak = max(peak, *(abs(sample - expected) for sample in samples))
    if peak > TOLERANCE:
        raise ValueError("The captured PCM differs from the expected note-isolated Tuning audition.")
    return peak


def replay_pair(directory, retained=None):
    def capture_file(name, limit):
        return retain_capture_file(directory / name, limit, retained / name if retained is not None else None)

    if retained is not None:
        retained.mkdir()
    score = capture_file("score.ostf", planner.INPUT_LIMIT)
    settings = json.loads(capture_file("capture.json", 16_384))
    keys = ("trackId", "clipId", "bendRangeSemitones")
    if (not isinstance(settings, dict) or set(settings) - {"performancePlanId"} != set(keys)
            or not all(isinstance(settings[key], str) and settings[key].strip() for key in keys[:2])
            or type(settings[keys[2]]) not in (int, float) or ("performancePlanId" in settings
                and (not isinstance(settings["performancePlanId"], str) or not settings["performancePlanId"].strip()))):
        raise ValueError("Expected the Score selection and explicit receiver bend range in capture.json.")
    observations, pcm = {}, []
    for role in ("primary", "peer"):
        root = directory / role
        target = retained / role if retained is not None else None
        origin = read_capture_origin(root, target)
        project_ids = {}
        for phase in ("first", "reopen"):
            data = capture_file(f"{role}/{phase}/project.bin", 2_000_000)
            if not data:
                raise ValueError(f"{role}/{phase}: missing native saved project bytes.")
            project_ids[phase] = {"byteLength": len(data), "sha256": sha256(data).hexdigest()}
        report = replay(score, root, *(settings[key] for key in keys), retained=target,
                        performance_plan=settings.get("performancePlanId"))
        audio = read_bounded((target or root) / "first/audio.f32le", report["frames"] * 8)
        if sha256(audio).hexdigest() != report["captures"]["first"]["pcmSha256"]:
            raise ValueError(f"{role}: captured PCM changed during replay.")
        pcm.append(audio)
        observations[role] = {"recordedOrigin": origin, "projectIdentities": project_ids, **report}
    comparison = compare_tuning_hosts([row["recordedOrigin"] for row in observations.values()],
                                      [row["projectIdentities"]["first"] for row in observations.values()], pcm)
    return {"status": "verified", "scope": "score-derived-clap-state-and-vst3-pcm",
            "capabilities": {"pairedScoreTuning": {"status": "verified", **comparison}},
            "observations": observations}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("score", type=Path)
    parser.add_argument("capture", type=Path, nargs="?")
    parser.add_argument("--track", default="lead")
    parser.add_argument("--clip", default="stacked")
    parser.add_argument("--bend-range", type=float)
    parser.add_argument("--performance-plan", help="Select the finite Visit plan for a single capture")
    parser.add_argument("--pair", action="store_true", help="Read the Score and settings in the paired evidence directory")
    parser.add_argument("--retain", type=Path, help="Retain a verified pair's inputs in a new directory")
    args = parser.parse_args()
    if args.pair and (args.capture is not None or args.bend_range is not None or args.performance_plan is not None):
        parser.error("--pair takes only the evidence directory and optional --retain.")
    if not args.pair and (args.capture is None or args.bend_range is None or args.retain is not None):
        parser.error("A single capture requires SCORE CAPTURE and --bend-range.")
    try:
        if args.pair:
            result = replay_pair(args.score, args.retain)
        else:
            result = replay(read_bounded(args.score, planner.INPUT_LIMIT), args.capture, args.track, args.clip,
                            args.bend_range, performance_plan=args.performance_plan)
    except (OSError, ValueError, SdkError) as error:
        parser.exit(1, f"Could not verify the score Tuning capture: {error}\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
