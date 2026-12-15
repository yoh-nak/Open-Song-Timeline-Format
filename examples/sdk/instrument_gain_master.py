# SPDX-License-Identifier: MIT
"""Compare instrument callbacks, a unity master tap and WASAPI process PCM."""

from hashlib import sha256
from importlib import import_module
import json
from math import isfinite
import struct

import instrument_pressure_delivery as gain_delivery


PACKET_CLOCK = import_module("check-wasapi-packet-clock")
SCOPE = "native-clap-isolated-gain-master-and-process"
RATE = gain_delivery.overlap.RATE
AUDITION_FRAMES = gain_delivery.PLAYBACK_FRAMES
PREFIX_FRAMES = 12000
FRAME_BYTES = 8
TOLERANCE = 2**-22


def master_pcm(trace, pcm, frames, block_frames):
    timeline, layout = trace["playingTimeline"], trace["callbackPcm"]
    blocks = trace["callbackTiming"]
    if (trace["sampleRate"] != RATE or trace["omitted"] or timeline["omitted"] or blocks["omitted"]
            or not timeline["blocks"] or not blocks["blocks"]
            or any(size != block_frames or status != 1 for size, _, status in blocks["blocks"])
            or layout["encoding"] != "float32-interleaved" or layout["byteOrder"] != "little"
            or layout["channels"] != 2 or layout["written"] is not True
            or layout["activationFrames"] != layout["frames"] or layout["frames"] * FRAME_BYTES != len(pcm)
            or len(blocks["blocks"]) * block_frames != layout["frames"]):
        raise ValueError("Expected a complete unity master callback capture.")
    origin, seconds = timeline["blocks"][0]
    if seconds != 0 or not 0 <= origin <= layout["frames"] - frames:
        raise ValueError("The master callback capture must cover the project from frame zero.")
    required = (frames + block_frames - 1) // block_frames
    if len(timeline["blocks"]) < required:
        raise ValueError("Too few master callback positions for the capture window.")
    for index, (clock_frame, q31) in enumerate(timeline["blocks"][:required]):
        project_frame = index * block_frames
        if clock_frame != origin + project_frame or (q31 * RATE + 2**30) // 2**31 != project_frame:
            raise ValueError("The master callback clock does not cover contiguous project frames.")
    return pcm[origin * FRAME_BYTES:(origin + frames) * FRAME_BYTES]


def compare_process(master, receipt, pcm, start, block_frames):
    # A nonperiodic stretch after the gain change fixes the alignment even if startup fades.
    anchor_frame = start + 3800
    anchor_byte = anchor_frame * FRAME_BYTES
    marker = master[anchor_byte:anchor_byte + 64 * FRAME_BYTES]
    offset = pcm.find(marker)
    if len(marker) != 64 * FRAME_BYTES or not any(marker) or offset < 0 or offset % FRAME_BYTES:
        raise ValueError("The process PCM lacks the master alignment marker.")
    if pcm.find(marker, offset + 1) >= 0:
        raise ValueError("The process PCM alignment marker is ambiguous.")
    if receipt["sampleRateHz"] != RATE:
        raise ValueError("The process capture rate differs from the master.")
    actual_start = offset - anchor_byte
    aligned = pcm[actual_start:actual_start + len(master)]
    if actual_start < 0 or len(aligned) != len(master):
        raise ValueError("The process PCM lacks the complete comparison window.")
    clock = PACKET_CLOCK.inspect(receipt, pcm, [offset // FRAME_BYTES])
    result = PACKET_CLOCK.compare_master(receipt, pcm, clock["anchors"][0], master, anchor_frame,
                                         (0, len(master) // FRAME_BYTES), require_continuity=True)
    if start:
        if not result["continuity"]["matches"] or aligned != master:
            raise ValueError("The preroll capture does not reproduce the full master window.")
        return {"status": "matched", "processStartFrame": actual_start // FRAME_BYTES, **result}
    edges = block_frames * FRAME_BYTES
    if (result["continuity"]["issueCodes"] != ["master-window-differing-pcm"]
            or aligned[edges:] != master[edges:] or result["differingFrames"] != block_frames - 1):
        raise ValueError("The immediate-start control must differ only during the first callback.")
    error = max(abs(actual - expected * (index // 2) / block_frames)
                for index, ((actual,), (expected,)) in enumerate(zip(
                    struct.iter_unpack("<f", aligned[:edges]), struct.iter_unpack("<f", master[:edges]), strict=True)))
    if not isfinite(error) or error > TOLERANCE:
        raise ValueError("The immediate-start difference does not match the measured startup ramp.")
    return {"status": "observed-startup-ramp", "processStartFrame": actual_start // FRAME_BYTES,
            "rampFrames": block_frames, "rampMaxAbsoluteError": error, **result}


def verify(read, state, split, gain, playback):
    meta = json.loads(read("gain-master/capture.json", 65536))
    if meta["instrumentExecutableSha256"] != gain["instrumentExecutableSha256"]:
        raise ValueError("Master captures require the previously measured instrument executable.")
    role = gain["hostRole"]
    runs = {}
    for label, baseline in playback["runs"].items():
        size = baseline["device"]["reportedBlockFrames"]
        phase = label.split("-", 1)[1]
        for mode, start in (("immediate", 0), ("preroll", PREFIX_FRAMES)):
            prefix = f"gain-master/{label}-{mode}"
            if read(f"{prefix}-project", 8_000_000) != read(f"gain-playback/{label}-project", 8_000_000):
                raise ValueError("The master experiment did not open the reviewed project snapshot.")
            samples = []
            delivered_gain = None
            for i, reference in enumerate(baseline["instances"], 1):
                if read(f"{prefix}-{i}-state.bin", 4096) != state:
                    raise ValueError("The master capture did not restore the authorized state.")
                trace = json.loads(read(f"{prefix}-{i}.json", 1_000_000))
                clean = split["hosts"][role]["instances"][i - 1]
                step = gain_delivery.read_gain(trace, clean, gain["route"] if i == 1 else None, project_start=start)
                if i == 1:
                    delivered_gain = step
                raw, audition, timing = gain_delivery.playback_slice(
                    trace, read(f"{prefix}-{i}.f32", 3_000_000), project_start=start)
                if timing["sizes"] != [size] or sha256(raw).hexdigest() != reference["auditionPcmSha256"]:
                    raise ValueError("The instrument callbacks differ from the verified playback control.")
                samples.append(audition)
            tap_trace = json.loads(read(f"{prefix}-master.json", 1_000_000))
            master = master_pcm(tap_trace, read(f"{prefix}-master.f32", 3_000_000), start + AUDITION_FRAMES, size)
            if any(master[:start * FRAME_BYTES]):
                raise ValueError("The master preroll must be silent.")
            mix = tuple(value for value, in struct.iter_unpack("<f", master[start * FRAME_BYTES:]))
            if not all(map(isfinite, mix)):
                raise ValueError("The master audition has non-finite samples.")
            peak = max(abs(a + b - actual) for a, b, actual in zip(*samples, mix, strict=True))
            if peak > TOLERANCE:
                raise ValueError("The master tap differs from the two instrument callbacks.")
            receipt = json.loads(read(f"{prefix}-process.json", 1_000_000))
            result = compare_process(master, receipt, read(f"{prefix}-process.f32le", 4_000_000), start, size)
            runs[f"{label}-{mode}"] = {"prerollFrames": start, "blockFrames": size, "masterSumMaxAbsoluteError": peak,
                                      "deliveredGainStep": delivered_gain, "process": result}
    return {"scope": SCOPE, "hostRole": role, "sampleRateHz": RATE, "auditionFrames": AUDITION_FRAMES,
            "masterTapExecutableSha256": meta["masterTapExecutableSha256"],
            "processObserverExecutableSha256": meta["processObserverExecutableSha256"], "runs": runs}
