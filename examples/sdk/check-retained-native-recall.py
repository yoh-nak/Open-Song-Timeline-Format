# SPDX-License-Identifier: MIT
"""Verify two saved gain-effect recalls against the reviewed OSTFP and its dry input."""

import argparse
from importlib import import_module
from io import BytesIO
import json
from pathlib import Path
import struct
import wave

from ostf_sdk import SDK_VERSION
from ostfp_handoff_preview import LIMITS, digest, mono_pcm16
from preset_map_inputs import read_bounded


RECEIVER = import_module("receive-retained-effect")
CAPTURE = import_module("check-retained-dawproject-capture")
GAIN = import_module("place-external-ostfp-audio")
PHASES = ("before", "after")


def verify(directory, retain=None):
    files = {}

    def read(name, limit):
        payload = read_bounded(directory / name, limit)
        files[name] = payload
        return payload

    archive = read("source.ostfp", LIMITS.max_archive_bytes)
    receipt = read("receipt.json", 65536)
    dry = read("dry.wav", LIMITS.max_expanded_bytes)
    expected_gain = 0.75
    reference_state = GAIN.GAIN_HEADER + struct.pack("<f", expected_gain)
    hosts = {}
    comparison = None
    for role in ("primary", "peer"):
        inventory = read(f"{role}/scan.json", RECEIVER.inventory_contract.INVENTORY_LIMIT)
        selection, state = RECEIVER.prepare(archive, receipt, digest(receipt), inventory, select_native=True)
        if (state != reference_state or selection["nativeDiscovery"]["renderer"] !=
                {"kind": "clap", "id": GAIN.GAIN_PLUGIN}):
            raise ValueError(f"{role}: expected the reviewed native gain state.")
        if selection != json.loads(read(f"{role}/selection.json", 65536)):
            raise ValueError(f"{role}: saved selection differs from the replayed scan.")
        if {"sha256": digest(dry), "byteLength": len(dry)} != selection["inputIdentity"]:
            raise ValueError("The supplied dry WAV does not match the reviewed input identity.")
        total, pcm = mono_pcm16(dry)
        cut_start, cut_end = selection["inputAssetFrameRange"]
        first, end = selection["targetFrameRange"]
        if not (0 <= cut_start < cut_end <= total and cut_end - cut_start == end - first):
            raise ValueError("The reviewed dry crop does not match the presentation range.")
        program = pcm[cut_start * 2:cut_end * 2]
        info = json.loads(read(f"{role}/host.json", 65536))
        name, encoding = info["host"], info["encoding"]
        if not isinstance(name, str) or not name.strip() or name in hosts:
            raise ValueError("Supply distinct receiving host identities.")
        if encoding not in ("pcm24", "float32") or set(info["phases"]) != set(PHASES):
            raise ValueError("Expected Float32 or PCM24 with before and after observations.")

        # Both encodings can represent a signed PCM16 input scaled by 3/4 exactly.
        width = 3 if encoding == "pcm24" else 4
        stereo = b"".join((sample * 192).to_bytes(3, "little", signed=True) * 2 if width == 3
                          else struct.pack("<ff", sample * expected_gain / 32768, sample * expected_gain / 32768)
                          for sample, in struct.iter_unpack("<h", program))
        export_end = end + 128
        expected = bytes(first * 2 * width) + stereo + bytes((export_end - end) * 2 * width)
        results = {}
        for phase in PHASES:
            project = read(f"{role}/{phase}.project", 131072)
            extracted = read(f"{role}/{phase}-state.bin", 4096)
            wav = read(f"{role}/{phase}.wav", LIMITS.max_expanded_bytes)
            measured = {"projectSha256": digest(project), "stateSha256": digest(extracted), "waveSha256": digest(wav)}
            if measured != info["phases"][phase] or extracted != state:
                raise ValueError(f"{role}/{phase}: saved project, state or render identity differs.")
            if width == 3:
                with wave.open(BytesIO(wav)) as audio:
                    if audio.getparams()[:4] != (2, 3, 48000, export_end):
                        raise ValueError("Expected full stereo PCM24 render at 48 kHz.")
                    actual = audio.readframes(export_end)
            else:
                frames, actual = CAPTURE.float32_wave(wav, 2)
                if frames != export_end:
                    raise ValueError("Float32 render has a different extent.")
            if actual != expected:
                raise ValueError(f"{role}/{phase}: native PCM differs from the gain-specific reference.")
            results[phase] = {**measured, "pcmSha256": digest(actual)}
        comparison = {"archiveIdentity": selection["archiveIdentity"], "savedState": selection["savedState"],
                      "targetFrameRange": [first, end], "inputAssetFrameRange": [cut_start, cut_end],
                      "sampleRateHz": 48000, "gain": expected_gain, "frames": end - first}
        hosts[name] = {"encoding": encoding, "phases": results}
    if retain is not None:
        retain.mkdir()
        for name, payload in files.items():
            path = retain / name
            path.parent.mkdir(exist_ok=True)
            path.write_bytes(payload)
    return {"scope": "two-host-offline-native-gain-recall", "sdkVersion": SDK_VERSION, **comparison, "hosts": hosts}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--retain", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(verify(args.directory, args.retain), indent=2))
    except (EOFError, KeyError, OSError, TypeError, ValueError, wave.Error) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
