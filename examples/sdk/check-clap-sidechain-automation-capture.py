# SPDX-License-Identifier: MIT
"""Check a saved threshold step and detector release in independent CLAP host captures."""

from argparse import ArgumentParser
from hashlib import sha256
from importlib import import_module
import json
from math import exp, isfinite
from pathlib import Path
import sys
from struct import iter_unpack, pack
import wave


DEVICE = import_module("check-clap-sidechain-device-callback")
RATES = (44100, 48000, 96000)
TOLERANCE = 5e-8
CLAP_PARAM_VALUE = 5


def fixture_frames(rate):
    # The fixture uses fixed wall-clock times and rates divisible by 100 Hz.
    unit = rate // 100
    return 15 * unit, 22 * unit, 23 * unit, 30 * unit


def capture_range(rate, cycles):
    if type(cycles) is not int or not 1 <= cycles <= 10 or rate * cycles > 480_000:
        raise ValueError("Use one to ten cycles covering at most 480000 fixture frames.")
    start, _, _, end = fixture_frames(rate)
    return (start, end) if cycles == 1 else (0, rate * cycles)


def prepare(output, rate=48000, cycles=1):
    capture_range(rate, cycles)
    _, _, release, _ = fixture_frames(rate)
    guard = rate if cycles > 1 else 0
    detector = pack("<h", 16384) * release + bytes(2 * (rate - release))
    output.mkdir()
    for name, channels, samples in (
        ("program.wav", 2, pack("<hh", 16384, -8192) * (rate * cycles + guard)),
        ("detector.wav", 1, detector * cycles + bytes(2 * guard)),
    ):
        with wave.open(str(output / name), "wb") as stream:
            stream.setparams((channels, 2, rate, 0, "NONE", "not compressed"))
            stream.writeframes(samples)


def normalize_recorded_kernel(qpc, external, *, background_threads=()):
    normalizer = import_module("normalize_windows_kernel_qpc")
    recording = external.get("recording")
    if not isinstance(recording, dict):
        raise ValueError("Expected a kernel export from record_windows_kernel_playback.py.")
    pid = qpc["processId"]
    capture_id = recording.get("captureId")
    if (type(recording.get("processId")) is not int or recording["processId"] != pid
            or type(external.get("frequencyHz")) is not int or external["frequencyHz"] != qpc["frequencyHz"]
            or not isinstance(capture_id, str) or not capture_id):
        raise ValueError("The kernel recording must identify the playback process and QPC clock.")
    endpoints = (external.get("firstQpc"), external.get("lastQpc"),
                 recording.get("fromQpc"), recording.get("toQpc"))
    if any(type(tick) is not int or not 0 < tick < 2**63 for tick in endpoints):
        raise ValueError("Expected QPC bounds for both the kernel capture and recorded host.")
    first, last, host_start, host_end = endpoints
    start, end = max(first, host_start), min(last, host_end)
    controls = [qpc["readControl"], qpc["waitControl"]]
    intervals = [row[-3:] for row in qpc["windows"]] + controls
    if any(not start <= left < right <= end for _, left, right in intervals):
        raise ValueError("The recorded host interval does not cover the complete playback and controls.")
    thread_ids = {tid for tid, _, _ in intervals}
    thread_ids.update(background_threads)
    selection = {
        "format": "OSTF-Windows-Kernel-Selection-1", "captureId": capture_id,
        "startQpc": start, "endQpc": end,
        "threads": [{"processId": pid, "threadId": tid} for tid in sorted(thread_ids)],
    }
    return normalizer.normalize(normalizer.select_raw_kernel(external, selection))


def verify_callback_observation(trace, blocks, path, *, sampled, raw_kernel=False, background_threads=()):
    qpc = DEVICE.CALLBACK.callback_qpc_spans(trace, blocks)
    if qpc is None:
        raise ValueError("Wait and file-read observations require complete callback QPC windows.")
    sys.path.insert(0, str(Path(__file__).resolve().with_name("tools-editing")))
    matcher = import_module("check_sidechain_wait_trace")
    size_mib = 16 if raw_kernel else (2 if sampled else 4)
    limit = size_mib * 1024 * 1024
    raw = DEVICE.PACKETS.read_bounded(path, limit)
    external = json.loads(raw)
    if not isinstance(external, dict):
        raise ValueError("Expected a JSON object for the external callback observation.")
    if raw_kernel:
        external = normalize_recorded_kernel(qpc, external, background_threads=background_threads)
    result = matcher.match_playback_observation(qpc, blocks, external, sampled=sampled)
    if not sampled and result.get("eventScope") != "kernel-scheduler-wait-and-file-read":
        raise ValueError("Playback event evidence requires normalized kernel scheduler waits and file reads.")
    return {**result, "externalSha256": sha256(raw).hexdigest()}


def verify_trace(trace_path, rate=48000, cycles=1, *, wait_samples=None, kernel_events=None,
                 raw_kernel=None, background_threads=()):
    if sum(source is not None for source in (wait_samples, kernel_events, raw_kernel)) > 1:
        raise ValueError("Choose one independent observation per playback trace.")
    if background_threads and raw_kernel is None:
        raise ValueError("Background thread selection requires a raw kernel recording.")
    start, end = capture_range(rate, cycles)
    _, change, release, _ = fixture_frames(rate)
    trace, _, blocks, pcm = DEVICE.read_playback_window(
        trace_path, rate, start, end - start, allow_pcm_prefix=True)
    events = trace.get("events")
    if trace.get("omitted") != 0 or not isinstance(events, list):
        raise ValueError("A complete event trace is required.")
    origin = blocks[0][1] - blocks[0][0]
    boundaries = {callback: frames for _, callback, frames, _, _ in blocks}
    changes = {}
    resets = set()
    for event in events:
        if event["type"] != CLAP_PARAM_VALUE:
            continue
        frame = event["frame"] - origin
        if not start <= frame < end:
            continue
        offset = event["offset"]
        if (type(offset) is not int or not 0 <= offset < boundaries.get(event["frame"] - offset, 0)
                or event.get("paramId") != 0
                or any(event.get(field) != -1 for field in ("noteId", "port", "channel", "key"))):
            raise ValueError(f"Unexpected parameter event at project frame {frame}.")
        cycle, phase = divmod(frame, rate)
        if event["value"] != (-12 if phase < change else -24):
            raise ValueError(f"Threshold automation differs at project frame {frame}.")
        if event["value"] == -24:
            changes.setdefault(cycle, (frame, offset))
        elif phase == 0:
            resets.add(cycle)
    for cycle in range(cycles):
        expected_frame = cycle * rate + change
        observed = changes.get(cycle)
        if observed is None or observed[0] != expected_frame:
            raise ValueError(f"Expected the first -24 dBFS event at project frame {expected_frame}; observed {observed}.")
        if cycle and cycle not in resets:
            raise ValueError(f"Expected the -12 dBFS reset at project frame {cycle * rate}.")

    maximum = 0.0
    if len(pcm) != (end - start) * 8:
        raise ValueError("The selected stereo PCM window is incomplete.")
    for frame, (left, right) in enumerate(iter_unpack("<ff", pcm), start):
        phase = frame % rate
        envelope = 0.5 * exp(-max(0, phase + 1 - release) / (rate * 0.05))
        threshold = 10 ** ((-12 if phase < change else -24) / 20)
        gain = min(1, (threshold / envelope) ** (2 / 3))
        if not (isfinite(left) and isfinite(right)):
            raise ValueError(f"Non-finite output at project frame {frame}.")
        error = max(abs(left - 0.5 * gain), abs(right + 0.25 * gain))
        if error > TOLERANCE:
            raise ValueError(f"Callback PCM differs at project frame {frame}, absolute error {error:.9g}.")
        maximum = max(maximum, error)
    report = {
        "sampleRateHz": rate, "projectFrameRange": [start, end], "curveChangeFrame": change,
        "curveChangeCallbackOffset": changes[0][1], "detectorReleaseFrame": release,
        "activeCallbackCount": len(blocks), "blockSizes": sorted({row[2] for row in blocks}),
        "maxAbsoluteError": maximum, "pcmSha256": sha256(pcm).hexdigest(),
        "callbackResources": DEVICE.CALLBACK.callback_resources(trace, blocks),
    }
    if cycles > 1:
        report["cycles"] = [
            {"curveChangeFrame": frame, "callbackOffset": offset, "detectorReleaseFrame": i * rate + release}
            for i, (frame, offset) in sorted(changes.items())
        ]
        report["callbackDuration"] = {
            "maximumNs": max(duration for _, _, _, duration, _ in blocks),
            "exceedingPeriod": sum(duration * rate > frames * 1_000_000_000
                                   for _, _, frames, duration, _ in blocks),
        }
    if wait_samples is not None:
        report["callbackWaits"] = verify_callback_observation(trace, blocks, wait_samples, sampled=True)
    if kernel_events is not None:
        report["callbackKernelEvents"] = verify_callback_observation(trace, blocks, kernel_events, sampled=False)
    if raw_kernel is not None:
        report["callbackKernelEvents"] = verify_callback_observation(
            trace, blocks, raw_kernel, sampled=False, raw_kernel=True, background_threads=background_threads)
    return report, pcm


def verify_mixdown(path, rate, callback_pcm, cycles=1):
    """Compare a frame-zero Float32 mixdown against the verified callback window."""
    wave_reader = import_module("check-retained-dawproject-capture")
    payload = DEVICE.PACKETS.read_bounded(path, DEVICE.MAX_CAPTURE_BYTES)
    frames, samples = wave_reader.float32_wave(payload, 2, rate)
    start, end = capture_range(rate, cycles)
    if frames < end:
        raise ValueError("The rendered WAV does not cover the verified callback window.")
    actual = samples[start * 8:end * 8]
    if actual != callback_pcm:
        for frame, (rendered, observed) in enumerate(
                zip(iter_unpack("<Q", actual), iter_unpack("<Q", callback_pcm), strict=True), start):
            if rendered != observed:
                raise ValueError(f"Rendered WAV differs from callback PCM at project frame {frame}.")
    return {"waveSha256": sha256(payload).hexdigest(), "frames": frames, "projectFrameRange": [start, end]}


def main():
    parser = ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--prepare", type=Path, help="Create WAV inputs in a new directory")
    mode.add_argument("--trace", type=Path, help="First host playback trace")
    parser.add_argument("--reopened", type=Path, help="Second playback trace after reopening the saved session")
    parser.add_argument("--peer-trace", type=Path, help="Playback trace from a second host at the same rate")
    parser.add_argument("--rate", type=int, choices=RATES, default=48000, help="Project and callback sample rate")
    parser.add_argument("--rendered-wav", type=Path, help="Optional frame-zero stereo Float32 mixdown")
    parser.add_argument("--cycles", type=int, default=1, help="Number of one-second detector cycles")
    observer = parser.add_mutually_exclusive_group()
    observer.add_argument("--wait-samples", type=Path, help="Independent Windows WCT observations of the first trace")
    observer.add_argument("--kernel-events", type=Path, help="Normalized Windows kernel events for the first trace")
    observer.add_argument("--raw-kernel", type=Path, help="Raw Windows kernel export from the foreground recorder")
    parser.add_argument("--observe-thread", type=int, action="append", default=[],
                        help="Include a background thread owned by the recorded host. Requires --raw-kernel.")
    args = parser.parse_args()
    if args.observe_thread and (args.raw_kernel is None or not all(0 < tid < 2**32 for tid in args.observe_thread)):
        parser.error("--observe-thread requires --raw-kernel and a valid Windows thread ID")
    if args.trace is None and any((args.reopened, args.peer_trace, args.rendered_wav,
                                   args.wait_samples, args.kernel_events, args.raw_kernel)):
        parser.error("Playback comparisons and external observations require --trace")
    try:
        if args.prepare is not None:
            prepare(args.prepare, args.rate, args.cycles)
            return
        original, pcm = verify_trace(args.trace, args.rate, args.cycles,
                                     wait_samples=args.wait_samples, kernel_events=args.kernel_events,
                                     raw_kernel=args.raw_kernel, background_threads=args.observe_thread)
        result = {"scope": "native-host-sidechain-automation-callback-pcm", "original": original}
        if args.reopened is not None:
            if args.trace.samefile(args.reopened):
                raise ValueError("Supply a separate playback capture after reopening.")
            reopened, reopened_pcm = verify_trace(args.reopened, args.rate, args.cycles)
            if pcm != reopened_pcm:
                raise ValueError("Reopened session PCM differs from the first playback capture.")
            result["reopened"] = reopened
        if args.peer_trace is not None:
            if args.trace.samefile(args.peer_trace) or (args.reopened and args.reopened.samefile(args.peer_trace)):
                raise ValueError("Supply a separate playback capture for the second host.")
            peer, peer_pcm = verify_trace(args.peer_trace, args.rate, args.cycles)
            if pcm != peer_pcm:
                raise ValueError("Peer host callback PCM differs from the first capture.")
            result["peer"] = peer
        if args.rendered_wav is not None:
            result["renderedWav"] = verify_mixdown(args.rendered_wav, args.rate, pcm, args.cycles)
        print(json.dumps(result, indent=2, allow_nan=False))
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"Could not verify sidechain automation capture: {error}\n")


if __name__ == "__main__":
    main()
