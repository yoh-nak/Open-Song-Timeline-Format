# SPDX-License-Identifier: MIT
"""Check a recovered preset against a receiving host's timeline-aligned master capture."""

from argparse import ArgumentParser
from importlib import import_module
from io import BytesIO
import json
from pathlib import Path
from struct import iter_unpack, pack_into
import wave

from ostf_sdk import SDK_VERSION
from preset_map_inputs import read_bounded, unique_object

receiver = import_module("receive-retained-effect")
PHASES = ("restored", "withdrawn", "reopened")
MAX_CAPTURE_FRAMES = 262144
MAX_SILENCE_PEAK = 1e-15


def identity(data):
    return {"byteLength": len(data), "sha256": receiver.digest(data)}


def master_pcm(payload, rate, first, last, frames, armed):
    with wave.open(BytesIO(payload), "rb") as stream:
        if stream.getparams()[:4] != (1, 2, rate, last - first):
            raise ValueError("Expected the reviewed mono PCM16 source at the host sample rate.")
        samples = stream.readframes(last - first)
    if len(samples) != 2 * (last - first):
        raise ValueError("The reviewed WAV is truncated.")
    silence = bytes(8 * frames)
    if not armed:
        return silence
    stereo = bytearray(silence)
    for frame, (sample,) in enumerate(iter_unpack("<h", samples), start=first):
        value = sample / 32768
        pack_into("<ff", stereo, frame * 8, value, value)
    if not any(stereo):
        raise ValueError("The recovered source is silent and cannot qualify a switch.")
    return stereo


def replay(directory, archive_sha256, receipt_sha256, capture_sha256):
    source = read_bounded(directory / "recovery.ostfp", receiver.LIMITS.max_archive_bytes)
    receipt = read_bounded(directory / "recovery-receipt.json", 65536)
    capture = read_bounded(directory / "capture.json", 65536)
    for label, raw, expected in (("OSTFP", source, archive_sha256),
                                 ("review receipt", receipt, receipt_sha256),
                                 ("capture", capture, capture_sha256)):
        if receiver.digest(raw) != expected:
            raise ValueError(f"The {label} differs from the reviewed SHA-256.")
    preset = read_bounded(directory / "external-preset.bin", receiver.PRESET_LIMIT)
    inventory = read_bounded(directory / "missing-inventory.json", 65536)
    recovered, payload = receiver.prepare(source, receipt, receipt_sha256, inventory, external_preset=preset)
    withdrawn, refused_wave = receiver.prepare(source, receipt, receipt_sha256, inventory)
    if (payload is None or recovered.get("status") != "retained-audio" or refused_wave is not None
            or withdrawn.get("code") != "HANDOFF_PREVIEW_BLOCKED"
            or not any(row["code"] == "SDK.UNRESOLVED_RESOURCE" and row["targetId"] == "required-preset"
                       for row in withdrawn["findings"])):
        raise ValueError("Expected success only while the required preset is supplied.")

    observed = json.loads(capture, object_pairs_hook=unique_object)
    first, last = recovered["targetFrameRange"]
    expected = {"archive": identity(source), "review": identity(receipt), "preset": identity(preset),
                "wave": identity(payload), "targetId": recovered["targetId"], "range": [first, last]}
    if observed["format"] != "OSTF-RetainedPresetMaster-1" or observed["source"] != expected:
        raise ValueError("The observation does not identify the recovered OSTFP and frame range.")
    rate, frames = observed["sampleRateHz"], observed["frames"]
    if (type(rate) is not int or rate <= 0 or type(frames) is not int
            or not 0 < first < last < frames <= MAX_CAPTURE_FRAMES
            or observed["channels"] != 2 or set(observed["phases"]) != set(PHASES)
            or not all(isinstance(observed[field], str) and observed[field].strip()
                       for field in ("host", "audioBackend"))):
        raise ValueError("Expected a complete stereo master capture with a guard on each side.")
    expected_audio = master_pcm(payload, rate, first, last, frames, True)
    saved_project = read_bounded(directory / "recovered.project", 8 * 1024 * 1024)
    processes = set()
    results = {}
    for phase in PHASES:
        row = observed["phases"][phase]
        pid, ready = row["processId"], row["readyFrame"]
        armed = phase != "withdrawn"
        block = row["blockFrames"]
        valid_ready = type(ready) is int and (0 < ready < first if armed else ready == -1)
        if (type(pid) is not int or pid <= 0 or pid in processes or not valid_ready
                or row["admitted"] is not armed or row["discontinuities"] != 0
                or row["frames"] != frames or row["sampleRateHz"] != rate
                or type(block) is not int or not 1 <= block <= 65536):
            raise ValueError(f"{phase}: incomplete live capture or invalid boundary admission.")
        if armed and row["project"] != identity(saved_project):
            raise ValueError(f"{phase}: the capture identifies a different saved project.")
        pcm = read_bounded(directory / f"{phase}.f32le", frames * 8)
        if row["pcm"] != identity(pcm) or len(pcm) != frames * 8:
            raise ValueError(f"{phase}: captured master PCM differs from its recorded identity.")
        reference = expected_audio if armed else bytes(frames * 8)
        silence_peak = 0.0
        for index, ((actual,), (wanted,)) in enumerate(
                zip(iter_unpack("<f", pcm), iter_unpack("<f", reference), strict=True)):
            if wanted == 0 and abs(actual) <= MAX_SILENCE_PEAK:
                silence_peak = max(silence_peak, abs(actual))
            elif actual != wanted:
                raise ValueError(f"{phase}: master PCM differs at frame {index // 2}, channel {index % 2}.")
        processes.add(pid)
        results[phase] = {"processId": pid, "readyFrame": ready, "blockFrames": row["blockFrames"],
                          "matchedStereoFrames": frames, "admitted": armed, "silencePeak": silence_peak}
    return {"sdkVersion": SDK_VERSION, "scope": "retained-preset-master-callback",
            "host": observed["host"], "audioBackend": observed["audioBackend"],
            "sampleRateHz": rate, "source": expected, "phases": results}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--archive-sha256", required=True)
    parser.add_argument("--receipt-sha256", required=True)
    parser.add_argument("--capture-sha256", required=True)
    parser.add_argument("--callback-sha256", help="Also replay the second host callback evidence")
    args = parser.parse_args()
    result = replay(args.directory, args.archive_sha256, args.receipt_sha256, args.capture_sha256)
    if args.callback_sha256 is not None:
        callback = import_module("retained_preset_callback_replay")
        result["callback"] = callback.replay(args.directory, result, args.callback_sha256)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
