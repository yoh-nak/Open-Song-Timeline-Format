# SPDX-License-Identifier: MIT
"""Check independent saved instrument state and offline audio recall against an OSTFP."""

import argparse
from importlib import import_module
import json
from math import isfinite
from pathlib import Path
import re
import struct

from ostf_sdk import SDK_VERSION
import instrument_overlap_delivery
import instrument_pressure_delivery
import instrument_gain_master

transfer = import_module("check-instrument-preset-transfer")
audio = import_module("check-retained-dawproject-capture")
RECALL_SCOPE = "independent-native-state-offline-reopen"
MIDI_SCOPE = "same-channel-midi1-overlap"


def check(archive, preset, instrument_id, saved, reopened, saved_state, reopened_state,
          recalled_wave, reopened_wave, control_wave):
    authorized, _, state = transfer.authorize_required_preset(archive, preset, instrument_id)
    if state is None:
        raise ValueError(f"OSTFP preset authorization failed: {authorized['diagnostic']['code']}.")
    if not saved or not reopened:
        raise ValueError("Both native project snapshots are required.")
    if saved_state != state or reopened_state != state:
        raise ValueError("The observed native instrument state differs from the authorized preset.")
    recalled_frames, recalled_pcm = audio.float32_wave(recalled_wave, 2)
    reopened_frames, reopened_pcm = audio.float32_wave(reopened_wave, 2)
    control_frames, control_pcm = audio.float32_wave(control_wave, 2)
    if recalled_frames != reopened_frames or recalled_pcm != reopened_pcm:
        raise ValueError("The delivered PCM differs after reopening the host project.")
    if control_frames != recalled_frames or control_pcm == recalled_pcm:
        raise ValueError("The alternate preset control must render the same extent with different PCM.")
    for pcm in (recalled_pcm, control_pcm):
        samples = [sample for sample, in struct.iter_unpack("<f", pcm)]
        if not all(map(isfinite, samples)) or not any(samples):
            raise ValueError("Both observations must contain finite, non-silent audio.")
    return {"format": "OSTF-InstrumentRecallHostCapture-1", "archiveIdentity": authorized["archiveIdentity"],
            "instrumentId": instrument_id, "suppliedPreset": authorized["suppliedPreset"],
            "savedProjectSha256": transfer.digest(saved), "reopenedProjectSha256": transfer.digest(reopened),
            "savedInstrumentStateSha256": transfer.digest(saved_state),
            "reopenedInstrumentStateSha256": transfer.digest(reopened_state),
            "recalledPcmSha256": transfer.digest(recalled_pcm), "reopenedPcmSha256": transfer.digest(reopened_pcm),
            "controlPcmSha256": transfer.digest(control_pcm), "sampleRateHz": 48000, "channels": 2,
            "frameCount": recalled_frames}


def checked_archive(archive, reviewed_archive_sha256):
    if reviewed_archive_sha256 is not None and transfer.digest(archive) != reviewed_archive_sha256:
        raise ValueError("SDK.STALE_ARTIFACT at /originalIdentity/sha256: the OSTFP differs from the reviewed archive.")
    return archive


def verify(directory, retain=None, *, reviewed_archive_sha256=None):
    files = {}

    def read(name, limit):
        payload = audio.read_bounded(directory / name, limit)
        files[name] = payload
        return payload

    archive = checked_archive(read("source.ostfp", transfer.LIMITS.max_archive_bytes), reviewed_archive_sha256)
    preset = read("preset.bin", 4096)
    capture = json.loads(read("capture.json", 65536))
    if capture["eventScope"] != MIDI_SCOPE or not isinstance(capture["instrumentId"], str):
        raise ValueError("Expected the same-channel MIDI 1.0 state-recall fixture.")
    results = {}
    waveforms = []
    for role in ("primary", "peer"):
        host = capture[role]
        if (not isinstance(host["name"], str) or not host["name"].strip()
                or any(not re.fullmatch(r"[0-9a-f]{64}", host[key])
                       for key in ("hostExecutableSha256", "instrumentExecutableSha256", "savedProjectSha256",
                                   "reopenedProjectSha256", "controlStateSha256"))):
            raise ValueError(f"Invalid host capture metadata for {role}.")
        snapshots = [read(f"{role}/{phase}-project", 8_000_000) for phase in ("saved", "reopened")]
        states = [read(f"{role}/{phase}-state.bin", 4096) for phase in ("saved", "reopened", "control")]
        waves = [read(f"{role}/{phase}.wav", 2_000_000) for phase in ("recalled", "reopened", "control")]
        if not states[2] or states[2] == preset or transfer.digest(states[2]) != host["controlStateSha256"]:
            raise ValueError(f"{role}: alternate preset state differs from its capture record or equals the authorized preset.")
        result = check(archive, preset, capture["instrumentId"], *snapshots, *states[:2], *waves)
        if any(result[key] != host[key] for key in ("savedProjectSha256", "reopenedProjectSha256")):
            raise ValueError(f"{role}: native project differs from its capture record.")
        results[role] = {"host": host, "result": result}
        waveforms.append(audio.float32_wave(waves[0], 2)[1])

    primary, peer = (results[role]["host"] for role in ("primary", "peer"))
    if (primary["name"] == peer["name"] or primary["hostExecutableSha256"] == peer["hostExecutableSha256"]
            or primary["instrumentExecutableSha256"] != peer["instrumentExecutableSha256"]):
        raise ValueError("Expected two distinct hosts using the same instrument binary.")
    if results["primary"]["result"]["frameCount"] != results["peer"]["result"]["frameCount"]:
        raise ValueError("The hosts exported different frame counts.")
    first_difference = next((frame for frame, offset in enumerate(range(0, len(waveforms[0]), 8))
                             if waveforms[0][offset:offset + 8] != waveforms[1][offset:offset + 8]), None)
    max_error = max(abs(left - right) for (left,), (right,) in zip(
        struct.iter_unpack("<f", waveforms[0]), struct.iter_unpack("<f", waveforms[1]), strict=True))
    delivery = (instrument_overlap_delivery.verify(read, waveforms) if (directory / "delivery").is_dir() else None)
    split = (instrument_overlap_delivery.verify_split_instances(read, preset)
             if (directory / "split-instances").is_dir() else None)
    pressure = None
    if (directory / "split-pressure").is_dir():
        if split is None:
            raise ValueError("Split-pressure evidence requires the clean split-instance controls.")
        pressure = instrument_pressure_delivery.verify(read, archive, preset, capture["instrumentId"], split)
    gain = None
    if (directory / "split-gain").is_dir():
        if pressure is None:
            raise ValueError("Isolated gain evidence requires the native pressure and clean controls.")
        gain = instrument_pressure_delivery.verify_gain(read, archive, preset, capture["instrumentId"], split, pressure)
    playback = None
    if (directory / "gain-playback").is_dir():
        if gain is None:
            raise ValueError("Gain playback evidence requires the verified offline gain trial.")
        playback = instrument_pressure_delivery.verify_gain_playback(read, preset, split, gain)
    master = None
    if (directory / "gain-master").is_dir():
        if playback is None:
            raise ValueError("Master evidence requires the verified instrument callback playback captures.")
        master = instrument_gain_master.verify(read, preset, split, gain, playback)
    if retain is not None:
        retain.mkdir()
        for name, data in files.items():
            destination = retain / name
            destination.parent.mkdir(exist_ok=True)
            destination.write_bytes(data)
    return {"scope": RECALL_SCOPE, "eventScope": MIDI_SCOPE, "sdkVersion": SDK_VERSION,
            "hosts": results, "betweenHosts": {"pcmEqual": first_difference is None,
                                                "firstDifferentFrame": first_difference,
                                                "maxAbsoluteError": max_error},
            **({"delivery": delivery} if delivery is not None else {}),
            **({"splitInstances": split} if split is not None else {}),
            **({"splitPressure": pressure} if pressure is not None else {}),
            **({"isolatedGain": gain} if gain is not None else {}),
            **({"isolatedGainPlayback": playback} if playback is not None else {}),
            **({"isolatedGainMaster": master} if master is not None else {}),
            **({"reviewedArchiveSha256": reviewed_archive_sha256} if reviewed_archive_sha256 is not None else {}),
            "inputSha256": {name: transfer.digest(payload) for name, payload in files.items()}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("archive", "preset", "saved", "reopened", "saved_state", "reopened_state", "recalled_wave",
                 "reopened_wave", "control_wave"):
        parser.add_argument(name, type=Path, nargs="?")
    parser.add_argument("--instrument-id")
    parser.add_argument("--evidence", type=Path)
    parser.add_argument("--retain", type=Path)
    parser.add_argument("--archive-sha256", help="SHA-256 from the pre-recall review of the source OSTFP")
    args = parser.parse_args()
    positionals = (args.archive, args.preset, args.saved, args.reopened, args.saved_state, args.reopened_state,
                   args.recalled_wave, args.reopened_wave, args.control_wave, args.instrument_id)
    if args.evidence is not None and any(item is not None for item in positionals):
        parser.error("--evidence uses the retained input layout without positional paths or --instrument-id.")
    if args.evidence is None and (args.retain is not None or any(item is None for item in positionals)):
        parser.error("Supply all capture paths and --instrument-id, or use --evidence.")
    if args.archive_sha256 is not None and not re.fullmatch(r"[0-9a-f]{64}", args.archive_sha256):
        parser.error("Supply a lowercase, 64-character SHA-256 from the archive review.")
    try:
        if args.evidence is not None:
            print(json.dumps(verify(args.evidence, args.retain, reviewed_archive_sha256=args.archive_sha256), indent=2))
            return
        bounded = audio.read_bounded
        archive = checked_archive(bounded(args.archive, transfer.LIMITS.max_archive_bytes), args.archive_sha256)
        result = check(archive, bounded(args.preset, 4096),
                       args.instrument_id, bounded(args.saved, 8_000_000), bounded(args.reopened, 8_000_000),
                       bounded(args.saved_state, 4096), bounded(args.reopened_state, 4096),
                       bounded(args.recalled_wave, 2_000_000), bounded(args.reopened_wave, 2_000_000),
                       bounded(args.control_wave, 2_000_000))
        if args.archive_sha256 is not None:
            result["reviewedArchiveSha256"] = args.archive_sha256
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(1, f"Instrument recall capture failed: {error}\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
