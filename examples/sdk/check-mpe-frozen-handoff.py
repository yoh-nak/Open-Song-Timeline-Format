# SPDX-License-Identifier: MIT
"""Stage a measured MPE track freeze and recover its audio without loading the instrument."""

import argparse
from hashlib import sha256
from importlib import import_module
from io import BytesIO
import json
from math import isfinite
from pathlib import Path
from struct import iter_unpack
import wave
from zipfile import ZipFile

from ostf_sdk import (
    SDK_VERSION, OstfpLimits, SdkError, inspect_draft_ostfp_track_freezes, inspect_edition_ostfp,
    read_core_source_frame_positions, stage_draft_track_freeze, stage_draft_track_unfreeze,
)


LIMIT = 262_144
LIMITS = OstfpLimits(max_archive_bytes=LIMIT, max_expanded_bytes=LIMIT, max_members=8)
CHANNEL = "lead-channel"
RENDER = "mpe-measured"
RENDER_PATH = f"assets/track-freeze/{RENDER}.wav"
FRAMES = 10240
RATE = 48000
STRETCH = 1024


def digest(data):
    return sha256(data).hexdigest()


def linear_audition_score(source):
    score = json.loads(source)
    planner = import_module("check-mpe-adoption")
    base = Path(__file__).with_name("stacked-notes.ostf").read_bytes()
    if score != json.loads(planner.fixture_score(base, {})):
        raise ValueError("Expected the single-Visit MPE rehearsal fixture.")
    # This fixture has a single identity Visit. Expand its known note and event
    # ticks to the measured audition clock before using the linear freeze API.
    score.pop("performancePlans")
    timeline = score["timeline"]
    track, = score["tracks"]
    clip, = track["clips"]
    timeline["duration"] = FRAMES
    clip["duration"] *= STRETCH
    for note in clip["notes"]:
        note["start"] *= STRETCH
        note["duration"] *= STRETCH
    for event in clip["midiEvents"]:
        event["start"] *= STRETCH
    return json.dumps(score, separators=(",", ":")).encode()


def stage(live, wav):
    return stage_draft_track_freeze(live, LIMITS, wav, channel_id=CHANNEL, render_asset_id=RENDER,
                                  end_tick=FRAMES, input_project_sha256=digest(live)).output.copy_bytes()


def receive(live, frozen, expected_frozen_sha256):
    if digest(frozen) != expected_frozen_sha256:
        raise SdkError("SDK.STALE_ARTIFACT", "Frozen OSTFP differs from the authorized artifact.")
    inspection = inspect_draft_ostfp_track_freezes(frozen, LIMITS)
    record, = inspection.records
    if record.declaration.input_project_sha256 != digest(live):
        raise SdkError("SDK.STALE_ARTIFACT", "The live Score or Production inputs differ from the render source.")
    if (record.issues or record.declaration.issues or record.declaration.channel_id != CHANNEL
            or record.declaration.render_asset_id != RENDER or record.expected_frame_count != FRAMES):
        raise ValueError("Expected the measured track's complete bound freeze.")
    with ZipFile(BytesIO(frozen)) as package:
        wav = package.read(RENDER_PATH)
    # Replaying the approved staging operation rejects any change to its bounded
    # snapshot, including state, mixer placement and the render binding.
    if stage(live, wav) != frozen:
        raise SdkError("SDK.STALE_ARTIFACT", "Frozen contents differ from the staged snapshot.")
    return wav


def stage_capture(plan, state, trace, wave, output):
    delivery = import_module("check-mpe-clap-delivery")
    transfer = import_module("check-instrument-preset-transfer")
    _, score, replay = import_module("check-mpe-adoption").read_replay_plan(plan)
    bound = delivery.bound_reference_gain(state, score)
    linear = linear_audition_score(score)
    ticks = sorted({row[0] * STRETCH for row in replay["messages"]})
    positions = read_core_source_frame_positions(linear, ticks, RATE, len(linear), 2000)
    if any(position.denominator != "1" or position.sample_frame != position.source_tick for position in positions):
        raise ValueError("Linear Score and recorded event frames differ.")
    packets = [(tick * STRETCH, note, kind, message) for tick, note, kind, message in replay["messages"]]
    observed = delivery.assess_capture(packets, RATE, trace, wave, False, bound["gain"])
    wav = delivery.read_bounded(wave, LIMIT)
    if observed["status"] != "matched" or observed["audio"]["wave"]["sha256"] != digest(wav):
        raise ValueError("The capture must match the fixture before it can be staged.")
    original = inspect_edition_ostfp(delivery.read_bounded(state, LIMIT), LIMITS)
    if original.original.identify().sha256 != bound["archiveSha256"]:
        raise SdkError("SDK.STALE_ARTIFACT", "State package changed during capture verification.")
    slot, = original.inspect_production_device_chain(CHANNEL)
    state_bytes = slot.state_bytes.copy_bytes()
    plugin_id = slot.plugin["pluginId"]
    if original.original.copy_bytes() != transfer.package(score, state_bytes, plugin_id):
        raise ValueError("Expected the fixture's unmodified signal path and Production settings.")
    live = transfer.package(linear, state_bytes, plugin_id)
    frozen = stage(live, wav)
    frozen_hash = digest(frozen)
    if receive(live, frozen, frozen_hash) != wav:
        raise ValueError("The staged render changed during reopening.")
    output.mkdir()
    (output / "linear.ostfp").write_bytes(live)
    (output / "frozen.ostfp").write_bytes(frozen)
    return {"status": "staged", "sdkVersion": SDK_VERSION, "linearSha256": digest(live), "frozenSha256": frozen_hash,
            "originalScoreSha256": digest(score), "linearScoreSha256": digest(linear),
            "stateSha256": bound["stateSha256"], "waveSha256": digest(wav), "frames": FRAMES,
            "sampleRateHz": RATE, "capture": observed}


def receive_window(live, frozen, expected_frozen_sha256, start_frame, end_frame):
    if not 0 <= start_frame < end_frame <= FRAMES:
        raise ValueError("Expected a nonempty half-open frame range inside the retained render.")
    wav = receive(live, frozen, expected_frozen_sha256)
    frames = end_frame - start_frame
    try:
        with wave.open(BytesIO(wav), "rb") as reader:
            channels, width, rate = reader.getnchannels(), reader.getsampwidth(), reader.getframerate()
            if (channels, rate, reader.getnframes()) != (2, RATE, FRAMES):
                raise ValueError("Expected the bound stereo audition clock and frame count.")
            reader.setpos(start_frame)
            samples = reader.readframes(frames)
    except wave.Error as error:
        raise ValueError(f"Cannot decode the retained integer PCM window: {error}") from error
    if len(samples) != frames * channels * width:
        raise ValueError("The retained PCM window is truncated.")
    result = BytesIO()
    with wave.open(result, "wb") as writer:
        writer.setparams((channels, width, rate, frames, "NONE", "not compressed"))
        writer.writeframes(samples)
    crop = result.getvalue()
    return crop, {"status": "retained-audio-window", "sdkVersion": SDK_VERSION,
                  "linearSha256": digest(live), "frozenSha256": expected_frozen_sha256,
                  "sourceWaveSha256": digest(wav), "waveSha256": digest(crop), "pcmSha256": digest(samples),
                  "sourceStartFrame": start_frame, "sourceEndFrameExclusive": end_frame,
                  "frames": frames, "sampleRateHz": rate, "channels": channels, "bitsPerSample": width * 8}


def read_stereo_pcm(wav):
    try:
        with wave.open(BytesIO(wav), "rb") as reader:
            frames, width = reader.getnframes(), reader.getsampwidth()
            if (reader.getnchannels(), reader.getframerate()) != (2, RATE) or width not in (1, 2, 3, 4):
                raise ValueError("Expected 48 kHz stereo integer PCM.")
            body = reader.readframes(frames)
    except wave.Error as error:
        raise ValueError(f"Cannot decode integer PCM: {error}") from error
    if len(body) != frames * 2 * width:
        raise ValueError("The PCM capture is truncated.")
    # Promote without rounding to signed 32-bit sample units for comparison across PCM depths.
    return frames, width, [
        ((body[offset] - 128) if width == 1 else int.from_bytes(body[offset:offset + width], "little", signed=True))
        << (8 * (4 - width)) for offset in range(0, len(body), width)
    ]


def read_stereo_float32_capture(capture):
    if not capture or len(capture) % 8:
        raise ValueError("Expected complete interleaved stereo Float32 frames.")
    samples = [value * (1 << 31) for (value,) in iter_unpack("<f", capture)]
    if not all(isfinite(value) for value in samples):
        raise ValueError("Float32 capture contains a nonfinite sample.")
    return len(capture) // 8, 4, samples


def compare_window_render(window, capture, placement, max_error_lsb=0, repeat_count=1, *,
                          max_absolute_error=None, exact_passes=()):
    floating = max_absolute_error is not None
    if floating and max_error_lsb != 0:
        raise ValueError("Choose either integer PCM or Float32 capture tolerance.")
    error_limit = max_absolute_error if floating else max_error_lsb
    if placement < 0 or not isfinite(error_limit) or error_limit < 0:
        raise ValueError("Expected a nonnegative placement and finite PCM error limit.")
    if not 1 <= repeat_count <= 64:
        raise ValueError("Expected one through 64 adjacent repetitions.")
    exact_passes = set(exact_passes)
    if any(pass_number < 1 or pass_number > repeat_count for pass_number in exact_passes):
        raise ValueError("An exact pass must be within the declared repetitions.")
    frames, source_width, reference = read_stereo_pcm(window)
    if not frames:
        raise ValueError("Expected a nonempty source window.")
    decode_capture = read_stereo_float32_capture if floating else read_stereo_pcm
    capture_frames, capture_width, actual = decode_capture(capture)
    end = placement + frames * repeat_count
    if end > capture_frames:
        raise ValueError("The export does not cover the full declared placement.")
    first, last = placement * 2, end * 2
    units = 1 << (31 if floating else 8 * (4 - capture_width))
    peak_key = "peakAbsoluteError" if floating else "peakErrorCaptureLsb"
    limit_key = "maxAbsoluteError" if floating else "maxErrorCaptureLsb"
    hash_key = "captureF32Sha256" if floating else "captureWaveSha256"
    before = next((index // 2 for index in range(first) if actual[index]), None)
    after = next((index // 2 for index in range(last, len(actual)) if actual[index]), None)
    diagnostics = []
    passes = []
    for repetition in range(repeat_count):
        pass_number = repetition + 1
        start = placement + repetition * frames
        samples = actual[start * 2:(start + frames) * 2]
        peak_error = max(abs(value - expected) for value, expected in zip(samples, reference, strict=True)) / units
        passes.append({"pass": pass_number, "startFrame": start, peak_key: peak_error})
        if peak_error > error_limit:
            diagnostic = {"code": "mpe-window-pcm-error", peak_key: peak_error}
            if repeat_count > 1:
                diagnostic.update(passNumber=pass_number, startFrame=start)
            diagnostics.append(diagnostic)
        elif peak_error and pass_number in exact_passes:
            diagnostics.append({"code": "mpe-window-exact-pass-mismatch", peak_key: peak_error,
                                "passNumber": pass_number, "startFrame": start})
    peak_error = max(row[peak_key] for row in passes)
    if before is not None:
        diagnostics.append({"code": "mpe-window-audio-before", "frame": before})
    if after is not None:
        diagnostics.append({"code": "mpe-window-audio-after", "frame": after})
    result = {"status": "refused" if diagnostics else "matched",
            "placementFrameRange": [placement, end], "captureFrames": capture_frames,
            "sourceBitsPerSample": source_width * 8, "captureBitsPerSample": capture_width * 8,
            "exactNormalizedPcm": peak_error == 0, limit_key: error_limit,
            peak_key: peak_error, "firstAudioBeforeFrame": before, "firstAudioAfterFrame": after,
            hash_key: digest(capture), "diagnostics": diagnostics}
    if floating:
        result["captureEncoding"] = "float32le"
    if repeat_count > 1:
        result["passes"] = passes
    if exact_passes:
        result["requiredExactPasses"] = sorted(exact_passes)
    return result


def unfreeze(live, frozen, expected_frozen_sha256, instrument_id):
    wav = receive(live, frozen, expected_frozen_sha256)
    source = inspect_edition_ostfp(live, LIMITS)
    slot, = source.inspect_production_device_chain(CHANNEL)
    if (not slot.plugin or slot.plugin.get("format") != "clap"
            or slot.plugin.get("pluginId") != instrument_id
            or instrument_id != "org.ostf.portable-dsp.sine-mpe-reference"):
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "The host has no matching MPE reference instrument.")
    if slot.state is None or slot.state.status != "bound":
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "The native MPE state is not bound.")
    staged = stage_draft_track_unfreeze(
        frozen, LIMITS, channel_id=CHANNEL, expected_project_sha256=expected_frozen_sha256)
    archive = staged.output.copy_bytes()
    if inspect_draft_ostfp_track_freezes(archive, LIMITS).records:
        raise ValueError("The restored track still has a saved freeze.")
    restored = inspect_edition_ostfp(archive, LIMITS)
    score = restored.score.original.copy_bytes()
    restored_slot, = restored.inspect_production_device_chain(CHANNEL)
    if restored_slot.plugin != slot.plugin or restored_slot.state is None or restored_slot.state.status != "bound":
        raise ValueError("Unfreeze changed the instrument identity or state binding.")
    state = restored_slot.state_bytes.copy_bytes()
    if score != source.score.original.copy_bytes() or state != slot.state_bytes.copy_bytes():
        raise ValueError("Unfreeze changed the Score or the native instrument state.")
    with ZipFile(BytesIO(archive)) as package:
        if package.read(RENDER_PATH) != wav:
            raise ValueError("Unfreeze changed the retained render.")
    planner = import_module("check-mpe-adoption")
    result = planner.prepare(score, {"profile": "midi-ci-mpe", "manager": 1, "members": [2, 3]},
                             linear_end_tick=FRAMES)
    if result["status"] != "prepared":
        raise ValueError("The restored Score cannot be mapped to the fixture's MPE route.")
    messages = result["messages"]
    ticks = sorted({row[0] for row in messages})
    positions = read_core_source_frame_positions(score, ticks, RATE, len(score), 2000)
    if any(position.denominator != "1" or position.sample_frame != position.source_tick for position in positions):
        raise ValueError("Restored MIDI ticks no longer match the linear audition clock.")
    midi = import_module("check-mpe-player").standard_midi(
        [(tick, note, message) for tick, note, _, message in messages], stereo_pan=False)
    return archive, state, midi


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    sender = commands.add_parser("stage")
    for operand in ("plan", "state", "trace", "wave", "output"):
        sender.add_argument(operand, type=Path)
    for name in ("receive", "receive-window", "compare-window", "unfreeze"):
        receiver = commands.add_parser(name)
        receiver.add_argument("live", type=Path)
        receiver.add_argument("frozen", type=Path)
        receiver.add_argument("expected_frozen_sha256")
        receiver.add_argument("capture" if name == "compare-window" else "output", type=Path)
        if name in ("receive-window", "compare-window"):
            receiver.add_argument("--start-frame", type=int, required=True)
            receiver.add_argument("--end-frame", type=int, required=True, help="Exclusive frame in the retained WAV")
            if name == "compare-window":
                receiver.add_argument("--placement-frame", type=int, required=True)
                tolerance = receiver.add_mutually_exclusive_group()
                tolerance.add_argument("--max-error-lsb", type=float, default=0.0,
                                       help="Allowed sample error in units of the capture's least significant bit")
                tolerance.add_argument("--max-absolute-error", type=float,
                                       help="Read raw 48 kHz stereo interleaved Float32LE; compare in full-scale units")
                receiver.add_argument("--repeat-count", type=int, default=1,
                                      help="Check adjacent repetitions of the same authorized window")
                receiver.add_argument("--require-exact-pass", type=int, action="append", default=[],
                                      help="Require exact normalized samples on this one-based pass")
        elif name == "unfreeze":
            receiver.add_argument("--instrument-id", required=True, help="The matching CLAP ID discovered by the host")
    args = parser.parse_args()
    try:
        if args.command == "stage":
            result = stage_capture(args.plan, args.state, args.trace, args.wave, args.output)
        else:
            read_bounded = import_module("check-mpe-clap-delivery").read_bounded
            live = read_bounded(args.live, LIMIT)
            frozen = read_bounded(args.frozen, LIMIT)
            if args.command in ("receive-window", "compare-window"):
                wav, result = receive_window(live, frozen, args.expected_frozen_sha256,
                                             args.start_frame, args.end_frame)
                if args.command == "compare-window":
                    captured = read_bounded(args.capture, 1_048_576)
                    result = {**result, **compare_window_render(wav, captured, args.placement_frame,
                                                                 args.max_error_lsb, args.repeat_count,
                                                                 max_absolute_error=args.max_absolute_error,
                                                                 exact_passes=args.require_exact_pass)}
                else:
                    with args.output.open("xb") as output:
                        output.write(wav)
            elif args.command == "receive":
                wav = receive(live, frozen, args.expected_frozen_sha256)
                with args.output.open("xb") as output:
                    output.write(wav)
                result = {"status": "retained-audio", "waveSha256": digest(wav), "frames": FRAMES, "sampleRateHz": RATE}
            else:
                archive, state, midi = unfreeze(live, frozen, args.expected_frozen_sha256, args.instrument_id)
                args.output.mkdir()
                result = {"status": "unfreeze-staged", "sdkVersion": SDK_VERSION}
                for name, data in (("unfrozen.ostfp", archive), ("instrument-state.bin", state), ("replay.mid", midi)):
                    (args.output / name).write_bytes(data)
                result.update({"archiveSha256": digest(archive), "stateSha256": digest(state), "midiSha256": digest(midi)})
    except (OSError, ValueError) as error:
        code = error.diagnostic.code if isinstance(error, SdkError) else "REFERENCE.MPE_FREEZE_REFUSED"
        print(json.dumps({"status": "refused", "code": code, "reason": str(error)}))
        return 1
    print(json.dumps(result, indent=2))
    return int(result["status"] == "refused")


if __name__ == "__main__":
    raise SystemExit(main())
