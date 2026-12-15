# SPDX-License-Identifier: MIT
"""Replay a Transit switch qualified by an earlier 44.1 kHz timing rehearsal."""

from argparse import ArgumentParser
from importlib import import_module
import json
from math import isfinite
from pathlib import Path
from struct import iter_unpack, pack

from ostf_sdk import SdkError

from frozen_restore_boundary import READY_FORMAT, RETAINED_FORMAT, select_frozen_source, sha256_string

case = import_module("check-frozen-transit-mixed-live")
RATE = 44100
PHASES = ("fresh", "reopen")
BINARIES = {"transit.exe", "portable_dsp_sine_poly_clap.clap",
            "portable_dsp_source_selector_clap.clap", "portable_dsp_gain_clap.clap"}


def playback(folder, prefix):
    blocks, skipped, _ = case.seek.playing_capture(folder, prefix, sample_rate=RATE)
    if skipped:
        raise ValueError("The switch capture contains a playback discontinuity.")
    data = b"".join(pack(f"<{len(samples)}f", *samples) for _, samples in blocks)[:case.END * 8]
    if len(data) != case.END * 8:
        raise ValueError("Incomplete switch playback.")
    return data


def instrument(folder, expected_frames):
    trace_file, trace, origin, extent, frames = case.read_note_gates(folder, RATE)
    if frames != expected_frames:
        raise ValueError("The current MIDI gates differ from the qualified rehearsal.")
    pcm = trace["callbackPcm"]
    expected_file = trace_file.with_suffix(".f32")
    if (pcm["file"] != expected_file.name or not pcm["written"] or pcm["channels"] != 2
            or pcm["encoding"] != "float32-interleaved" or pcm["byteOrder"] != "little"
            or pcm["frames"] != extent or pcm["activationFrames"] != extent or extent < origin + case.END):
        raise ValueError("Incomplete direct instrument callback.")
    data = case.seek.routes.read(expected_file, case.seek.CALLBACK_PCM_LIMIT)
    if len(data) != extent * 8:
        raise ValueError("Instrument callback length differs from its evidence.")
    selected = data[origin * 8:(origin + case.END) * 8]
    if not all(isfinite(value) for value, in iter_unpack("<f", selected)):
        raise ValueError("The direct instrument produced a nonfinite sample.")
    return selected


def compare(folder, rehearsal, expected_frames, request):
    boundary = case.STARTS[1] * 8
    native = instrument(folder, expected_frames)
    if native != instrument(rehearsal, expected_frames):
        raise ValueError("The native callback PCM changed after rehearsal.")
    selected = playback(folder, "source-select")
    retained = playback(rehearsal, "source-select")
    if (selected[:request * 8] != retained[:request * 8] or selected[boundary:] != native[boundary:]
            or selected[boundary:] == retained[boundary:]):
        raise ValueError("The selector audio does not demonstrate the qualified source switch.")
    master = playback(folder, "mix")
    rehearsal_master = playback(rehearsal, "mix")
    max_peer_error = 0
    audible_peer = False
    streams = (iter_unpack("<f", data[boundary:]) for data in (master, selected, rehearsal_master, retained))
    for (total,), (lead,), (old_total,), (old_lead,) in zip(*streams, strict=True):
        peer = old_total - old_lead
        audible_peer |= peer != 0
        max_peer_error = max(max_peer_error, abs((total - lead) - peer))
    if not audible_peer or max_peer_error > 1 / case.audio.SCALE:
        raise ValueError("The peer route did not continue unchanged within PCM24 tolerance.")
    return {"frames": case.END, "nativePcmSha256": case.mixed.digest(native),
            "selectorPcmSha256": case.mixed.digest(selected), "masterPcmSha256": case.mixed.digest(master),
            "maxPeerDifferenceInPcm24Codes": max_peer_error * case.audio.SCALE}


def read_project(folder, phase, stage):
    return case.seek.routes.read(folder / f"{phase}-{stage}.transit", case.seek.PROJECT_LIMIT)


def verify(evidence, pin, rehearsal, capture, *, device_label):
    proof = case.verify(evidence, pin, rehearsal, device_label=device_label, resampled_rate=RATE)
    payloads, state, basis, _ = case.mixed.inputs(evidence, pin)
    for name in ("lead.wav", "peer.wav"):
        expected_wave = payloads[name]
        if case.seek.routes.read(capture / "Audio Files" / name, len(expected_wave)) != expected_wave:
            raise ValueError(f"The switch capture uses different media: {name}.")
    runs = {}
    binaries = None
    for phase in PHASES:
        folder = capture / phase
        report = case.seek.json_file(folder / "selection.json")
        current = read_project(capture, phase, "readback")
        previous = read_project(rehearsal, phase, "readback")
        saved = read_project(capture, phase, "saved")
        case.inspect(current, state, 1)
        case.inspect(saved, state, 0)
        before_save, after_save = map(json.loads, (current, saved))
        for settings in (before_save, after_save):
            settings.pop("name")
            selector_state = settings["tracks"][0]["mixer"]["inserts"][0]
            selector_state.pop("params")
            selector_state.pop("state")
        if before_save != after_save:
            raise ValueError("The host changed settings other than the lead selector.")
        if (report["device"] != device_label
                or report["rehearsalReadbackSha256"] != case.mixed.digest(previous)
                or not all(report[key]["playing"] for key in ("before", "request", "after", "end"))):
            raise ValueError("The qualified run differs from its device or rehearsal evidence.")
        supplied_binaries = report["binaries"]
        if (set(supplied_binaries) != BINARIES or not all(map(sha256_string, supplied_binaries.values()))
                or (binaries is not None and supplied_binaries != binaries)):
            raise ValueError("The two switch runs report different host or CLAP binaries.")
        binaries = supplied_binaries
        request = report["request"]["position"]
        if not 10240 <= request <= report["after"]["position"] < case.STARTS[1] or report["end"]["position"] < case.END:
            raise ValueError("The host did not issue the switch during the verified silent gap.")
        binding = {**basis, "sampleRateHz": RATE,
                   "routeId": f"transit/{phase}/{case.mixed.digest(current)}"}
        expected_frames = proof["runs"][phase]["reviewedFrames"]
        timing = case.timing_from_rehearsal(binding, current, previous, proof["runs"][phase]["transportEventFrames"], request)
        prepared = {"format": READY_FORMAT, "binding": binding, "readbackSha256": case.mixed.digest(state),
                    "readyFrame": request}
        retained = {"format": RETAINED_FORMAT, "binding": binding,
                    "verifiedWaveSha256": case.mixed.digest(payloads["lead.wav"])}
        decision = select_frozen_source(binding, retained, prepared, expected_frames=expected_frames, timing=timing)
        if (report["binding"] != binding or report["timing"] != timing or report["ready"] != prepared
                or report["retained"] != retained or report["decision"] != decision
                or decision["selectedSource"] != "native" or report["response"] != {"value": 0}):
            raise ValueError("The recorded switch is not supported by the qualified timing receipt.")
        runs[phase] = {**compare(folder, rehearsal / phase, expected_frames, request),
                       "transportEventFrames": expected_frames, "switchCommandThroughFrame": report["after"]["position"]}
    for field in ("nativePcmSha256", "selectorPcmSha256", "masterPcmSha256"):
        if runs["fresh"][field] != runs["reopen"][field]:
            raise ValueError("Qualified playback changed across process restart.")
    return {"scope": "transit-mixed-rehearsal-qualified-native-callbacks", "sampleRateHz": RATE,
            "suiteSha256": pin, "runs": runs}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("evidence", type=Path)
    parser.add_argument("rehearsal", type=Path)
    parser.add_argument("capture", type=Path)
    parser.add_argument("--suite-sha256", required=True)
    parser.add_argument("--device-label", required=True)
    args = parser.parse_args()
    try:
        print(json.dumps(verify(args.evidence, args.suite_sha256, args.rehearsal, args.capture,
                                device_label=args.device_label), indent=2))
    except (KeyError, OSError, SdkError, TypeError, ValueError) as error:
        parser.exit(1, f"Qualified Transit switch replay failed: {error}\n")


if __name__ == "__main__":
    main()
