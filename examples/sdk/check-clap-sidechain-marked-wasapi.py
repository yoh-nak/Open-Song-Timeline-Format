# SPDX-License-Identifier: MIT
"""Compare marked CLAP sidechain process and digital endpoint loopback."""

from argparse import ArgumentParser
from importlib import import_module
from hashlib import sha256
import json
from math import exp, log10
from pathlib import Path
from struct import iter_unpack

MARKED = import_module("check-vst3-sidechain-marked-wasapi")
PACKETS = MARKED.BASE.PACKETS
RATE = MARKED.RATE
FRAMES = MARKED.FRAMES
TOLERANCE = 2 ** -22
THRESHOLD_DB = -18
RATIO = 4
RELEASE_FRAMES = 2400


def fixture():
    program, detector = MARKED.position_inputs()
    envelope = 0.0
    coefficient = exp(-1 / RELEASE_FRAMES)
    slope = 1 - 1 / RATIO
    expected = []
    for sample, peak in zip(program, detector, strict=True):
        envelope = max(peak, coefficient * envelope + (1 - coefficient) * peak)
        gain = 10 ** (-slope * max(0, 20 * log10(max(envelope, 1e-20)) - THRESHOLD_DB) / 20)
        expected.append(sample * gain)
    stereo = [value for sample in program for value in (sample, 0.0)]
    result = MARKED.pcm(expected)
    wave = MARKED.float_wave
    return {"program.wav": wave(MARKED.pcm(stereo), 2, RATE),
            "detector.wav": wave(MARKED.pcm(detector), 1, RATE),
            "expected-left.wav": wave(result, 1, RATE)}, result


def assess(receipt, pcm, expected, *, endpoint=False):
    clock = PACKETS.inspect(receipt, pcm)
    if receipt["sampleRateHz"] != RATE or receipt["packetClock"]["version"] != 2:
        raise ValueError("Expected 48 kHz marked capture with packet acquisition timestamps.")
    if endpoint:
        markers = MARKED.endpoint_analysis(receipt, pcm, expected)
        gain = markers["expectedLevelRatio"]
    else:
        markers, *_ = MARKED.locate_markers(pcm, expected)
        gain = 1
    source, copied = markers["firstMatchedPosition"]
    start = copied - source
    end = start + FRAMES
    limits = markers["observedOffsetChanges"]
    flags = PACKETS.DISCONTINUITY | PACKETS.TIMESTAMP_ERROR
    bad_packets = [row[0] for row in receipt["packetClock"]["rows"]
                   if row[0] < end and row[0] + row[1] > start and row[2] & flags]
    difference = None
    silent_guards = False
    if source == 0 and start > 0 and end < receipt["frames"] and not limits:
        silent_guards = not any(sample for (sample,) in iter_unpack("<f", pcm[:start * 8] + pcm[end * 8:]))
        window = pcm[start * 8:end * 8]
        left_pcm = b"".join(window[index:index + 4] for index in range(0, len(window), 8))
        errors = [abs(left - sample * gain)
                  for (left, _), (sample,) in zip(iter_unpack("<ff", window),
                                                  iter_unpack("<f", expected), strict=True)]
        difference = {"comparedFrames": len(errors), "maxAbsoluteError": max(errors),
                      "framesOutsideTolerance": sum(value > TOLERANCE for value in errors),
                      "absoluteTolerance": TOLERANCE, "leftPcmSha256": sha256(left_pcm).hexdigest(),
                      "referencePcmByteEqual": left_pcm == expected}
    return {"markers": markers, "pcmSha256": sha256(pcm).hexdigest(), "comparison": difference,
            "packetClock": {key: clock[key] for key in ("deviceClockAdvances", "qpcStepErrorFrames",
                                                       "qpcStepsAtLeastOneFrame")},
            "flaggedPacketStartsInWindow": bad_packets, "silentGuards": silent_guards,
            "conforms": (difference is not None and difference["framesOutsideTolerance"] == 0
                         and silent_guards and not bad_packets)}


def verify(directory, module, project, inputs, expected):
    for name, content in inputs.items():
        if PACKETS.read_bounded(directory / name, len(content)) != content:
            raise ValueError(f"Fixture input differs: {name}.")
    host = json.loads(PACKETS.read_bounded(directory / "host-observation.json", 16384))
    identity = MARKED.BASE.TRACE["PROBE"]["identity"]
    process, = host["processes"]
    if (host["nullAudio"] is not False or (host["sampleRateHz"], host["frames"]) != (RATE, FRAMES)
            or host["module"] != identity(module) or process["project"] != identity(project)):
        raise ValueError("Saved project, module or playback clock differs from the host observation.")
    receipt = json.loads(PACKETS.read_bounded(directory / "process.json", 3 * 1024 * 1024))
    if process["pid"] != receipt["processId"] or process["pid"] != receipt["endpoint"]["processId"]:
        raise ValueError("The capture does not identify the recorded process.")
    result = {}
    for name, summary in (("process", receipt), ("endpoint", receipt["endpoint"])):
        pcm = PACKETS.read_bounded(directory / f"{name}.f32le", MARKED.BASE.MAX_CAPTURE_BYTES)
        result[name] = assess(summary, pcm, expected, endpoint=name == "endpoint")
    return {"format": "OSTF-ClapSidechainMarkedWasapi-1", "scope": "digital-loopback",
            "referencePcmSha256": sha256(expected).hexdigest(), "module": host["module"], "host": host["host"],
            "project": process["project"], "processId": process["pid"], **result}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument("--prepare", action="store_true")
    modes.add_argument("--verify", nargs=2, type=Path, metavar=("CLAP_MODULE", "NATIVE_PROJECT"))
    args = parser.parse_args()
    inputs, expected = fixture()
    try:
        if args.prepare:
            args.directory.mkdir()
            for name, content in inputs.items():
                (args.directory / name).write_bytes(content)
            return 0
        report = verify(args.directory, *args.verify, inputs, expected)
        print(json.dumps(report, indent=2))
        return 0 if report["process"]["conforms"] and report["endpoint"]["conforms"] else 1
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"Could not verify marked CLAP playback: {error}\n")


if __name__ == "__main__":
    raise SystemExit(main())
