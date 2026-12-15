# SPDX-License-Identifier: MIT
"""Compare offline native DSP continuity, reconstructed seeks and hard resets."""

from array import array
import argparse
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import struct

from ostf_sdk import SDK_VERSION, OstfpLimits, SdkError, inspect_edition_ostfp, package_score
from portable_dsp_delay import FixedDelay
from portable_dsp_gain_smoother import GainEvent, GainSmoother
from portable_dsp_native import ABI_VERSION


def digest_f32(samples):
    return sha256(struct.pack(f"<{len(samples)}f", *samples)).hexdigest()


def check_rate(library, project, vectors, rate):
    scale = rate // vectors["baseSampleRateHz"]
    visit_frames = vectors["visitFramesAtBaseRate"] * scale
    tempo_at = vectors["tempoBoundaryFrameAtBaseRate"] * scale
    ramp_frames = vectors["gainRampFramesAtBaseRate"] * scale
    delay_frames = vectors["delayFramesAtBaseRate"] * scale
    plan_frames = 2 * visit_frames
    render_frames = plan_frames + delay_frames
    windows = [(start * scale, end * scale) for start, end in vectors["bypassWindowsAtBaseRate"]]
    seek_frames = [frame * scale for frame in vectors["seekFramesAtBaseRate"]]
    positions = project.inspect_plan_source_ticks("transport", range(plan_frames), rate, 2000)
    try:
        project.inspect_plan_source_ticks("transport", [plan_frames], rate, 2000)
    except SdkError as error:
        end_refusal = error.diagnostic.code
        if end_refusal != "SDK.INVALID_ARGUMENT":
            raise
    else:
        raise AssertionError("The Plan mapped a frame after the final Visit.")

    raw = array("f")
    points = {}
    mapping = []
    for row in positions:
        frame = row.output_frame
        tick = Fraction(int(row.source_tick.numerator), int(row.source_tick.denominator))
        phase = frame % visit_frames
        expected = Fraction(phase, scale) if phase < tempo_at else 4 + Fraction(phase - tempo_at, 2 * scale)
        expected_visit = "first" if frame < visit_frames else "repeat"
        if tick != expected or row.visit_id != expected_visit or row.segment_index != 0:
            raise AssertionError(f"Unexpected Source Tick or Visit at frame {frame}.")
        mapping.append([frame, row.visit_id, str(tick.numerator), str(tick.denominator)])
        raw.append(vectors["sourceSamples"][int(tick)])
        if tick == 0:
            points[frame] = GainEvent(0, 1)
        elif tick == 4:
            points[frame] = GainEvent(0, 0.5, ramp_frames)
        elif tick == 6:
            points[frame] = GainEvent(0, 2)
    raw.extend([0] * delay_frames)
    bypassed = {frame for start, end in windows for frame in range(start, end)}

    def reference(origin, *, apply_bypass=True):
        result = []
        for frame in range(origin, render_frames):
            source = frame - delay_frames
            if source < origin:
                result.append(0)
                continue
            phase = source % visit_frames
            visit_start = source - phase
            if phase >= tempo_at + ramp_frames:
                gain = 2
            elif phase >= tempo_at and origin <= visit_start + tempo_at:
                gain = 1 - Fraction(phase - tempo_at + 1, 2 * ramp_frames)
            else:
                gain = 1
            result.append(raw[source] if apply_bypass and frame in bypassed else raw[source] * gain)
        return array("f", result)

    def replay(seek, block_frames, *, reset_at_seek=False):
        config = dict(sample_rate_hz=rate, max_block_frames=block_frames, channels=1, delay_frames=delay_frames)
        collected = array("f")
        with (
            GainSmoother(library, max_block_frames=block_frames, channels=1, max_events=block_frames) as gain,
            FixedDelay(library, **config) as wet,
            FixedDelay(library, **config) as dry,
        ):
            offset = 0
            while offset < render_frames:
                if reset_at_seek and offset == seek:
                    gain.reset()
                    wet.reset()
                    dry.reset()
                stop = min(offset + block_frames, render_frames)
                if offset < seek < stop:
                    stop = seek
                wet_block = raw[offset:stop]
                dry_block = wet_block[:]
                events = [GainEvent(frame - offset, event.linear_gain, event.ramp_frames)
                          for frame, event in points.items() if offset <= frame < stop]
                gain.process(wet_block, events)
                wet.process(wet_block)
                dry.process(dry_block)
                if offset >= seek:
                    collected.extend(dry_block[index] if frame in bypassed else wet_block[index]
                                     for index, frame in enumerate(range(offset, stop)))
                offset = stop
        return collected

    continuous = replay(0, render_frames)
    if continuous.tobytes() != reference(0).tobytes():
        raise AssertionError("The native graph differs from the independent delay/ramp oracle.")
    if replay(0, 5).tobytes() != continuous.tobytes():
        raise AssertionError("The native graph depends on host block size.")
    wet_only = reference(0, apply_bypass=False)
    bypass_changed_frames = [frame for frame, value in enumerate(continuous) if value != wet_only[frame]]
    if not bypass_changed_frames or not set(bypass_changed_frames) <= bypassed:
        raise AssertionError("Bypass did not change the signal only within the selected windows.")
    seeks = []
    for frame in seek_frames:
        reconstructed = replay(frame, 3)
        reset = replay(frame, 5, reset_at_seek=True)
        if reconstructed.tobytes() != continuous[frame:].tobytes() or reset.tobytes() != reference(frame).tobytes():
            raise AssertionError(f"Unexpected seek or reset output at frame {frame}.")
        if reset.tobytes() == reconstructed.tobytes() or any(reset[:delay_frames]):
            raise AssertionError(f"The reset did not clear history at frame {frame}.")
        seeks.append({"frame": frame, "visitId": positions[frame].visit_id,
                      "restoredSha256": digest_f32(reconstructed), "resetSha256": digest_f32(reset)})
    return {"sampleRateHz": rate, "planFrames": plan_frames, "tailFrames": delay_frames,
            "mapping": mapping, "outOfPlanCode": end_refusal,
            "gainEvents": [[frame, event.linear_gain, event.ramp_frames] for frame, event in points.items()],
            "bypassWindows": windows, "bypassChangedFrames": bypass_changed_frames, "pcmSha256": digest_f32(continuous),
            "tail": list(continuous[-delay_frames:]), "seeks": seeks}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path, help="Trusted local Portable DSP C ABI library")
    parser.add_argument("fixture_directory", type=Path, help="Directory containing the transport fixture")
    parser.add_argument("--export", type=Path, help="New directory for the packed score and report")
    args = parser.parse_args()
    score = (args.fixture_directory / "transport-seek.ostf").read_bytes()
    vectors = json.loads((args.fixture_directory / "transport-seek-vectors.json").read_bytes())
    limits = OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=8)
    packed = package_score(score, limits, "transport-seek", "Repeat through a tempo boundary").original.copy_bytes()
    project = inspect_edition_ostfp(packed, limits)
    if project.score.original.copy_bytes() != score:
        raise AssertionError("Packaging changed the source score.")
    report = {
        "sdkVersion": SDK_VERSION, "abiVersion": ABI_VERSION, "archiveSha256": sha256(packed).hexdigest(),
        "librarySha256": sha256(args.library.read_bytes()).hexdigest(),
        "rates": [check_rate(args.library, project, vectors, rate) for rate in vectors["sampleRatesHz"]],
    }
    data = json.dumps(report, indent=2)
    if args.export:
        args.export.mkdir()
        (args.export / "transport-seek.ostfp").write_bytes(packed)
        (args.export / "report.json").write_text(data + "\n", encoding="utf-8")
    print(data)


if __name__ == "__main__":
    main()
