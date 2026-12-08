# SPDX-License-Identifier: MIT
"""Compile saved gain automation or apply it to a bound native Audio Region."""

from argparse import ArgumentParser
from array import array
from bisect import bisect_right
from fractions import Fraction
from io import BytesIO
import json
from math import ceil
from pathlib import Path
import sys
import wave

from ostf_sdk import OstfpInspection, OstfpLimits, SdkError, open_project, read_core_source_frame_positions


LIMITS = OstfpLimits(max_archive_bytes=16 * 1024 * 1024, max_expanded_bytes=16 * 1024 * 1024, max_members=256)


def only(items, description):
    if len(items) != 1:
        raise ValueError(f"Expected one {description}.")
    return items[0]


def linear_events(ticks, positions, points, frames, initial, static, mapped):
    """Compile each affine section on the sample grid, including clipped sections."""
    point_ticks = [point["atTick"] for point in points]
    events = []
    current = initial
    for left_tick, right_tick, left, right in zip(ticks[:-1], ticks[1:], positions[:-1], positions[1:], strict=True):
        first, stop = ceil(left), min(frames, ceil(right))
        if first >= stop:
            continue
        index = bisect_right(point_ticks, left_tick) - 1
        if index < 0:
            first_gain = last_gain = static
        elif index == len(points) - 1:
            first_gain = last_gain = mapped(points[index]["value"])
        else:
            prior, following = points[index:index + 2]

            def gain_at(frame):
                tick = left_tick + (frame - left) * (right_tick - left_tick) / (right - left)
                ratio = (tick - prior["atTick"]) / (following["atTick"] - prior["atTick"])
                return mapped(prior["value"] + (following["value"] - prior["value"]) * float(ratio))

            first_gain, last_gain = gain_at(first), gain_at(stop - 1)

        if current != first_gain:
            events.append({"frame": first, "linearGain": first_gain, "rampFrames": 0})
        if last_gain != first_gain:
            # The smoother advances one step on the frame receiving a ramp event.
            events.append({"frame": first + 1, "linearGain": last_gain, "rampFrames": stop - first - 1})
        current = last_gain
    return events


def prepare_gain_plan(archive, lane_id, start_tick, end_tick, *, track_id=None):
    """Read verified members and resolve one normalized lane for a gain effect."""
    return compile_gain_plan(open_gain_project(archive), lane_id, start_tick, end_tick, track_id=track_id)


def open_gain_project(archive):
    project = open_project(archive, LIMITS)
    if not isinstance(project, OstfpInspection):
        raise ValueError("Expected an OSTFP with Production and Portable DSP documents.")
    return project


def exact_frame(position):
    return Fraction(int(position.numerator), int(position.denominator))


def compile_gain_plan(project, lane_id, start_tick, end_tick, *, track_id=None, placement=None):
    if type(start_tick) is not int or type(end_tick) is not int or not 0 <= start_tick < end_tick:
        raise ValueError("Expected a nonnegative, half-open Source Tick interval.")
    manifest = json.loads(project.read_member("manifest.json").copy_bytes())

    def document(role):
        entry = only([row for row in manifest["documents"] if row["role"] == role], f"{role} document")
        return json.loads(project.read_member(entry["path"]).copy_bytes())

    production, dsp = document("productionSession"), document("dsp")
    lanes = production.get("automation", [])
    lane = only([row for row in lanes if row["id"] == lane_id], "saved automation lane with that ID")
    target = lane["target"]
    if target["kind"] != "device" or lane["interpolation"] not in ("step", "linear") or lane["valueType"] != "number":
        raise ValueError("The lane must be normalized numeric step or linear automation of a device parameter.")
    device_id = target["deviceId"]
    device = only([row for row in project.portable_device_dependencies if row.device_id == device_id],
                  "selected Portable DSP device")
    if device.status != "mapped" or not device.enabled or device.bypass:
        raise ValueError("The selected Portable DSP effect must be available, enabled and active.")
    if track_id is not None or placement is not None:
        channel = only([row for row in production["channels"] if device_id in row.get("deviceIds", [])],
                       "owning channel for the saved gain device")
        if track_id is not None and (channel["kind"] != "track" or channel.get("trackId") != track_id):
            raise ValueError("The saved gain device must belong to the selected audition track.")
        if placement is not None:
            if channel["kind"] != "audioTrack" or channel["id"] != placement.channel_id:
                raise ValueError("The saved gain device must belong to the Audio Region's channel.")
            region = only([row for row in production["audioRegions"] if row["id"] == placement.region_id],
                          "selected Audio Region")
            if region["mute"] or "pitchPolicy" in region:
                raise ValueError("Expected an unmuted native Audio Region.")
            if channel.get("mute") or channel["audioChannels"] not in (1, 2):
                raise ValueError("Expected an unmuted mono or stereo Audio Region channel.")
    if any(other is not lane and other["target"].get("deviceId") == device_id for other in lanes):
        raise ValueError("This example supports one automation lane on the selected effect.")

    graph = only([row for row in dsp["graphs"] if row["id"] == device.graph_id], "bound graph")
    node = only(graph["nodes"], "gain node")
    parameter = only(graph["parameters"], "exported gain parameter")
    main = only(graph["inputs"], "main input")
    path = [
        {"from": {"kind": "input", "id": main["id"]}, "to": {"kind": "node", "id": node["id"], "port": "in"}},
        {"from": {"kind": "node", "id": node["id"]}, "to": {"kind": "output"}},
    ]
    if (graph["role"] != "effect" or node["kind"] != "gain" or parameter["nodeId"] != node["id"]
            or parameter["id"] != target["parameterId"] or parameter["field"] != "gain"
            or parameter["scale"] != "linear" or parameter["quantization"] != "continuous"
            or graph["channels"] not in (1, 2) or main["binding"] != "main"
            or len(graph["connections"]) != len(path) or any(edge not in graph["connections"] for edge in path)
            or graph["tailFrames"] or graph["compensationFrames"]):
        raise ValueError("Expected a single zero-latency gain effect with a continuous linear gain mapping.")
    if placement is not None and (graph["sampleRateHz"] != placement.sample_rate_hz
                                  or graph["channels"] != channel["audioChannels"]):
        raise ValueError("The saved gain graph must match the Audio Region rate and channel width.")
    low, high, static = parameter["minimum"], parameter["maximum"], node["gain"]
    if not 0 <= low < high <= 1 or not 0 <= static <= 1:
        raise ValueError("The standalone gain example supports linear gains from zero to one.")

    def mapped(normalized):
        return low + (high - low) * normalized

    active = only([row for row in project.inspect_production_automation(start_tick)
                   if row.lane_id == lane_id], "evaluated automation lane")
    initial = static if active.value is None else mapped(active.value)
    score = project.score.original.copy_bytes()
    points = [point for point in lane["points"] if start_tick < point["atTick"] < end_tick]
    linear = lane["interpolation"] == "linear"
    boundaries = {start_tick, end_tick, *[point["atTick"] for point in points]}
    if linear:
        boundaries.update(change["at"] for change in json.loads(score)["timeline"]["tempoChanges"]
                          if start_tick < change["at"] < end_tick)
    ticks = sorted(boundaries)
    clock = read_core_source_frame_positions(score, ticks,
                                              graph["sampleRateHz"], LIMITS.max_expanded_bytes, 100000)
    exact = [exact_frame(row) for row in clock]
    origin = exact[0] if placement is None else ceil(exact[0])
    if placement is None:
        frames = round(exact[-1] - origin)
    else:
        crop_end = exact_frame(placement.start) + placement.source_frame_count
        frames = ceil(min(exact[-1], crop_end)) - origin
        if frames <= 0:
            raise ValueError("The selected Audio Region interval contains no native source frames.")
    if frames == 0:
        raise ValueError("The selected interval is shorter than one rounded audio frame.")
    events = []
    if linear:
        events = linear_events(ticks, [position - origin for position in exact], lane["points"],
                               frames, initial, static, mapped)
    else:
        for position, point in zip(exact[1:-1], points, strict=True):
            relative = position - origin
            if placement is not None:
                frame = ceil(relative)
                if frame >= frames:
                    break
                # No output sample separates these steps. Only the last value is audible.
                if events and events[-1]["frame"] == frame:
                    events.pop()
            else:
                frame = round(relative)
            if frame >= frames or (events and events[-1]["frame"] == frame):
                raise ValueError("Saved gain changes must map to distinct frames before the exclusive WAV end.")
            events.append({"frame": frame, "linearGain": mapped(point["value"]), "rampFrames": 0})
    plan = {"graphId": graph["id"], "deviceId": device_id, "parameterId": parameter["id"],
            "startTick": start_tick, "endTick": end_tick, "sampleRateHz": graph["sampleRateHz"],
            "channels": graph["channels"], "frames": frames, "initialGain": initial, "events": events}
    return plan if placement is None else plan | {
        "regionGainDb": region["gainDb"], "regionFadeInTicks": region.get("fadeInTicks", 0),
        "regionFadeOutTicks": region.get("fadeOutTicks", 0),
    }


def audio_region_level(score, placement, plan):
    """Build a linear-in-Tick fade on the original clip's Score clock."""
    static_gain = 10 ** (plan["regionGainDb"] / 20)
    fade_in, fade_out = plan["regionFadeInTicks"], plan["regionFadeOutTicks"]
    if not (fade_in or fade_out):
        return lambda frame: static_gain
    start, end = placement.start.source_tick, placement.end.source_tick
    if fade_in + fade_out > end - start:
        raise ValueError("The saved Audio Region fades must fit inside the original clip.")
    ticks = sorted({start, start + fade_in, end - fade_out, end, *(
        change["at"] for change in json.loads(score)["timeline"]["tempoChanges"] if start < change["at"] < end
    )})
    clock = read_core_source_frame_positions(score, ticks, plan["sampleRateHz"], LIMITS.max_expanded_bytes, 100000)
    exact = [exact_frame(row) for row in clock]
    levels = [min(Fraction(1), Fraction(tick - start, fade_in) if fade_in else Fraction(1),
                  Fraction(end - tick, fade_out) if fade_out else Fraction(1)) for tick in ticks]
    boundaries = [ceil(frame) for frame in exact[:-1]]
    segments = []
    for absolute, left, right, low, high in zip(boundaries, exact[:-1], exact[1:], levels[:-1], levels[1:], strict=True):
        slope = (high - low) / (right - left)
        segments.append((float(low + (absolute - left) * slope), float(slope)))

    def level(frame):
        index = bisect_right(boundaries, frame) - 1
        base, slope = segments[index]
        return static_gain * (base + (frame - boundaries[index]) * slope)

    return level


def write_region_gain(asset, placement, phase, source_offset, timeline_start, level, library, destination, plan):
    helpers = Path(__file__).resolve().parents[2] / "sdk" / "portable-dsp" / "examples" / "c-api"
    sys.path.insert(0, str(helpers))
    from pcm16_wav import DEFAULT_BLOCK_FRAMES, new_pcm16_wav, new_pcm24_wav, write_pcm16_samples, write_pcm24_samples
    from portable_dsp_gain_plan_wav import prepare_gain_plan_stream

    frames, rate, channels = (plan[key] for key in ("frames", "sampleRateHz", "channels"))
    count = min(placement.source_frame_count - source_offset, frames + bool(phase))
    with wave.open(BytesIO(asset.copy_bytes()), "rb") as source:
        width = source.getsampwidth()
        if (source.getframerate() != rate or source.getnchannels() != channels or width not in (2, 3)
                or placement.source_start_frame + placement.source_frame_count > source.getnframes()):
            raise ValueError("The bound WAV must contain the PCM16 or PCM24 crop at the saved rate and width.")
        source.setpos(placement.source_start_frame + source_offset)
        samples = source.readframes(count)
        if len(samples) != count * channels * width:
            raise ValueError("The bound WAV ended before the saved Audio Region crop.")
    create_wav, write_samples = (new_pcm16_wav, write_pcm16_samples) if width == 2 else (new_pcm24_wav, write_pcm24_samples)
    prepare = prepare_gain_plan_stream(library, plan)
    scale, fraction = 1 << (width * 8 - 1), float(phase)
    stride = width * channels
    with create_wav(destination, channels=channels, rate=rate, frames=frames) as output:
        with prepare(sample_rate_hz=rate, max_block_frames=DEFAULT_BLOCK_FRAMES, channels=channels) as processor:
            for start in range(0, frames, DEFAULT_BLOCK_FRAMES):
                block = array("f")
                for frame in range(start, min(start + DEFAULT_BLOCK_FRAMES, frames)):
                    region_gain = level(timeline_start + frame)
                    left = frame * stride
                    right = min(frame + 1, count - 1) * stride
                    for offset in range(0, stride, width):
                        first = int.from_bytes(samples[left + offset:left + offset + width], sys.byteorder, signed=True)
                        second = int.from_bytes(samples[right + offset:right + offset + width], sys.byteorder, signed=True)
                        block.append((first + (second - first) * fraction) * region_gain / scale)
                processor.process(block)
                write_samples(output, block)
    result = {"sampleRateHz": rate, "channels": channels, "sourceFrames": frames, "outputFrames": frames,
              "tailFrames": 0, "initialGain": plan["initialGain"], "eventCount": len(plan["events"])}
    return result if width == 2 else result | {"sampleBits": 24}


def render_audio_region_gain(archive, lane_id, region_id, library, destination, *, source_ticks=None):
    project = open_gain_project(archive)
    placement = project.inspect_native_audio_region_placement(region_id, 100000)
    clip_start, clip_end = exact_frame(placement.start), exact_frame(placement.end)
    start_tick, end_tick = placement.start.source_tick, placement.end.source_tick
    start, end = clip_start, clip_end
    if source_ticks is not None:
        first, last = source_ticks
        if not start_tick <= first < last <= end_tick:
            raise ValueError("The requested Source Tick interval must lie inside the selected Audio Region.")
        start_tick, end_tick = first, last
        bounds = read_core_source_frame_positions(project.score.original.copy_bytes(), (first, last),
                                                  placement.sample_rate_hz, LIMITS.max_expanded_bytes, 100000)
        start, end = map(exact_frame, bounds)
    plan = compile_gain_plan(project, lane_id, start_tick, end_tick, placement=placement)
    asset = project.resolve_resource(placement.document_path, "productionAsset", placement.source_asset_id)
    source_offset = ceil(start) - ceil(clip_start)
    phase = ceil(clip_start) - clip_start
    level = audio_region_level(project.score.original.copy_bytes(), placement, plan)
    result = write_region_gain(asset, placement, phase, source_offset, ceil(start), level, library, destination, plan)
    crop_end = clip_start + placement.source_frame_count
    audible_end = min(end, crop_end)
    return {"audioRegionId": region_id, "channelId": placement.channel_id, "sourceAssetId": placement.source_asset_id,
            "sourceStartFrame": placement.source_start_frame,
            "renderSourceStartFrame": placement.source_start_frame + source_offset, "timelineStartFrame": ceil(start),
            "timelineEndFrame": ceil(audible_end), "exactTimelineStartFrame": str(start),
            "exactTimelineEndFrame": str(audible_end), "exactRegionEndFrame": str(clip_end),
            "exactSourceCropEndFrame": str(crop_end),
            "sourceInterpolationPhase": str(phase), "gainPlan": plan, "audioResult": result}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("lane_id")
    parser.add_argument("--track-id", help="Require the saved gain device to belong to this Core track.")
    parser.add_argument("--source-ticks", type=int, nargs=2, metavar=("START", "END"),
                        help="Half-open Source Tick range. With an Audio Region, defaults to the whole clip.")
    parser.add_argument("--audio-region-id", help="Render the bound native Audio Region's saved crop through the gain lane.")
    parser.add_argument("--library", type=Path, help="Installed Portable DSP C shared library for Audio Region rendering.")
    parser.add_argument("--output-wav", type=Path, help="New WAV for the processed Audio Region crop.")
    args = parser.parse_args()
    if args.audio_region_id is not None:
        if args.library is None or args.output_wav is None or args.track_id is not None:
            parser.error("--audio-region-id requires --library and --output-wav and excludes --track-id")
    elif args.library is not None or args.output_wav is not None:
        parser.error("--library and --output-wav require --audio-region-id")
    elif args.source_ticks is None:
        parser.error("supply --source-ticks or --audio-region-id")
    try:
        with args.project.open("rb") as source:
            archive = source.read(LIMITS.max_archive_bytes + 1)
        if args.audio_region_id is None:
            result = prepare_gain_plan(archive, args.lane_id, *args.source_ticks, track_id=args.track_id)
        else:
            result = render_audio_region_gain(archive, args.lane_id, args.audio_region_id, args.library,
                                              args.output_wav, source_ticks=args.source_ticks)
    except (OSError, ValueError, SdkError, RuntimeError, MemoryError, EOFError, wave.Error) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(result, allow_nan=False))


if __name__ == "__main__":
    main()
