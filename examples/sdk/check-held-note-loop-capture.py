# SPDX-License-Identifier: MIT
"""Check three complete native loop cycles that cross sounding note boundaries."""

from argparse import ArgumentParser
from importlib import import_module
import json
from math import isfinite
from pathlib import Path
from struct import iter_unpack

seek = import_module("check-held-note-seek-capture")

START = 12001
END = 60001
PERIOD = END - START
ANCHOR = seek.ANCHOR - START
CYCLES = 3


class LoopPcmMismatch(ValueError):
    def __init__(self, comparison, cycle, frame, origin):
        super().__init__("The loop PCM differs from the expected waveform.")
        self.finding = {"code": "LOOP_PCM_MISMATCH", "comparison": comparison, "cycle": cycle,
                        "cause": str(self), "songFrame": START + frame,
                        "captureFrame": origin + (cycle - 1) * PERIOD + frame}


def require_pcm(actual, expected, comparison, cycle, origin, start=0):
    if actual == expected:
        return
    if len(actual) != len(expected):
        raise ValueError("Compared PCM windows have different lengths.")
    byte = next(index for index, (left, right) in enumerate(zip(actual, expected, strict=True)) if left != right)
    raise LoopPcmMismatch(comparison, cycle, start + byte // seek.STRIDE, origin)


def check_cycles(audio, origin, cut):
    if origin < 0 or (origin + CYCLES * PERIOD) * seek.STRIDE > len(audio):
        raise ValueError("The PCM does not cover three complete note cycles.")
    first_cycle = seek.samples(audio, origin, origin + PERIOD)
    require_pcm(first_cycle, seek.samples(cut, 0, PERIOD), "cold-start-reference", 1, origin)
    second = origin + PERIOD
    repeated = seek.samples(audio, second, second + PERIOD)
    release = seek.samples(repeated, 0, seek.RELEASE)
    if not any(release) or not all(isfinite(value) for (value,) in iter_unpack("<f", release)):
        raise ValueError("Expected a finite, audible release immediately after wrapping.")
    require_pcm(seek.samples(repeated, seek.RELEASE, ANCHOR), bytes((ANCHOR - seek.RELEASE) * seek.STRIDE),
                "silence-after-release", 2, origin, seek.RELEASE)
    require_pcm(seek.samples(repeated, ANCHOR, PERIOD), seek.samples(cut, ANCHOR, PERIOD),
                "next-note-reference", 2, origin, ANCHOR)
    require_pcm(seek.samples(audio, second + PERIOD, second + 2 * PERIOD), repeated,
                "repeatability", 3, origin)
    return first_cycle, repeated


def read_callback_pcm(path, descriptor):
    if (not isinstance(descriptor, dict) or descriptor.get("file") != path.name
            or descriptor.get("encoding") != "float32-interleaved" or descriptor.get("byteOrder") != "little"
            or descriptor.get("channels") != 2 or descriptor.get("written") is not True
            or type(descriptor.get("frames")) is not int or descriptor["frames"] != descriptor.get("activationFrames")):
        raise ValueError("Expected a complete little-endian stereo PCM sidecar bound to the event trace.")
    payload = seek.wave_reader.read_bounded(path, 524288 * seek.STRIDE)
    if descriptor["frames"] * seek.STRIDE != len(payload):
        raise ValueError("The PCM sidecar length differs from the trace frame count.")
    return payload


def find_cycle_origin(audio, cut):
    signature = seek.samples(cut, ANCHOR, ANCHOR + 128)
    byte_anchor = audio.find(signature)
    origin = byte_anchor // seek.STRIDE - ANCHOR
    if not any(signature) or byte_anchor < 0 or byte_anchor % seek.STRIDE or origin < 0:
        raise ValueError("Expected a frame-aligned first onset in the PCM.")
    return origin


def verify(folder, trace_path, host, instrument, callback_pcm=None, master_tap=None):
    if master_tap is not None and callback_pcm is None:
        raise ValueError("A master tap comparison also requires the instrument callback PCM.")
    receipt_bytes, _, capture = seek.read_capture(folder)
    loop_bytes = seek.wave_reader.read_bounded(folder / "loop.json", 4096)
    if json.loads(loop_bytes) != {"enabled": True, "start": START, "end": END}:
        raise ValueError("Expected the enabled fixture loop boundaries.")
    trace_bytes = seek.wave_reader.read_bounded(trace_path, 1_000_000)
    trace = json.loads(trace_bytes)
    if (not isinstance(trace, dict) or trace.get("sampleRate") != seek.RATE or trace.get("omitted") != 0
            or not isinstance(trace.get("events"), list) or len(trace["events"]) < CYCLES * 2
            or len(trace["events"]) % 2):
        raise ValueError("Expected a complete trace of at least three Note On and Note Off pairs.")
    events = trace["events"]
    result_cycles = []
    loop_flags = set()
    if not all(isinstance(event, dict) and type(event.get("transportFlags")) is int for event in events):
        raise ValueError("Expected transport flags on every observed event.")
    first = events[0]["frame"]
    if type(first) is not int or first < ANCHOR:
        raise ValueError("Invalid activation-clock origin for the first loop cycle.")
    for index, (on, off) in enumerate(zip(events[::2], events[1::2], strict=True)):
        expected_on = first + index * PERIOD
        expected_wrap = expected_on + END - seek.ANCHOR
        for event, kind, project_frame, activation_frame in (
                (on, 0, seek.ANCHOR, expected_on), (off, 1, START, expected_wrap)):
            loop_active = bool(event["transportFlags"] & 64)
            loop_flags.add(loop_active)
            if (seek.clap_timeline_frame(event, seek.RATE, loop=loop_active) != project_frame
                    or type(event.get("frame")) is not int or event["frame"] != activation_frame
                    or (event.get("type"), event.get("key"), event.get("channel")) != (kind, 72, 0)):
                raise ValueError("Unexpected note delivery or activation-frame spacing across the loop.")
        if type(on.get("noteId")) is not int or on["noteId"] < 0 or on["noteId"] != off.get("noteId"):
            raise ValueError("The wrap Note Off does not address the sounding voice in its cycle.")
        result_cycles.append({"noteId": on["noteId"], "noteOnActivationFrame": expected_on,
                              "wrapActivationFrame": expected_wrap})

    reference_bytes = seek.wave_reader.read_bounded(folder / "reference.wav", 2_000_000)
    cut_bytes = seek.wave_reader.read_bounded(folder / "cut.wav", 2_000_000)
    reference_frames, reference = seek.wave_reader.float32_wave(reference_bytes, 2)
    cut_frames, cut = seek.wave_reader.float32_wave(cut_bytes, 2)
    if (reference_frames != seek.END or cut_frames != seek.END - START
            or not any(seek.samples(reference, START + seek.RELEASE, seek.ANCHOR))
            or any(seek.samples(cut, 0, ANCHOR))):
        raise ValueError("Expected distinct continuous and cold-start references during the first held note.")
    callback = {}
    if callback_pcm is not None:
        payload = read_callback_pcm(callback_pcm, trace.get("callbackPcm"))
        callback_origin = first - ANCHOR
        try:
            callback_first, callback_repeated = check_cycles(payload, callback_origin, cut)
        except LoopPcmMismatch as error:
            error.finding["activationFrame"] = error.finding.pop("captureFrame")
            error.finding["layer"] = "instrument-callback"
            raise
        callback = {"callbackObservation": {"originActivationFrame": callback_origin, "sha256": seek.digest(payload),
                                            "firstCyclePcmSha256": seek.digest(callback_first),
                                            "repeatedCyclePcmSha256": seek.digest(callback_repeated)}}
    if master_tap is not None:
        master_trace, master_pcm, master_module = master_tap
        master_trace_bytes = seek.wave_reader.read_bounded(master_trace, 1_000_000)
        master = json.loads(master_trace_bytes)
        if not isinstance(master, dict) or master.get("sampleRate") != seek.RATE:
            raise ValueError("The master tap and instrument capture must use the same sample rate.")
        master_audio = read_callback_pcm(master_pcm, master.get("callbackPcm"))
        master_origin = find_cycle_origin(master_audio, cut)
        master_observation = {"originMasterFrame": master_origin, "sha256": seek.digest(master_audio),
                              "traceSha256": seek.digest(master_trace_bytes),
                              "module": seek.host_artifact_identity(master_module)}
        try:
            master_first, master_repeated = check_cycles(master_audio, master_origin, cut)
            require_pcm(master_repeated, callback_repeated, "instrument-to-master", 2, master_origin)
        except LoopPcmMismatch as error:
            error.finding["masterFrame"] = error.finding.pop("captureFrame")
            error.finding.update(layer="master-tap", masterObservation=master_observation, **callback)
            raise
        callback["masterObservation"] = {**master_observation,
                                         "firstCyclePcmSha256": seek.digest(master_first),
                                         "repeatedCyclePcmSha256": seek.digest(master_repeated)}
    origin = find_cycle_origin(capture, cut)
    try:
        first_cycle, repeated = check_cycles(capture, origin, cut)
        if master_tap is not None:
            require_pcm(repeated, master_repeated, "master-to-process", 2, origin)
        elif callback_pcm is not None:
            require_pcm(repeated, callback_repeated, "instrument-to-process", 2, origin)
    except LoopPcmMismatch as error:
        if callback:
            error.finding.update(layer="process-capture", **callback)
        raise
    return {"format": "OSTF-NativeHeldNoteLoopObservation-1", "outcome": "held-note-not-reconstructed",
            "sampleRateHz": seek.RATE, "loopStartSongFrame": START, "loopEndSongFrame": END,
            "eventTransportLoopFlags": sorted(loop_flags), "liveCaptureOrigin": origin, "cycles": result_cycles,
            "firstCyclePcmSha256": seek.digest(first_cycle), "repeatedCyclePcmSha256": seek.digest(repeated), **callback,
            "artifacts": {"host": seek.host_artifact_identity(host), "instrument": seek.host_artifact_identity(instrument),
                          "inputProject": seek.host_artifact_identity(folder / "held.project"),
                          "traceSha256": seek.digest(trace_bytes), "loopSha256": seek.digest(loop_bytes),
                          "captureSha256": seek.digest(capture), "captureReceiptSha256": seek.digest(receipt_bytes),
                          "referenceSha256": seek.digest(reference_bytes), "cutSha256": seek.digest(cut_bytes)}}


def main():
    parser = ArgumentParser(description=__doc__)
    for name in ("folder", "trace_path", "host", "instrument"):
        parser.add_argument(name, type=Path)
    parser.add_argument("--callback-pcm", type=Path, help="Compare the PCM sidecar written by the same CLAP trace")
    parser.add_argument("--master-tap", type=Path, nargs=3, metavar=("TRACE", "PCM", "MODULE"),
                        help="Compare an additional unity gain observation on the master track")
    args = parser.parse_args()
    if args.master_tap is not None and args.callback_pcm is None:
        parser.error("--master-tap requires --callback-pcm.")
    try:
        report = verify(**vars(args))
    except LoopPcmMismatch as error:
        parser.exit(2, json.dumps(error.finding) + "\n")
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(2, f"{error}\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
