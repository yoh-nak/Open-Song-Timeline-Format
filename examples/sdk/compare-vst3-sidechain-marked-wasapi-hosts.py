# SPDX-License-Identifier: MIT
"""Compare the marked VST3 sidechain in two independently identified DAWs."""

from argparse import ArgumentParser
from importlib import import_module
import json
from pathlib import Path
import re
from struct import iter_unpack

CHECK = import_module("check-vst3-sidechain-marked-wasapi")


def leading_ramp(directory, kind, report, expected):
    markers = report[f"{kind}Markers"]
    blocks = report["processor"]["blockSizes"]
    if markers["observedOffsetChanges"] or len(blocks) != 1:
        return None
    source, copied = markers["firstMatchedPosition"]
    start = copied - source
    pcm = CHECK.BASE.PACKETS.read_bounded(directory / f"{kind}.f32le", CHECK.BASE.MAX_CAPTURE_BYTES)
    frames = len(expected) // 4
    if start < 0 or start + frames > len(pcm) // 8:
        return None
    gain = markers["expectedLevelRatio"] if kind == "endpoint" else 1
    ramp_frames = blocks[0]
    actual = iter_unpack("<ff", pcm[start * 8:(start + frames) * 8])
    straight_error = 0
    ramp_error = 0.0
    for i, ((left, _), (sample,)) in enumerate(zip(actual, iter_unpack("<f", expected), strict=True)):
        target = sample * gain
        straight_error += abs(left - target) > CHECK.LEVEL_TOLERANCE
        ramp_error = max(ramp_error, abs(left - target * min(1, i / ramp_frames)))
    return {"alignedCaptureFrame": start, "framesOutsideToleranceWithoutRamp": straight_error,
            "testedRampFrames": ramp_frames, "maxAbsoluteErrorWithRamp": ramp_error,
            "matchesOneBlockLinearRamp": (straight_error > 0 and ramp_error <= CHECK.LEVEL_TOLERANCE)}


def verify_host(directory, project, module, inputs, expected, executable=None):
    identity = CHECK.BASE.TRACE["PROBE"]["identity"]
    observation = json.loads(CHECK.BASE.PACKETS.read_bounded(directory / "host-observation.json", 16384))
    binary = observation["host"]
    if (type(binary["byteLength"]) is not int or binary["byteLength"] <= 0
            or not re.fullmatch(r"[a-f0-9]{64}", binary["sha256"])):
        raise ValueError("Invalid recorded DAW executable identity.")
    if executable is not None and identity(executable) != binary:
        raise ValueError("The DAW executable differs from the capture identity.")
    result = CHECK.verify_capture(directory, module, project, inputs, expected)
    return {"binary": binary, "projectStartFrame": observation.get("projectStartFrame", 0), **result,
            "leadingRampComparison": {kind: leading_ramp(directory, kind, result, expected)
                                      for kind in ("process", "endpoint")}}


def compare(module, first, peer):
    inputs, expected = CHECK.fixture()
    hosts = {role: verify_host(directory, project, module, inputs, expected, executable)
             for role, (directory, project, executable) in (("first", first), ("peer", peer))}
    return compare_reports(hosts)


def compare_reports(hosts):
    first, peer = (hosts[role] for role in ("first", "peer"))
    if first["binary"] == peer["binary"] or first["processor"]["processId"] == peer["processor"]["processId"]:
        raise ValueError("Expected distinct DAW executables and process identities.")
    return {"format": "OSTF-Vst3SidechainMarkedWasapiHostComparison-1", "scope": "two-daw-digital-playback",
            "traceModule": first["processor"]["traceModule"], "referencePcmSha256": first["fixturePcmSha256"],
            "processorPcmMatchesReferenceInBoth": True,
            "processLoopbackConformsInBoth": first["processConforms"] and peer["processConforms"],
            "endpointConformsAtObservedLevelInBoth": (first["endpointConformsAtObservedLevel"]
                                                      and peer["endpointConformsAtObservedLevel"]),
            "hosts": hosts}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("module", type=Path)
    for flag in ("--first", "--peer"):
        parser.add_argument(flag, type=Path, nargs=3, required=True, metavar=("CAPTURE", "PROJECT", "DAW_EXE"))
    try:
        report = compare(**vars(parser.parse_args()))
        print(json.dumps(report, indent=2))
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"Could not compare VST3 WASAPI hosts: {error}\n")
    return 0 if report["processLoopbackConformsInBoth"] and report["endpointConformsAtObservedLevelInBoth"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
