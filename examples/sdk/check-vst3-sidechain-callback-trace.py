# SPDX-License-Identifier: MIT
"""Verify a VST3 sidechain processor trace from a host's software-only playback."""

from argparse import ArgumentParser
import json
from pathlib import Path
from runpy import run_path

HERE = Path(__file__).resolve().parent
PROBE = run_path(str(HERE / "check-sidechain-process-evidence.py"))
FRAME_LIMIT = 262144
BLOCK_LIMIT = 4096


def reference_channels(evidence, rate):
    report = PROBE["verify"](evidence, require_partitions=True)
    partition = next((case for case in report["vst3Partitions"] if case["observation"]["sampleRateHz"] == rate), None)
    if partition is None:
        raise ValueError("Expected a reference partition with the observed sample clock.")
    frames = partition["observation"]["frames"]
    pcm = (evidence / partition["pcm"]["baseline"]["name"]).read_bytes()
    return pcm[:frames * 4], pcm[frames * 4:]


def reference_pcm(evidence, rate):
    return reference_channels(evidence, rate)[0]


def verify(evidence, host_observation, module, trace, pcm, *, software_only=True):
    observation = json.loads(host_observation.read_bytes())
    rate, frames = observation["sampleRateHz"], observation["frames"]
    reference = reference_pcm(evidence, rate)
    if len(reference) != frames * 4:
        raise ValueError("Expected a reference partition with the observed extent.")
    result = verify_window(host_observation, module, trace, pcm, reference, software_only=software_only)
    return {**result, "referenceReceipt": PROBE["identity"](evidence / "receipt.json")}


def verify_window(host_observation, module, trace, pcm, reference, *, software_only):
    observation = json.loads(host_observation.read_bytes())
    if observation["nullAudio"] is not software_only or len(observation["processes"]) != 1:
        mode = "software-only" if software_only else "device-backed"
        raise ValueError(f"Expected one host process using {mode} playback.")
    if PROBE["identity"](module) != observation["module"]:
        raise ValueError("Trace module differs from the host observation.")
    if trace.stat().st_size > 2 * 1024 * 1024 or pcm.stat().st_size > FRAME_LIMIT * 4:
        raise ValueError("The callback trace exceeds the fixture bounds.")
    captured = json.loads(trace.read_bytes())
    rate = observation["sampleRateHz"]
    frames = observation["frames"]
    project_start = observation.get("projectStartFrame", 0)
    if (type(frames) is not int or not 0 < frames <= FRAME_LIMIT
            or type(project_start) is not int or project_start < 0
            or captured["format"] != "OSTF-Vst3SidechainCallbackTrace-1"
            or captured["processId"] != observation["processes"][0]["pid"]
            or captured["sampleRateHz"] != rate or len(reference) != frames * 4
            or captured["omitted"] != 0):
        raise ValueError("Trace process, sample clock or capture extent differs.")
    frequency = captured["qpcFrequency"]
    rows = captured["blocks"]
    if type(frequency) is not int or frequency <= 0 or not 1 <= len(rows) <= BLOCK_LIMIT:
        raise ValueError("Invalid callback timing basis.")
    offset = previous_end = 0
    covers = []
    clock_starts = []
    for block in rows:
        count, start, end = (block[key] for key in ("frames", "qpcStart", "qpcEnd"))
        if (any(type(value) is not int for value in (count, start, end, block["threadId"]))
                or count <= 0 or start <= 0 or end < start or start < previous_end or block["threadId"] <= 0
                or block["offset"] != offset):
            raise ValueError(f"Invalid processor trace block at {offset}.")
        if offset < frames:
            if block["projectFrame"] != project_start + offset or block["processMode"] != 0 or block["playing"] is not True:
                raise ValueError(f"Invalid or discontinuous realtime processor block at {offset}.")
            covers.append((count, end - start, block["threadId"]))
            clock_starts.append(start)
        offset += count
        previous_end = end
    if offset < frames or offset != captured["frames"] or pcm.stat().st_size != offset * 4:
        raise ValueError("Trace PCM does not cover the reference window.")
    with pcm.open("rb") as stream:
        if stream.read(frames * 4) != reference:
            raise ValueError("Realtime processor PCM differs from the reference window.")
    gaps = [later - earlier for earlier, later in zip(clock_starts, clock_starts[1:])]
    return {
        "format": "OSTF-Vst3SidechainCallbackEvidence-1",
        "scope": ("realtime-processor-call-software-playback" if software_only
                  else "realtime-processor-call-device-playback"),
        "sampleRateHz": rate, "matchedFrames": frames, "processId": captured["processId"],
        "callbackCount": len(covers), "blockSizes": sorted({count for count, _, _ in covers}),
        "threadIds": sorted({thread for _, _, thread in covers}),
        "maxCallMicroseconds": max(ticks for _, ticks, _ in covers) * 1_000_000 / frequency,
        "maxStartGapMicroseconds": max(gaps, default=0) * 1_000_000 / frequency,
        "callsExceedingBlockDuration": sum(ticks * rate > count * frequency for count, ticks, _ in covers),
        "pcmByteEqual": True,
        "trace": PROBE["identity"](trace), "pcm": PROBE["identity"](pcm),
        "hostObservation": PROBE["identity"](host_observation), "traceModule": observation["module"],
    }


def main():
    parser = ArgumentParser(description=__doc__)
    for name in ("evidence", "host_observation", "module", "trace", "pcm"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(verify(**vars(args)), indent=2))
    except (OSError, ValueError, TypeError, KeyError) as error:
        parser.exit(1, f"VST3 callback check failed: {error}\n")


if __name__ == "__main__":
    main()
