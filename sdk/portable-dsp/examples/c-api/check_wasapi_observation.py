# SPDX-License-Identifier: MIT
"""Capture or verify a bounded WASAPI observation for an exact host and module."""

import argparse
from hashlib import file_digest
import json
import math
import os
from pathlib import Path
import platform
import subprocess


FORMAT = "OSTF-Portable-DSP-WASAPI-Observation-1"
REPORT_LIMIT = 3 * 1024 * 1024
CLIENT_RATES = (44100, 48000, 96000)
CLAP_FIXTURE = "clap-gain-filter-delay"
CLAP_SIDECHAIN_FIXTURE = "clap-mono-sidechain-compressor"
CLAP_SELECTOR_FIXTURE = "clap-stereo-source-selector"
CLAP_PLUGIN_ID = "org.ostf.portable-dsp.basic-graph-preview"
CLAP_PLUGIN_IDS = {
    CLAP_FIXTURE: CLAP_PLUGIN_ID,
    CLAP_SIDECHAIN_FIXTURE: "org.ostf.portable-dsp.sidechain-preview",
    CLAP_SELECTOR_FIXTURE: "org.ostf.portable-dsp.source-selector-fixture",
}
FIXTURES = {
    "gain-filter-delay": ((), 0, ["gain-ramp", "biquad", "delay"]),
    "planar-gain-filter-delay": (("--planar-chain",), 0, ["gain-ramp-planar", "low-pass-planar", "delay-planar"]),
    "mono-sidechain-compressor": (("--sidechain",), 1, ["compressor-sidechain"]),
    CLAP_FIXTURE: (("--clap-graph",), 0, []),
    CLAP_SIDECHAIN_FIXTURE: (("--clap-sidechain",), 1, []),
    CLAP_SELECTOR_FIXTURE: (("--clap-source-selector",), 0, []),
}


def identify(path):
    with path.open("rb") as stream:
        digest = file_digest(stream, "sha256").hexdigest()
        return {"byteLength": os.fstat(stream.fileno()).st_size, "sha256": digest}


def load_json(path, byte_limit):
    with path.open("rb") as stream:
        payload = stream.read(byte_limit + 1)
    if len(payload) > byte_limit:
        raise ValueError("The evidence exceeds its byte limit.")
    return json.loads(payload)


def validate_trace_windows(trace, blocks, observe_io):
    if (not isinstance(trace, dict) or trace.get("clock") != "windows-qpc"
            or any(type(trace.get(key)) is not int or trace[key] <= 0
                   for key in ("frequencyHz", "processId", "threadId"))
            or ("ioControl" in trace) != observe_io):
        raise ValueError("The QPC trace clock, process, thread or control is invalid.")
    dsp = trace.get("dsp")
    if not isinstance(dsp, list) or len(dsp) != blocks:
        raise ValueError("The QPC DSP window count does not match the measured blocks.")
    controls = [trace.get("waitControl")]
    if observe_io:
        controls.insert(0, trace["ioControl"])
    previous_end = 0
    for index, window in enumerate([*controls, *dsp]):
        if (not isinstance(window, list) or len(window) != 2
                or any(type(value) is not int or not 0 <= value < 2**63 for value in window)
                or not previous_end <= window[0] <= window[1]
                or (index < len(controls) and window[0] == window[1])):
            raise ValueError("The QPC windows must be ordered and the controls must have positive duration.")
        previous_end = window[1]


def assess_render_windows(trace, observation, blocks):
    render = trace["render"]
    if not isinstance(render, list) or len(render) != blocks:
        raise ValueError("The QPC render window count does not match the measured blocks.")
    hz = trace["frequencyHz"]
    rate = observation["sampleRateHz"]
    capacity = observation["endpointBufferFrames"]
    wake_to_release = []
    positive_padding_exceeded = zero_padding = 0
    frames = []
    previous_release = trace["waitControl"][1]
    for window, (begin, end) in zip(render, trace["dsp"], strict=True):
        if (not isinstance(window, list) or len(window) != 4
                or any(type(value) is not int or not 0 <= value < 2**63 for value in window)):
            raise ValueError("A QPC render window is malformed.")
        wake, padding_start, released, padding = window
        if not (previous_release <= wake <= padding_start <= begin <= end <= released
                and 0 <= padding < capacity):
            raise ValueError("The QPC render window, DSP window or padding is out of order.")
        wake_to_release.append(released - wake)
        frames.append(capacity - padding)
        if padding == 0:
            zero_padding += 1
        elif (released - padding_start) * rate > padding * hz:
            positive_padding_exceeded += 1
        previous_release = released
    if (sum(frames) != observation["submittedFrames"]
            or min(frames) != observation.get("minBlockFrames") or max(frames) != observation.get("maxBlockFrames")
            or zero_padding != observation["zeroPaddingObservations"]):
        raise ValueError("The render windows do not reproduce the measured frame and padding counts.")
    wake_to_release.sort()
    p99_index = (99 * blocks + 99) // 100 - 1
    return {"windows": blocks, "wakeToReleaseP99UsCeiling": (wake_to_release[p99_index] * 1_000_000 + hz - 1) // hz,
            "wakeToReleaseMaxUsCeiling": (wake_to_release[-1] * 1_000_000 + hz - 1) // hz,
            "positivePaddingBudgetExceeded": positive_padding_exceeded, "zeroPaddingAtWake": zero_padding}


def assess_device_clock(trace):
    samples = trace.get("deviceClock")
    windows = trace.get("render")
    if not isinstance(samples, list) or not isinstance(windows, list) or len(samples) != len(windows):
        raise ValueError("Expected one hardware position result per render window.")
    frequency = trace["frequencyHz"]
    valid = []
    failures = {}
    for row, (_, padding_start, _, _) in zip(samples, windows, strict=True):
        if not isinstance(row, list) or len(row) != 3 or any(type(value) is not int for value in row):
            raise ValueError("Malformed hardware position result.")
        frame, stamp, result = row
        if not -(2**31) <= result < 2**31:
            raise ValueError("Hardware position status is outside the HRESULT range.")
        if result:
            if frame or stamp:
                raise ValueError("An unsuccessful hardware position query included a position.")
            code = f"0x{result & 0xffffffff:08x}"
            failures[code] = failures.get(code, 0) + 1
            continue
        if (not 0 <= frame < 2**64 or not 0 < stamp < 2**64
                or stamp * frequency > padding_start * 10_000_000 + frequency
                or (valid and (frame < valid[-1][0] or stamp < valid[-1][1]))):
            raise ValueError("The hardware position or QPC timestamp is inconsistent with the render windows.")
        valid.append((frame, stamp))
    advances = len(valid) >= 2 and valid[-1][0] > valid[0][0] and valid[-1][1] > valid[0][1]
    return {"scope": "wasapi-hardware-position", "status": "advanced" if advances else "insufficient-observation",
            "validSamples": len(valid), "queryFailures": failures,
            "firstFrameAndQpc100ns": list(valid[0]) if valid else None,
            "lastFrameAndQpc100ns": list(valid[-1]) if valid else None,
            "maximumObservationGap100ns": max((b[1] - a[1] for a, b in zip(valid, valid[1:])), default=None)}


def assess(observation, fixture, blocks, *, observe_heap=False, observe_io=False, trace_windows=False,
           sample_rate=None, expect_silent=True, observe_device_clock=False):
    _, width, required = FIXTURES[fixture]
    status = observation.get("status")
    if status == "not-run" and observation.get("reason") in (
            "no-default-render-endpoint", "unsupported-endpoint-mix-format"):
        return {"endpoint": "not-run", "reason": observation["reason"], "realTime": "requires-check"}
    counts = ("abiVersion", "detectorChannels", "renderBlocks", "sampleRateHz", "channels",
              "endpointBufferFrames", "submittedFrames", "audioClockAdvance", "audioClockFrequency",
              "devicePeriod100ns", "streamLatency100ns", "zeroPaddingObservations", "processingOverBlockDuration")
    if any(type(observation.get(key)) is not int for key in counts):
        raise ValueError("The observation must report integer counts and identifiers.")
    if (status != "observed" or observation["fixture"] != fixture or observation["abiVersion"] != 1
            or observation["detectorChannels"] != width or observation["renderBlocks"] != blocks
            or observation["silentSubmission"] is not expect_silent or observation["preparedPcmMatched"] is not True):
        raise ValueError("The observation does not match the requested processor, ABI or block count.")
    rate, channels, capacity = (observation[key] for key in ("sampleRateHz", "channels", "endpointBufferFrames"))
    if fixture in CLAP_PLUGIN_IDS:
        version = observation.get("clapVersion")
        if (observation.get("callbackScope") != "clap-process" or observation.get("pluginId") != CLAP_PLUGIN_IDS[fixture]
                or channels != 2 or not isinstance(version, list) or len(version) != 3
                or any(type(part) is not int or not 0 <= part < 2**32 for part in version)
                or version[0] < 1):
            raise ValueError("The observation does not identify the stereo CLAP callback.")
    if fixture == CLAP_SIDECHAIN_FIXTURE:
        frames = observation["submittedFrames"]
        cycles, tail = divmod(frames, 8192)
        expected_keys = cycles * 897 + max(0, min(tail, 4993) - 4096)
        keyed_frames = observation.get("keyedFrames")
        if type(keyed_frames) is not int or not 0 < keyed_frames < frames or keyed_frames != expected_keys:
            raise ValueError("The observation does not cover the expected sidechain bursts and silent detector spans.")
    if fixture == CLAP_SELECTOR_FIXTURE:
        observed = observation.get("selectorBlocks")
        alternate = (blocks + 1) // 4
        expected = {"main": blocks - alternate, "alternate": alternate,
                    "deferredEvents": (blocks + 2) // 4, "immediateEvents": blocks // 4}
        if (blocks < 4 or not isinstance(observed, dict) or any(type(value) is not int for value in observed.values())
                or observed != expected):
            raise ValueError("The observation does not cover the two sources and the expected switch events.")
    if (not 1 <= rate <= 768000 or not 1 <= channels <= 32 or capacity < 1
            or not blocks <= observation["submittedFrames"] <= blocks * capacity
            or any(observation[key] <= 0 for key in ("audioClockAdvance", "audioClockFrequency", "devicePeriod100ns"))
            or observation["streamLatency100ns"] < 0
            or any(not 0 <= observation[key] <= blocks
                   for key in ("zeroPaddingObservations", "processingOverBlockDuration"))
            or any(type(observation[key]) not in (int, float) or not math.isfinite(observation[key]) or observation[key] < 0
                   for key in ("maxProcessingUs", "maxEventGapUs"))):
        raise ValueError("The observation has inconsistent timing, frame or layout data.")
    rate_fields = ("endpointMixRateHz", "sharedModeRateConversion", "minBlockFrames", "maxBlockFrames")
    if sample_rate is not None or any(key in observation for key in rate_fields):
        mix, converted, minimum, maximum = (observation.get(key) for key in rate_fields)
        if (any(type(value) is not int for value in (mix, minimum, maximum))
                or not 1 <= mix <= 768000
                or rate != (mix if sample_rate is None else sample_rate)
                or converted is not (rate != mix)
                or not 1 <= minimum <= maximum <= capacity
                or (blocks == 1 and minimum != maximum)
                or not minimum * (blocks - 1) + maximum <= observation["submittedFrames"]
                       <= maximum * (blocks - 1) + minimum):
            raise ValueError("The client sample rate or measured block sizes do not match the observation.")
    assessment = {
        "endpoint": "observed",
        "requiredCapabilities": required,
        "timing": ("block-duration-exceeded" if observation["processingOverBlockDuration"]
                   else "within-observed-block-durations"),
        "realTime": "requires-check",
        "remainingChecks": ["allocation", "blocking-io", "independent-host"],
    }
    measurement = observation.get("heapObservation")
    if observe_heap:
        if (not isinstance(measurement, dict) or measurement.get("scope") != "dsp-process-thread"
                or measurement.get("method") != "msvc-debug-crt-hook"
                or any(type(measurement.get(key)) is not int
                       for key in ("blocks", "allocations", "frees", "controlAllocations", "controlFrees"))
                or measurement["blocks"] != blocks or measurement["allocations"] < 0 or measurement["frees"] < 0
                or min(measurement["controlAllocations"], measurement["controlFrees"]) < 1):
            raise ValueError("The requested heap observation or its positive control is missing or invalid.")
        activity = measurement["allocations"] != 0 or measurement["frees"] != 0
        assessment["heapActivity"] = "observed" if activity else "none-observed"
        if not activity:
            assessment["remainingChecks"][0] = "allocation-outside-observed-debug-crt-path"
    elif measurement is not None:
        raise ValueError("The probe returned an unrequested heap observation.")
    io = observation.get("ioObservation")
    if observe_io:
        operations = ("readOperations", "writeOperations", "otherOperations")
        if (not isinstance(io, dict) or io.get("scope") != "process-during-dsp-windows"
                or io.get("method") != "windows-process-io-counters"
                or any(type(io.get(key)) is not int for key in (*operations, "blocks", "controlReadOperations"))
                or io["blocks"] != blocks or any(io[key] < 0 for key in operations)
                or io["controlReadOperations"] < 1):
            raise ValueError("The requested I/O observation or synchronous read control is missing or invalid.")
        assessment["ioActivity"] = "observed" if any(io[key] for key in operations) else "none-observed"
    elif io is not None:
        raise ValueError("The probe returned an unrequested I/O observation.")
    trace = observation.get("traceWindows")
    if trace_windows:
        validate_trace_windows(trace, blocks, observe_io)
        assessment["traceWindowsRecorded"] = blocks
        if "render" in trace:
            assessment["renderSubmission"] = assess_render_windows(trace, observation, blocks)
        if observe_device_clock:
            assessment["deviceClock"] = assess_device_clock(trace)
        elif "deviceClock" in trace:
            raise ValueError("The probe returned unrequested hardware position samples.")
    elif trace is not None:
        raise ValueError("The probe returned unrequested QPC windows.")
    return assessment


def binary_paths(probe, library, fixture, reference_library):
    paths = {"probe": probe, "module" if fixture in CLAP_PLUGIN_IDS else "library": library}
    if fixture == CLAP_SIDECHAIN_FIXTURE:
        if reference_library is None:
            raise ValueError("Provide the C ABI reference library for the CLAP sidechain observation.")
        paths["referenceLibrary"] = reference_library
    elif reference_library is not None:
        raise ValueError("The reference-library argument is only for the CLAP sidechain observation.")
    return paths


def capture(probe, library, fixture, blocks, *, observe_heap=False, observe_io=False, trace_windows=False,
            sample_rate=None, reference_library=None, observe_device_clock=False):
    if observe_device_clock and not trace_windows:
        raise ValueError("Hardware positions require render trace windows.")
    is_clap = fixture in CLAP_PLUGIN_IDS
    files = binary_paths(probe, library, fixture, reference_library)
    identities = {key: identify(path) for key, path in files.items()}
    flags, _, _ = FIXTURES[fixture]
    heap_option = ("--observe-heap",) if observe_heap else ()
    io_option = ("--observe-io",) if observe_io else ()
    trace_option = ("--trace-windows",) if trace_windows else ()
    device_clock_option = ("--observe-device-clock",) if observe_device_clock else ()
    rate_option = ("--sample-rate", str(sample_rate)) if sample_rate is not None else ()
    binding = flags if is_clap else (*flags, "--expect-library")
    reference_option = ("--expect-library", reference_library) if reference_library is not None else ()
    result = subprocess.run([probe, *binding, library, *reference_option, *heap_option, *io_option, *trace_option,
                             *device_clock_option,
                             *rate_option, "--blocks", str(blocks)],
                            capture_output=True, timeout=blocks * 2 + 15)
    if result.returncode not in (0, 77):
        raise ValueError(result.stderr.decode("utf-8", errors="replace").strip() or "The endpoint probe failed.")
    observation = json.loads(result.stdout)
    assessment = assess(observation, fixture, blocks, observe_heap=observe_heap, observe_io=observe_io,
                        trace_windows=trace_windows, sample_rate=sample_rate, observe_device_clock=observe_device_clock)
    if (result.returncode == 77) != (assessment["endpoint"] == "not-run"):
        raise ValueError("The endpoint status and process exit code disagree.")
    if identities != {key: identify(path) for key, path in files.items()}:
        raise ValueError("The native library or host changed during capture.")
    return {"format": FORMAT, "environment": {"os": platform.system(), "osRelease": platform.release(),
                                              "architecture": platform.machine()},
            "fixture": fixture, "requestedBlocks": blocks, "requestedHeapObservation": observe_heap,
            "requestedIoObservation": observe_io, "requestedTraceWindows": trace_windows,
            **({"requestedDeviceClock": True} if observe_device_clock else {}),
            "requestedSampleRateHz": sample_rate, "binaries": identities,
            "observation": observation, "assessment": assessment}


def verify(probe, library, report, *, reference_library=None):
    paths = binary_paths(probe, library, report["fixture"], reference_library)
    if report["format"] != FORMAT or report["binaries"] != {key: identify(path) for key, path in paths.items()}:
        raise ValueError("The host or library does not match the observation.")
    blocks = report["requestedBlocks"]
    if type(blocks) is not int or not 1 <= blocks <= 6000:
        raise ValueError("Invalid block count.")
    observe_heap = report.get("requestedHeapObservation", False)
    observe_io = report.get("requestedIoObservation", False)
    trace_windows = report.get("requestedTraceWindows", False)
    observe_device_clock = report.get("requestedDeviceClock", False)
    sample_rate = report.get("requestedSampleRateHz")
    if (any(type(flag) is not bool for flag in (observe_heap, observe_io, trace_windows, observe_device_clock))
            or (observe_device_clock and not trace_windows)):
        raise ValueError("Invalid diagnostic observation request.")
    if sample_rate is not None and (type(sample_rate) is not int or sample_rate not in CLIENT_RATES):
        raise ValueError("Invalid client sample rate request.")
    if report["assessment"] != assess(report["observation"], report["fixture"], blocks,
                                      observe_heap=observe_heap, observe_io=observe_io, trace_windows=trace_windows,
                                      sample_rate=sample_rate, observe_device_clock=observe_device_clock):
        raise ValueError("The assessment does not match the retained observation.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("probe", type=Path, help="Trusted local WASAPI reference executable")
    parser.add_argument("library", type=Path, help="Trusted C ABI DLL or CLAP module loaded by the probe")
    parser.add_argument("report", type=Path)
    parser.add_argument("--fixture", choices=FIXTURES, default="gain-filter-delay")
    parser.add_argument("--blocks", type=int, default=300)
    parser.add_argument("--observe-heap", action="store_true", help="Require a shared MSVC debug CRT heap observation")
    parser.add_argument("--observe-io", action="store_true", help="Measure Windows process I/O during DSP windows")
    parser.add_argument("--trace-windows", action="store_true", help="Record DSP and control windows for trace matching")
    parser.add_argument("--observe-device-clock", action="store_true", help="Record hardware positions with --trace-windows")
    parser.add_argument("--sample-rate", type=int, choices=CLIENT_RATES, help="Request a shared-mode client sample rate")
    parser.add_argument("--reference-library", type=Path, help="C ABI library used for the CLAP sidechain reference")
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    if not 1 <= args.blocks <= 6000:
        parser.error("--blocks must be in [1, 6000].")
    if args.verify and (args.observe_heap or args.observe_io or args.trace_windows or args.observe_device_clock
                        or args.sample_rate is not None):
        parser.error("--verify uses the saved observation request.")
    try:
        probe, library = (path.resolve(strict=True) for path in (args.probe, args.library))
        reference_library = args.reference_library and args.reference_library.resolve(strict=True)
        if args.verify:
            verify(probe, library, load_json(args.report, REPORT_LIMIT), reference_library=reference_library)
            print("Verified the retained WASAPI observation and native identities.")
            return
        if args.report.exists():
            raise ValueError("Use a new path for the observation.")
        report = capture(probe, library, args.fixture, args.blocks,
                         observe_heap=args.observe_heap, observe_io=args.observe_io, trace_windows=args.trace_windows,
                         sample_rate=args.sample_rate, reference_library=reference_library,
                         observe_device_clock=args.observe_device_clock)
        with args.report.open("x", encoding="utf-8", newline="\n") as stream:
            json.dump(report, stream, indent=2, allow_nan=False)
            stream.write("\n")
        print(json.dumps(report["assessment"]))
    except (KeyError, OSError, ValueError, TypeError, subprocess.TimeoutExpired) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
