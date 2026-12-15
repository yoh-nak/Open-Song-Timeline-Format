# SPDX-License-Identifier: MIT
"""Replay captured Transit master audio after verified or mismatched instrument readback."""

from argparse import ArgumentParser
from base64 import b64decode
from copy import deepcopy
from fractions import Fraction
from importlib import import_module
import json
from pathlib import Path
from wave import Error as WaveError

from ostf_sdk import SDK_VERSION, SdkError

seek = import_module("check-frozen-transit-seek")
routes, audio, mix = seek.routes, seek.audio, seek.mix
STARTS = (4096, 32768, 49152, 110592)
CUE = STARTS[-1]
END = CUE + seek.PEER_DELAY + audio.FRAMES
INSTRUMENT = "clap:org.ostf.portable-dsp.sine-poly-preview"
SAMPLES_PER_TICK = 25  # 48 kHz, 120 BPM, 960 ticks per quarter note
NATIVE_OFFSET = round(Fraction(CUE, SAMPLES_PER_TICK)) * SAMPLES_PER_TICK - CUE


def expected_mix(waves, gains, native):
    expected = [0.0] * (END * 2)
    for index, (wave, gain) in enumerate(zip(waves, gains, strict=True)):
        retained = audio.samples(audio.read_capture(wave))
        for start in STARTS:
            stem = retained
            if native and not index and start == CUE:
                stem = audio.expected(0.5)
                start += NATIVE_OFFSET
            for at, sample in enumerate(stem, (start + index * seek.PEER_DELAY) * 2):
                expected[at] += gain * sample
    return [round(sample) for sample in expected]


def verify_projects(capture, phase, plan, waves, state, selection):
    readback = seek.json_file(capture / f"{phase}-readback.transit")
    saved = seek.json_file(capture / f"{phase}-saved.transit")
    for project, selected in ((readback, False), (saved, selection == "native")):
        if project["sample_rate"] != audio.RATE or project["tempo"]["tempos"] != [{"tick": 0, "bpm": 120}]:
            raise ValueError("The native session differs from the fixture sample rate or tempo.")
        tracks = project["tracks"]
        lead, _, _, candidate, _ = tracks
        if (candidate["kind"] != "Instrument" or candidate["name"] != "Candidate"
                or candidate["instrument"]["plugin"] != INSTRUMENT
                or b64decode(candidate["instrument"]["state"], validate=True) != state
                or candidate["instrument"]["params"] or candidate["instrument"]["bypass"]
                or not candidate["instrument"]["active"]):
            raise ValueError("The saved native state or instrument identity differs from readback.")
        if candidate["mixer"]["mute"] is not (not selected) or lead["mixer"]["mute"] is not selected:
            raise ValueError("The saved source route differs from the selected source.")
        candidate_mixer = {**candidate["mixer"], "mute": False}
        if candidate_mixer != {**lead["mixer"], "mute": False}:
            raise ValueError("The candidate and retained source must have the same mixer settings.")
        playlist, = candidate["playlists"]
        clip, = playlist["clips"]
        sequence = clip["content"]["Midi"]["sequence"]
        note, = sequence["notes"]
        if (clip["start"] != CUE or clip["length"] != audio.FRAMES or clip["muted"] or sequence["ctrls"]
                or (note["pitch"], note["velocity"], note["channel"], note["start"], note["length"])
                != (69, 80, 0, 40, 123)):
            raise ValueError("The native clip differs from the expected note and position.")
        retained = deepcopy(project)
        retained["tracks"].pop(3)
        retained["tracks"][0]["mixer"]["mute"] = False
        seek.verify_saved_project(retained, plan, capture, waves, STARTS)


def approved_fixture_state(evidence):
    source = routes.read(evidence / "source.ostfp", routes.receiver.LIMITS.max_archive_bytes)
    review = routes.read(evidence / "review.json", routes.receiver.MAX_MAP)
    inventory = routes.read(evidence / "peer-readback/inventory.json", routes.receiver.MAX_MAP)
    default, files = routes.receiver.prepare(source, review, routes.digest(review), {"clap": inventory})
    lead = default["tracks"][0]
    approved = files[lead["path"]]
    if approved != b"PDSP\x01\0\0\0\0\0\x00\x3f":
        raise ValueError("The approved fixture is not the reviewed half-gain sine state.")
    return approved


def verify(evidence, suite_sha256, capture):
    _, plan, waves, _ = seek.approved_inputs(evidence, suite_sha256)
    approved = approved_fixture_state(evidence)
    gains = mix.route_gains(mix.mixer_routes(plan))
    results = {}
    for phase, selection in (("fresh", "native"), ("stale", "retained")):
        folder = capture / phase
        report = seek.json_file(folder / "selection.json")
        state = bytes.fromhex(report["stateHex"])
        actual = "native" if state == approved else "retained"
        controls = [report[name] for name in ("before", "located", "readbackAt", "selectionAt", "end")]
        positions = [row["position"] for row in controls]
        if (not all(row["playing"] for row in controls) or positions != sorted(positions)
                or not 18432 <= positions[0] < STARTS[1] or not seek.LOCATE <= positions[1] <= positions[3] < CUE
                or positions[4] < END or report["locate"]["at"] != seek.LOCATE or report["cue"] != CUE
                or report["device"] != "No hardware (silent)" or report["approvedStateHex"] != approved.hex()
                or actual != selection or report["source"] != actual):
            raise ValueError("The source decision is inconsistent with the reported post-seek readback.")
        verify_projects(capture, phase, plan, waves, state, selection)
        blocks, skipped, pcm_sha = seek.playing_capture(folder)
        (left, right), = skipped
        last, tail = blocks[-1]
        if not positions[0] <= left < STARTS[2] or right != seek.LOCATE or last + len(tail) // 2 < END:
            raise ValueError("Playing callbacks do not cover the actual seek and complete cue.")
        expected = expected_mix(waves, gains, actual == "native")
        error = max(abs(round(sample * audio.SCALE) - (expected[i] if i < len(expected) else 0))
                    for frame, block in blocks for i, sample in enumerate(block, frame * 2))
        if error > 1:
            raise ValueError(f"{phase}: the played mixer output differs by {error} PCM24 codes.")
        results[phase] = {"source": actual, "seek": skipped[0], "readbackFrame": positions[2],
                          "selectionFrame": positions[3], "playingCallbacks": len(blocks),
                          "maxPcm24Difference": error, "masterPcmSha256": pcm_sha}
    return {"sdkVersion": SDK_VERSION, "scope": "transit-preloaded-native-source-selection-at-later-cue",
            "suiteSha256": suite_sha256, "cueFrame": CUE, "observedNativeOffsetFrames": NATIVE_OFFSET,
            "runs": results}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("evidence", type=Path)
    parser.add_argument("capture", type=Path)
    parser.add_argument("--suite-sha256", required=True)
    args = parser.parse_args()
    try:
        print(json.dumps(verify(args.evidence, args.suite_sha256, args.capture), indent=2))
    except (EOFError, KeyError, OSError, SdkError, TypeError, ValueError, WaveError) as error:
        parser.exit(1, f"Could not replay the Transit native source decision: {error}\n")


if __name__ == "__main__":
    main()
