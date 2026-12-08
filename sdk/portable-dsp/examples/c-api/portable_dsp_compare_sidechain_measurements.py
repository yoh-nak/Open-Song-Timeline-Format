# SPDX-License-Identifier: MIT
"""Replay saved three-frame sidechain measurements and compare their PCM output."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import struct
import wave

from portable_dsp_wav_identity import read_measurement_json, verify_sidechain_wavs


def _read_pcm16(path, channels):
    with wave.open(str(path), "rb") as audio:
        if (audio.getnchannels(), audio.getsampwidth(), audio.getframerate(), audio.getnframes()) != (channels, 2, 48000, 3):
            raise ValueError(f"{path.name}: expected {channels} channels of three-frame 48 kHz PCM16.")
        payload = audio.readframes(3)
        if len(payload) != channels * 2 * 3:
            raise ValueError(f"{path.name}: truncated PCM16 payload.")
        return tuple(struct.iter_unpack("<" + "h" * channels, payload))


def _check_comparison(comparison, source, output):
    context = {"operation": "comparePeaks", "resultVersion": 1, "sampleRateHz": 48000, "channels": 2,
               "framesPerWindow": 1, "startFrame": 0, "frames": 3}
    windows = comparison.get("windows") if isinstance(comparison, dict) else None
    if (not isinstance(windows, list) or len(windows) != 3
            or any(comparison.get(key) != value for key, value in context.items())):
        raise ValueError("Expected three one-frame comparison windows.")
    for frame, (row, dry, wet) in enumerate(zip(windows, source, output, strict=True)):
        if not isinstance(row, dict) or (row.get("startFrame"), row.get("frames")) != (frame, 1):
            raise ValueError(f"Comparison window {frame} does not cover the expected frame.")
        before = [abs(sample) / 32768 for sample in dry]
        after = [abs(sample) / 32768 for sample in wet]
        delta = [right - left for left, right in zip(before, after, strict=True)]
        for measure in ("Peak", "Rms"):
            for name, expected in ((f"before{measure}Linear", before), (f"after{measure}Linear", after),
                                   (f"{measure.lower()}DeltaLinear", delta)):
                actual = row.get(name)
                if (not isinstance(actual, list) or any(type(value) not in (int, float) for value in actual)
                        or actual != expected):
                    raise ValueError(f"Frame {frame}: {name} does not match the saved PCM16 samples.")


def read_capture(directory):
    plan_path = directory / "curve.json"
    plan = read_measurement_json(plan_path)
    source = _read_pcm16(directory / "program.wav", 2)
    detector = _read_pcm16(directory / "detector.wav", 1)
    if source != ((-32768, 32767), (16384, -1200), (1, -1)) or detector != ((-32768,),) * 3:
        raise ValueError("Unexpected program or detector samples.")
    if plan != {"events": [{"frame": 1, "thresholdDb": -24.082399653118497, "ratio": 4}]}:
        raise ValueError("Unexpected sidechain curve plan.")
    observations = {}
    for kind, output_name, left_at_change in (("fixed", "sidechain-measured.wav", 8192),
                                              ("automated", "sidechain-curve-measured.wav", 2048)):
        report = read_measurement_json(directory / f"{kind}.json")
        identities = verify_sidechain_wavs(report, directory)
        if [identities[role]["name"] for role in ("program", "detector", "output")] != [
            "program.wav", "detector.wav", output_name,
        ]:
            raise ValueError(f"Unexpected WAV roles in {kind} report.")
        sidechain = {"detector": "detector.wav"}
        if kind == "automated":
            sidechain["curvePlan"] = plan
        if report["sidechain"] != sidechain:
            raise ValueError(f"The {kind} report refers to a different sidechain plan.")
        pcm = _read_pcm16(directory / output_name, 2)
        if pcm[1][0] != left_at_change:
            raise ValueError(f"The {kind} render has an unexpected left sample at frame 1.")
        _check_comparison(report["comparison"], source, pcm)
        observations[kind] = {"fileIdentities": identities, "pcm16": pcm}
    return {"curveSha256": sha256(plan_path.read_bytes()).hexdigest(), **observations}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("captures", type=Path, nargs="+", help="Directories containing retained CI measurements")
    options = parser.parse_args()
    captures = {}
    expected = None
    for directory in options.captures:
        try:
            if directory.name in captures:
                raise ValueError("Use distinct capture directory names.")
            observed = read_capture(directory)
            measurement = (observed["curveSha256"], *(
                (observed[kind]["fileIdentities"]["program"], observed[kind]["fileIdentities"]["detector"],
                 observed[kind]["pcm16"]) for kind in ("fixed", "automated")
            ))
            if expected is None:
                expected = measurement
            if expected != measurement:
                raise ValueError("Inputs, plan or rendered PCM16 differ from the first capture.")
        except (KeyError, TypeError, ValueError, OSError, RuntimeError, wave.Error, EOFError, struct.error) as error:
            parser.exit(1, f"{directory.name}: {error}\n")
        captures[directory.name] = observed
    print(json.dumps({"captures": captures}, indent=2))


if __name__ == "__main__":
    main()
