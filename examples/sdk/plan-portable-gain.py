# SPDX-License-Identifier: MIT
"""Compile saved gain automation or apply it to a bound native Audio Region."""

from argparse import ArgumentParser
from array import array
from bisect import bisect_right
from contextlib import ExitStack, closing
from fractions import Fraction
from functools import partial
from graphlib import TopologicalSorter
from hashlib import sha256
from io import BytesIO
import json
from math import ceil, fsum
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
    return compile_gain_plan(open_preview_project(archive), lane_id, start_tick, end_tick, track_id=track_id)


def open_preview_project(archive):
    project = open_project(archive, LIMITS)
    if not isinstance(project, OstfpInspection):
        raise ValueError("Expected an OSTFP project.")
    return project


def exact_frame(position):
    return Fraction(int(position.numerator), int(position.denominator))


def read_gain_document(project, role):
    manifest = json.loads(project.read_member("manifest.json").copy_bytes())
    entry = only([row for row in manifest["documents"] if row["role"] == role], f"{role} document")
    return json.loads(project.read_member(entry["path"]).copy_bytes())


def inspect_gain_effect(project, dsp, lane, lanes):
    target = lane["target"]
    device_id = target["deviceId"]
    device = only([row for row in project.portable_device_dependencies if row.device_id == device_id],
                  "selected Portable DSP device")
    if device.status != "mapped" or not device.enabled or device.bypass:
        raise ValueError("The selected Portable DSP effect must be available, enabled and active.")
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
    low, high, static = parameter["minimum"], parameter["maximum"], node["gain"]
    if not 0 <= low < high <= 1 or not 0 <= static <= 1:
        raise ValueError("The standalone gain example supports linear gains from zero to one.")

    return graph, low, high, static


def compile_gain_plan(project, lane_id, start_tick, end_tick, *, track_id=None, placement=None,
                      audio_channel_id=None, mixer_target=None):
    if type(start_tick) is not int or type(end_tick) is not int or not 0 <= start_tick < end_tick:
        raise ValueError("Expected a nonnegative, half-open Source Tick interval.")
    production, dsp = (read_gain_document(project, role) for role in ("productionSession", "dsp"))
    lanes = production.get("automation", [])
    lane = only([row for row in lanes if row["id"] == lane_id], "saved automation lane with that ID")
    target = lane["target"]
    if target["kind"] != "device" or lane["interpolation"] not in ("step", "linear") or lane["valueType"] != "number":
        raise ValueError("The lane must be normalized numeric step or linear automation of a device parameter.")
    device_id = target["deviceId"]
    audio_grid = placement is not None or audio_channel_id is not None or mixer_target is not None
    if track_id is not None or audio_grid:
        channel = only([row for row in production["channels"] if device_id in row.get("deviceIds", [])],
                       "owning channel for the saved gain device")
        if track_id is not None and (channel["kind"] != "track" or channel.get("trackId") != track_id):
            raise ValueError("The saved gain device must belong to the selected audition track.")
        if audio_channel_id is not None and (channel["kind"] != "audioTrack" or channel["id"] != audio_channel_id):
            raise ValueError("The saved gain device must belong to the selected Audio Track.")
        if mixer_target is not None and (channel["kind"], channel["id"]) != mixer_target:
            raise ValueError(f"The saved gain device must belong to the selected {mixer_target[0].capitalize()}.")
        if audio_grid and channel["audioChannels"] not in (1, 2):
            raise ValueError("Expected a mono or stereo mixer channel.")
        if placement is not None:
            if channel["kind"] != "audioTrack" or channel["id"] != placement.channel_id:
                raise ValueError("The saved gain device must belong to the Audio Region's channel.")
            region = only([row for row in production["audioRegions"] if row["id"] == placement.region_id],
                          "selected Audio Region")
            if region["mute"] or channel.get("mute") or "pitchPolicy" in region:
                raise ValueError("Expected an unmuted native Audio Region.")
    graph, low, high, static = inspect_gain_effect(project, dsp, lane, lanes)
    if audio_grid and graph["channels"] != channel["audioChannels"]:
        raise ValueError("The saved gain graph must match its mixer channel width.")
    if placement is not None and graph["sampleRateHz"] != placement.sample_rate_hz:
        raise ValueError("The saved gain graph must match the Audio Region rate.")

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
    origin = ceil(exact[0]) if audio_grid else exact[0]
    frames = ceil(exact[-1]) - origin if audio_grid else round(exact[-1] - origin)
    if placement is not None:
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
            if audio_grid:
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
    plan = {"graphId": graph["id"], "deviceId": device_id, "parameterId": target["parameterId"],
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


def read_audio_crop(asset, placement, phase, source_offset, frames, rate, channels, *, max_bytes):
    count = min(placement.source_frame_count - source_offset, frames + bool(phase))
    with wave.open(BytesIO(asset.copy_bytes()), "rb") as source:
        width = source.getsampwidth()
        if (source.getframerate() != rate or source.getnchannels() != channels or width not in (2, 3)
                or placement.source_start_frame + placement.source_frame_count > source.getnframes()):
            raise ValueError("The bound WAV must contain the PCM16 or PCM24 crop at the saved rate and width.")
        expected_bytes = count * channels * width
        if expected_bytes > max_bytes:
            raise ValueError("The requested audio crops exceed the WAV input byte limit.")
        source.setpos(placement.source_start_frame + source_offset)
        samples = source.readframes(count)
        if len(samples) != expected_bytes:
            raise ValueError("The bound WAV ended before the saved Audio Region crop.")
    return samples, width


def add_audio_crop(block, block_start, block_end, clip_start, clip_end, samples, width, channels, phase, level):
    stride = width * channels
    scale = 1 << (width * 8 - 1)
    last = len(samples) - stride
    for absolute in range(max(block_start, clip_start), min(block_end, clip_end)):
        gain = level(absolute)
        left = (absolute - clip_start) * stride
        right = min(left + stride, last)
        start = (absolute - block_start) * channels
        for channel in range(channels):
            offset = channel * width
            first = int.from_bytes(samples[left + offset:left + offset + width], sys.byteorder, signed=True)
            second = int.from_bytes(samples[right + offset:right + offset + width], sys.byteorder, signed=True)
            block[start + channel] += (first + (second - first) * phase) * gain / scale


def apply_channel_levels(block, channels, start, levels):
    final_samples = []
    for offset in range(0, len(block), channels):
        gains = levels(start + offset // channels)
        final_samples.extend(sample * gain for sample, gain in zip(block[offset:offset + channels], gains, strict=True))
    return final_samples


def gain_audio_blocks(library, plan, timeline_start, contributions, channel_levels):
    helpers = Path(__file__).resolve().parents[2] / "sdk" / "portable-dsp" / "examples" / "c-api"
    sys.path.insert(0, str(helpers))
    from pcm16_wav import DEFAULT_BLOCK_FRAMES
    frames, rate, channels = (plan[key] for key in ("frames", "sampleRateHz", "channels"))
    with ExitStack() as stack:
        processor = open_mix_gain(stack, library, plan if "deviceId" in plan else None, DEFAULT_BLOCK_FRAMES, rate, channels)
        for start in range(timeline_start, timeline_start + frames, DEFAULT_BLOCK_FRAMES):
            stop = min(start + DEFAULT_BLOCK_FRAMES, timeline_start + frames)
            mixed = [0.0] * ((stop - start) * channels)
            for clip_start, clip_end, samples, source_width, phase, level in contributions:
                add_audio_crop(mixed, start, stop, clip_start, clip_end, samples, source_width, channels, phase, level)
            block = mixed
            if processor is not None:
                block = array("f", mixed)
                processor.process(block)
            if channel_levels is None:
                yield block
            else:
                yield apply_channel_levels(block, channels, start, channel_levels)


def require_gain_library(library, needs_device):
    if library is None and needs_device:
        raise ValueError("--library is required for the selected Portable DSP gain device.")


def preflight_audio(library, plans, block_frames, audio):
    with ExitStack() as stack:
        for plan in plans:
            open_mix_gain(stack, library, plan, block_frames, audio["sampleRateHz"], audio["channels"], initialize_only=True)
    return {"plannedAudio": audio, "preflight": {"requiresLibrary": bool(plans), "preparedGainDevices": len(plans)}}


class PcmOutputMeasurement:
    def __init__(self, channels, start_frame, possible_ranges=None):
        self.peaks = [0] * channels
        self.frame = start_frame
        self.silent = 0
        self.first_nonzero = None
        self.end_nonzero = None
        self.possible_ranges = possible_ranges
        self.range_starts = [start for start, _ in (possible_ranges or ())]
        self.nonzero_inside = 0
        self.nonzero_outside = 0
        self.wav_identity = None

    def inspect_wav(self, path):
        """Fingerprint the finalized RIFF bytes before the destination is published."""
        digest = sha256()
        size = 0
        with path.open("rb") as source:
            for block in iter(lambda: source.read(1024 * 1024), b""):
                digest.update(block)
                size += len(block)
        self.wav_identity = {"sha256": digest.hexdigest(), "bytes": size}

    def observe(self, samples):
        has_signal = False
        for index, sample in enumerate(samples):
            channel = index % len(self.peaks)
            self.peaks[channel] = max(self.peaks[channel], abs(sample))
            has_signal = has_signal or sample != 0
            if channel == len(self.peaks) - 1:
                if has_signal:
                    if self.first_nonzero is None:
                        self.first_nonzero = self.frame
                    self.end_nonzero = self.frame + 1
                    if self.possible_ranges is not None:
                        index = bisect_right(self.range_starts, self.frame) - 1
                        if index >= 0 and self.frame < self.possible_ranges[index][1]:
                            self.nonzero_inside += 1
                        else:
                            self.nonzero_outside += 1
                else:
                    self.silent += 1
                self.frame += 1
                has_signal = False
            yield sample

    def report(self):
        return {"peakPcmByChannel": self.peaks, "silentFrames": self.silent,
                "nonzeroTimelineFrameRange": None if self.first_nonzero is None else [self.first_nonzero, self.end_nonzero]}

    def output_report(self):
        result = {"pcmMeasurement": self.report()}
        if self.wav_identity is not None:
            result["wavIdentity"] = self.wav_identity
        if self.possible_ranges is not None:
            possible_frames = sum(end - start for start, end in self.possible_ranges)
            result["sourceRangeComparison"] = {
                "possibleTimelineFrameRanges": self.possible_ranges,
                "nonzeroFramesInside": self.nonzero_inside, "nonzeroFramesOutside": self.nonzero_outside,
                "zeroFramesInside": possible_frames - self.nonzero_inside,
            }
        return result


def write_gain_audio(library, destination, plan, timeline_start, width, contributions, *, channel_levels=None,
                     possible_ranges=None):
    require_gain_library(library, "deviceId" in plan)
    helpers = Path(__file__).resolve().parents[2] / "sdk" / "portable-dsp" / "examples" / "c-api"
    sys.path.insert(0, str(helpers))
    from pcm16_wav import DEFAULT_BLOCK_FRAMES, new_pcm16_wav, new_pcm24_wav, write_pcm16_samples, write_pcm24_samples

    frames, rate, channels = (plan[key] for key in ("frames", "sampleRateHz", "channels"))
    if destination is None:
        return preflight_audio(library, [plan] if "deviceId" in plan else [], DEFAULT_BLOCK_FRAMES,
                               {"sampleRateHz": rate, "channels": channels, "sampleBits": width * 8, "outputFrames": frames})
    create_wav, write_samples = (new_pcm16_wav, write_pcm16_samples) if width == 2 else (new_pcm24_wav, write_pcm24_samples)
    measurement = PcmOutputMeasurement(channels, timeline_start, possible_ranges) if possible_ranges is not None else None
    if measurement is not None:
        write_samples = partial(write_samples, observe=measurement.observe)
    inspect_staged = measurement.inspect_wav if measurement is not None else None
    with create_wav(destination, channels=channels, rate=rate, frames=frames, inspect_staged=inspect_staged) as output:
        with closing(gain_audio_blocks(library, plan, timeline_start, contributions, channel_levels)) as blocks:
            for block in blocks:
                write_samples(output, block)
    result = {"sampleRateHz": rate, "channels": channels, "sourceFrames": frames, "outputFrames": frames, "tailFrames": 0}
    if "deviceId" in plan:
        result |= {"initialGain": plan["initialGain"], "eventCount": len(plan["events"])}
    if measurement is not None:
        result |= measurement.output_report()
    return result if width == 2 else result | {"sampleBits": 24}


def render_audio_region_gain(archive, lane_id, region_id, library, destination, *, source_ticks=None):
    project = open_preview_project(archive)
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
    crop_end = clip_start + placement.source_frame_count
    audible_end = min(end, crop_end)
    samples, width = read_audio_crop(asset, placement, phase, source_offset, plan["frames"], plan["sampleRateHz"],
                                     plan["channels"], max_bytes=LIMITS.max_expanded_bytes)
    contribution = (ceil(start), ceil(audible_end), samples, width, float(phase), level)
    result = write_gain_audio(library, destination, plan, ceil(start), width, (contribution,))
    return {"audioRegionId": region_id, "channelId": placement.channel_id, "sourceAssetId": placement.source_asset_id,
            "sourceStartFrame": placement.source_start_frame,
            "renderSourceStartFrame": placement.source_start_frame + source_offset, "timelineStartFrame": ceil(start),
            "timelineEndFrame": ceil(audible_end), "exactTimelineStartFrame": str(start),
            "exactTimelineEndFrame": str(audible_end), "exactRegionEndFrame": str(clip_end),
            "exactSourceCropEndFrame": str(crop_end),
            "sourceInterpolationPhase": str(phase), "gainPlan": plan, "audioResult": result}


def channel_automation_curve(lane, initial, ticks, exact):
    points = lane["points"]
    point_ticks = [point["atTick"] for point in points]
    if lane["interpolation"] == "step":
        values = [initial if (index := bisect_right(point_ticks, tick) - 1) < 0 else points[index]["value"]
                  for tick in ticks[:-1]]
        starts = [ceil(frame) for frame in exact[:-1]]
        return lambda frame: values[bisect_right(starts, frame) - 1]

    segments = []
    for tick, next_tick, start, end in zip(ticks[:-1], ticks[1:], exact[:-1], exact[1:], strict=True):
        index = bisect_right(point_ticks, tick) - 1
        base = initial if index < 0 else points[index]["value"]
        slope = 0.0
        if 0 <= index < len(points) - 1:
            left, right = points[index:index + 2]
            per_tick = (right["value"] - left["value"]) / (right["atTick"] - left["atTick"])
            base += (tick - left["atTick"]) * per_tick
            slope = per_tick * float(Fraction(next_tick - tick) / (end - start))
        whole = ceil(start)
        segments.append((whole, base + float(whole - start) * slope, slope))
    starts = [row[0] for row in segments]

    def curve(frame):
        start, value, slope = segments[bisect_right(starts, frame) - 1]
        return value + (frame - start) * slope

    return curve


def automation_curves(owner, lanes, score, plan, source_ticks, *, report_spans=False):
    if lanes or report_spans:
        first, last = source_ticks
        ticks = sorted({first, last, *(point["atTick"] for lane in lanes.values() for point in lane["points"]
                                     if first < point["atTick"] < last), *(
            change["at"] for change in json.loads(score)["timeline"]["tempoChanges"] if first < change["at"] < last
        )})
        exact = [exact_frame(point) for point in read_core_source_frame_positions(
            score, ticks, plan["sampleRateHz"], LIMITS.max_expanded_bytes, 100000)]

    def curve_for(parameter):
        initial = owner[parameter]
        if parameter in lanes:
            return channel_automation_curve(lanes[parameter], initial, ticks, exact)
        return lambda frame: initial

    def ranges_for(curve, target):
        ranges = []
        frames = [ceil(frame) for frame in exact]
        for start, end in zip(frames[:-1], frames[1:], strict=True):
            if start == end or curve(start) != target:
                continue
            if ranges and ranges[-1][1] == start:
                ranges[-1][1] = end
            else:
                ranges.append([start, end])
        return ranges

    return curve_for, ranges_for


def prepare_channel_levels(production, channel_id, score, plan, source_ticks, *, report_spans=False):
    channel = only([row for row in production["channels"] if row["id"] == channel_id], "selected mixer channel")
    lanes = {lane["target"]["parameter"]: lane for lane in production.get("automation", [])
             if lane["target"]["kind"] == "channel" and lane["target"]["channelId"] == channel_id}
    channels = plan["channels"]
    if channels == 1 and (channel["pan"] or any(point["value"] for point in lanes.get("pan", {}).get("points", []))):
        raise ValueError("Post-fader preview requires centered mono or uses linear balance on stereo channels.")
    curve_for, ranges_for = automation_curves(channel, lanes, score, plan, source_ticks, report_spans=report_spans)
    gain_db, pan, mute = (curve_for(parameter) for parameter in ("gainDb", "pan", "mute"))

    def levels(frame):
        if mute(frame):
            return (0,) * channels
        gain = 10 ** (gain_db(frame) / 20)
        if channels == 1:
            return (gain,)
        balance = min(1, max(-1, pan(frame)))
        return gain * (1 - max(0, balance)), gain * (1 + min(0, balance))

    tap = {"tapPoint": "postFader", "channelGainDb": channel["gainDb"], "channelPan": channel["pan"],
           "channelMute": channel["mute"], "channelAutomationLaneIds": [lane["id"] for lane in lanes.values()]}
    if report_spans:
        tap["mutedTimelineFrameRanges"] = ranges_for(mute, True)
    if not lanes:
        fixed = levels(0)
        return lambda frame: fixed, tap
    return levels, tap


def prepare_send_levels(production, channel_id, send_id, score, plan, source_ticks, *, report_spans=False):
    channel = only([row for row in production["channels"] if row["id"] == channel_id], "selected Audio Track")
    send = only([row for row in channel.get("sends", []) if row["id"] == send_id], "saved Send on the selected Audio Track")
    target = only([row for row in production["channels"] if row["id"] == send["targetChannelId"]
                   and row["kind"] == "bus"], "target Bus for the saved Send")
    channels = plan["channels"]
    if target["audioChannels"] != channels:
        raise ValueError("Send preview requires the source Audio Track and target Bus widths to match.")
    automation = production.get("automation", [])
    if send["preFader"]:
        mute_lanes = {"mute": lane for lane in automation if lane["target"]["kind"] == "channel"
                      and lane["target"]["channelId"] == channel_id and lane["target"]["parameter"] == "mute"}
        curve_for, ranges_for = automation_curves(channel, mute_lanes, score, plan, source_ticks, report_spans=report_spans)
        mute = curve_for("mute")

        def source_levels(frame):
            return (0 if mute(frame) else 1,) * channels

        tap = {"tapPoint": "preFader", "channelMute": channel["mute"],
               "channelAutomationLaneIds": [lane["id"] for lane in mute_lanes.values()]}
        if report_spans:
            tap["mutedTimelineFrameRanges"] = ranges_for(mute, True)
    else:
        source_levels, tap = prepare_channel_levels(production, channel_id, score, plan, source_ticks, report_spans=report_spans)
    lanes = {lane["target"]["parameter"]: lane for lane in automation
             if lane["target"]["kind"] == "send" and lane["target"]["sendId"] == send_id}
    curve_for, ranges_for = automation_curves(send, lanes, score, plan, source_ticks, report_spans=report_spans)
    gain_db, enabled = curve_for("gainDb"), curve_for("enabled")

    def levels(frame):
        if not enabled(frame):
            return (0,) * channels
        gain = 10 ** (gain_db(frame) / 20)
        return tuple(value * gain for value in source_levels(frame))

    if report_spans:
        tap["disabledTimelineFrameRanges"] = ranges_for(enabled, False)
    return levels, tap | {"sendId": send_id, "targetChannelId": target["id"],
                          "directOutputChannelId": channel.get("outputChannelId"), "sendGainDb": send["gainDb"],
                          "sendEnabled": send["enabled"], "sendAutomationLaneIds": [lane["id"] for lane in lanes.values()]}


def prepare_bus_input_levels(production, channel_id, bus_id, score, plan, source_ticks, *, sends=True, direct=False,
                             report_spans=False):
    channel = only([row for row in production["channels"] if row["id"] == channel_id], "selected Audio Track")
    paths = []
    report = {"tapPoint": "busInput", "targetChannelId": bus_id, "directOutputChannelId": channel.get("outputChannelId")}
    if sends:
        paths = [prepare_send_levels(production, channel_id, row["id"], score, plan, source_ticks, report_spans=report_spans)
                 for row in channel.get("sends", []) if row["targetChannelId"] == bus_id]
        if not paths:
            raise ValueError("The selected Audio Track has no saved Sends to the target Bus.")
        report["sends"] = [tap for _, tap in paths]
    if direct:
        if channel.get("outputChannelId") != bus_id:
            raise ValueError("The selected Audio Track has no saved direct output to the target Bus.")
        bus = only([row for row in production["channels"] if row["id"] == bus_id and row["kind"] == "bus"],
                   "target Bus for the saved direct output")
        if bus["audioChannels"] != plan["channels"]:
            raise ValueError("Direct output preview requires matching Audio Track and Bus widths.")
        evaluate, tap = prepare_channel_levels(production, channel_id, score, plan, source_ticks, report_spans=report_spans)
        paths.append((evaluate, tap))
        report["directOutput"] = tap

    def levels(frame):
        gains = [evaluate(frame) for evaluate, _ in paths]
        return tuple(fsum(values) for values in zip(*gains, strict=True))

    return levels, report


def uncovered_frame_ranges(start, end, spans):
    gaps = []
    for left, right in sorted(spans):
        if left > start:
            gaps.append([start, left])
        start = max(start, right)
    if start < end:
        gaps.append([start, end])
    return gaps


def possible_track_sources(track, mixer_path):
    branches = list(track.get("sends", []))
    if "directOutput" in track:
        branches.append(track["directOutput"])
    if not branches:
        branches.append(track)
    downstream_mutes = [span for stage in mixer_path for span in stage.get("mutedTimelineFrameRanges", [])]
    rows = []
    for branch in branches:
        path = [track["channelId"], *(stage["channelId"] for stage in mixer_path)]
        if not mixer_path and "targetChannelId" in track:
            path.append(track["targetChannelId"])
        blocked = [*track["uncoveredTimelineFrameRanges"], *downstream_mutes,
                   *branch.get("mutedTimelineFrameRanges", []), *branch.get("disabledTimelineFrameRanges", [])]
        row = {"channelPath": path, "timelineFrameRanges": uncovered_frame_ranges(
            track["timelineStartFrame"], track["timelineEndFrame"], blocked)}
        if "sendId" in branch:
            row["sendId"] = branch["sendId"]
        rows.append(row)
    return rows


def possible_mixer_sources(report):
    if "clipSpans" in report:
        return possible_track_sources(report, [])
    mixer_paths = {}
    master_path = []
    if "masterChannelId" in report:
        master_id = report["masterChannelId"]
        master_path = [report["masterMixer"] | {"channelId": master_id}]
        mixer_paths[master_id] = master_path
    buses = report.get("buses", [report] if "sources" in report else [])
    for bus in reversed(buses):
        bus_id = bus["targetChannelId"]
        mixer_paths[bus_id] = [bus | {"channelId": bus_id}, *mixer_paths.get(bus.get("outputChannelId"), [])]
    sources = [row for bus in buses for track in bus["sources"]
               for row in possible_track_sources(track, mixer_paths[bus["targetChannelId"]])]
    sources.extend(row for track in report.get("directSources", []) for row in possible_track_sources(track, master_path))
    return sources


def possible_source_union(report):
    start, end = report["timelineStartFrame"], report["timelineEndFrame"]
    spans = [span for source in possible_mixer_sources(report) for span in source["timelineFrameRanges"]]
    return uncovered_frame_ranges(start, end, uncovered_frame_ranges(start, end, spans))


def prepare_audio_track_gain(project, lane_id, channel_id, source_ticks, *, post_fader=False, send_id=None,
                             send_bus_id=None, direct_bus_id=None, max_input_bytes=LIMITS.max_expanded_bytes,
                             native_rate=None, report_spans=False):
    first, last = source_ticks
    production = read_gain_document(project, "productionSession")
    score = project.score.original.copy_bytes()
    device_free = lane_id == "-" and native_rate is not None
    if device_free:
        channel = only([row for row in production["channels"] if row["kind"] == "audioTrack" and row["id"] == channel_id],
                       "device-free Audio Track")
        if channel["deviceIds"] or channel["audioChannels"] not in (1, 2):
            raise ValueError("Native preview requires an empty device chain on a mono or stereo Audio Track.")
        if not 0 <= first < last:
            raise ValueError("Expected a nonnegative, half-open Source Tick interval.")
        bounds = read_core_source_frame_positions(score, source_ticks, native_rate, LIMITS.max_expanded_bytes, 100000)
        timeline_start, timeline_end = (ceil(exact_frame(point)) for point in bounds)
        if timeline_start == timeline_end:
            raise ValueError("The selected interval is shorter than one rounded audio frame.")
        plan = {"sampleRateHz": native_rate, "channels": channel["audioChannels"], "frames": timeline_end - timeline_start}
    else:
        plan = compile_gain_plan(project, lane_id, first, last, audio_channel_id=channel_id)
        bounds = read_core_source_frame_positions(score, source_ticks, plan["sampleRateHz"], LIMITS.max_expanded_bytes, 100000)
        timeline_start, timeline_end = (ceil(exact_frame(point)) for point in bounds)
    rate, channels = plan["sampleRateHz"], plan["channels"]
    if plan["frames"] * channels * 3 > LIMITS.max_expanded_bytes:
        raise ValueError("The requested Audio Track output exceeds the WAV byte limit.")
    channel_levels = None
    tap = {"tapPoint": "preFader"}
    if send_bus_id is not None or direct_bus_id is not None:
        channel_levels, tap = prepare_bus_input_levels(
            production, channel_id, send_bus_id if send_bus_id is not None else direct_bus_id, score, plan, source_ticks,
            sends=send_bus_id is not None, direct=direct_bus_id is not None, report_spans=report_spans)
    elif send_id is not None:
        channel_levels, tap = prepare_send_levels(production, channel_id, send_id, score, plan, source_ticks, report_spans=report_spans)
    elif post_fader:
        channel_levels, tap = prepare_channel_levels(production, channel_id, score, plan, source_ticks, report_spans=report_spans)
    if production.get("audioModel") or any(group["channelId"] == channel_id
                                          for group in production.get("audioTakeGroups", [])):
        raise ValueError("Audio Track preview requires ordinary native regions without Audio Model or Take Groups.")
    regions = {row["id"]: row for row in production.get("audioRegions", [])
               if row["channelId"] == channel_id and row["startTick"] < last
               and row["startTick"] + row["durationTicks"] > first}
    if any(lane["target"].get("audioRegionId") in regions for lane in production.get("automation", [])):
        raise ValueError("Audio Track preview requires saved static clip levels and mutes.")
    region_ids = [identifier for identifier, region in regions.items() if not region["mute"]]
    placements = project.inspect_native_audio_region_placements(region_ids, 100000)
    contributions, rendered_ids = [], []
    clip_spans = {identifier: {"audioRegionId": identifier, "sourceAssetId": region.get("sourceAssetId"),
                               "state": "muted" if region["mute"] else "noSourceFrames"}
                  for identifier, region in regions.items()} if report_spans else {}
    remaining_bytes = max_input_bytes
    for placement in placements:
        if placement.sample_rate_hz != rate:
            raise ValueError("Audio Track preview requires the source sample rate to match its rendering rate.")
        onset = exact_frame(placement.start)
        first_frame = max(timeline_start, ceil(onset))
        end_frame = min(timeline_end, ceil(exact_frame(placement.end)), ceil(onset + placement.source_frame_count))
        if first_frame >= end_frame:
            continue
        region = regions[placement.region_id]
        level = audio_region_level(score, placement, plan | {
            "regionGainDb": region["gainDb"], "regionFadeInTicks": region.get("fadeInTicks", 0),
            "regionFadeOutTicks": region.get("fadeOutTicks", 0),
        })
        asset = project.resolve_resource(placement.document_path, "productionAsset", placement.source_asset_id)
        phase = ceil(onset) - onset
        source_offset = first_frame - ceil(onset)
        samples, width = read_audio_crop(asset, placement, phase, source_offset, end_frame - first_frame,
                                         rate, channels, max_bytes=remaining_bytes)
        remaining_bytes -= len(samples)
        contributions.append((first_frame, end_frame, samples, width, float(phase), level))
        rendered_ids.append(placement.region_id)
        if report_spans:
            source_start = placement.source_start_frame + source_offset
            clip_spans[placement.region_id] |= {
                "state": "included", "timelineFrameRange": [first_frame, end_frame],
                "wavFrameRange": [source_start, source_start + len(samples) // (width * channels)],
                "firstWavFramePosition": str(source_start + phase), "sourceSampleBits": width * 8,
            }
    report = {"channelId": channel_id, "audioRegionIds": rendered_ids, "timelineStartFrame": timeline_start,
              "timelineEndFrame": timeline_end, "nativePlan" if device_free else "gainPlan": plan} | tap
    if report_spans:
        report |= {"clipSpans": list(clip_spans.values()), "uncoveredTimelineFrameRanges": uncovered_frame_ranges(
            timeline_start, timeline_end, [(start, end) for start, end, *_ in contributions])}
    return report, contributions, channel_levels, remaining_bytes


def render_audio_track_gain(archive, lane_id, channel_id, library, destination, source_ticks, *, post_fader=False,
                            send_id=None, send_bus_id=None, native_rate=None, measure_output=False):
    project = open_preview_project(archive)
    report, contributions, levels, _ = prepare_audio_track_gain(
        project, lane_id, channel_id, source_ticks, post_fader=post_fader, send_id=send_id,
        send_bus_id=send_bus_id, native_rate=native_rate, report_spans=destination is None or measure_output)
    result = write_gain_audio(library, destination, track_render_plan(report), report["timelineStartFrame"], 3,
                              contributions, channel_levels=levels,
                              possible_ranges=possible_source_union(report) if measure_output else None)
    return report | (result if destination is None else {"audioResult": result})


def prepare_mixer_gain(project, channel, lane_id, source_ticks, grid):
    plan = compile_gain_plan(project, lane_id, *source_ticks, mixer_target=(channel["kind"], channel["id"]))
    label = channel["kind"].capitalize()
    if channel["deviceIds"] != [plan["deviceId"]]:
        raise ValueError(f"{label} preview requires exactly the selected gain device in its device chain.")
    rate, channels, start, end = grid
    if (plan["sampleRateHz"], plan["channels"], plan["frames"]) != (rate, channels, end - start):
        raise ValueError(f"The saved {label} gain graph must share the Score frame grid of its input routes.")
    return plan


def track_render_plan(report):
    return report["nativePlan"] if "nativePlan" in report else report["gainPlan"]


def audio_track_grid(report):
    plan = track_render_plan(report)
    return plan["sampleRateHz"], plan["channels"], report["timelineStartFrame"], report["timelineEndFrame"]


def prepare_bus_mix(project, bus_id, sources, direct_sources, source_ticks, remaining_bytes, *,
                    post_fader=False, bus_gain_lane=None, upstream_grid=None, native_rate=None, report_spans=False):
    sends = dict(sources)
    direct = dict(direct_sources)
    if (not (sends or direct) and upstream_grid is None) or len(sends) != len(sources) or len(direct) != len(direct_sources):
        raise ValueError("Select each Audio Track once per route with its saved gain lane.")
    if any(sends[channel_id] != direct[channel_id] for channel_id in sends.keys() & direct.keys()):
        raise ValueError("Select the same saved gain lane for both routes from one Audio Track.")
    tracks = []
    for channel_id, lane_id in (sends | direct).items():
        report, contributions, levels, remaining_bytes = prepare_audio_track_gain(
            project, lane_id, channel_id, source_ticks, send_bus_id=bus_id if channel_id in sends else None,
            direct_bus_id=bus_id if channel_id in direct else None, max_input_bytes=remaining_bytes,
            native_rate=native_rate, report_spans=report_spans)
        tracks.append((report, contributions, levels))
    grid = upstream_grid
    for report, _, _ in tracks:
        track_grid = audio_track_grid(report)
        if grid is not None and track_grid != grid:
            raise ValueError("All Audio Track and upstream Bus routes must share the same Score frame grid and channel width.")
        grid = track_grid
    rate, channels, _, _ = grid
    tap = {"tapPoint": "busInput", "targetChannelId": bus_id}
    bus_levels = None
    if post_fader or bus_gain_lane is not None:
        production = read_gain_document(project, "productionSession")
        bus = only([row for row in production["channels"] if row["id"] == bus_id and row["kind"] == "bus"],
                   "selected Bus")
        if bus["audioChannels"] != channels:
            raise ValueError("Bus preview requires the same channel width as its input routes.")
        if bus_gain_lane is not None:
            bus_plan = prepare_mixer_gain(project, bus, bus_gain_lane, source_ticks, grid)
            tap |= {"tapPoint": "busPreFader", "busGainPlan": bus_plan}
        elif bus["deviceIds"]:
            raise ValueError("Select the saved Bus device gain lane with --bus-gain-lane or --master-bus-gain-lane.")
    if post_fader:
        score = project.score.original.copy_bytes()
        bus_levels, mixer = prepare_channel_levels(production, bus_id, score,
                                                   {"sampleRateHz": rate, "channels": channels}, source_ticks,
                                                   report_spans=report_spans)
        tap |= mixer | {"tapPoint": "busOutput", "outputChannelId": bus.get("outputChannelId")}
    tap["sources"] = [report for report, _, _ in tracks]
    return (tap, grid, bus_levels, tracks), remaining_bytes


def open_mix_gain(stack, library, gain_plan, block_frames, rate, channels, *, initialize_only=False):
    if gain_plan is None:
        return None
    from portable_dsp_gain_plan_wav import prepare_gain_plan_stream
    prepare = prepare_gain_plan_stream(library, gain_plan, initialize_only=initialize_only)
    return stack.enter_context(prepare(sample_rate_hz=rate, max_block_frames=block_frames, channels=channels))


def open_bus_streams(stack, library, prepared, block_frames):
    tap, (rate, channels, start, _), _, tracks = prepared
    processor = open_mix_gain(stack, library, tap.get("busGainPlan"), block_frames, rate, channels)
    return open_track_streams(stack, library, tracks, start), processor


def open_track_streams(stack, library, tracks, start):
    return [stack.enter_context(closing(gain_audio_blocks(
        library, track_render_plan(report), start, contributions, levels))) for report, contributions, levels in tracks]


def mix_aligned_blocks(blocks):
    return blocks[0] if len(blocks) == 1 else [fsum(values) for values in zip(*blocks, strict=True)]


def prepare_master_levels(project, buses, grid, source_ticks, master_gain_lane, *, report_spans=False):
    rate, channels, _, _ = grid
    production = read_gain_document(project, "productionSession")
    master = only([row for row in production["channels"] if row["kind"] == "master"], "saved master channel")
    if any(bus[0].get("outputChannelId") != master["id"] for bus in buses):
        raise ValueError("The selected Bus must route directly to the master channel.")
    if master["audioChannels"] != channels:
        raise ValueError("Master preview requires a matching channel width.")
    if master_gain_lane is None and master["deviceIds"]:
        raise ValueError("Select the saved Master device gain lane with --master-gain-lane.")
    levels, mixer = prepare_channel_levels(production, master["id"], project.score.original.copy_bytes(),
                                           {"sampleRateHz": rate, "channels": channels}, source_ticks,
                                           report_spans=report_spans)
    report = {"tapPoint": "masterOutput", "masterChannelId": master["id"], "masterMixer": mixer}
    if master_gain_lane is not None:
        report["masterGainPlan"] = prepare_mixer_gain(project, master, master_gain_lane, source_ticks, grid)
    return levels, report


def write_mixer_outputs(library, destination, buses, grid, master_levels=None, master_report=None, *, master_tracks=(),
                        measure_output=False):
    master_gain_plan = master_report.get("masterGainPlan") if master_report is not None else None
    plans = [report["gainPlan"] for _, _, _, tracks in buses for report, _, _ in tracks if "gainPlan" in report]
    plans.extend(tap["busGainPlan"] for tap, _, _, _ in buses if "busGainPlan" in tap)
    plans.extend(report["gainPlan"] for report, _, _ in master_tracks if "gainPlan" in report)
    if master_gain_plan is not None:
        plans.append(master_gain_plan)
    require_gain_library(library, bool(plans))
    helpers = Path(__file__).resolve().parents[2] / "sdk" / "portable-dsp" / "examples" / "c-api"
    sys.path.insert(0, str(helpers))
    from pcm16_wav import DEFAULT_BLOCK_FRAMES, new_pcm24_wav, write_pcm24_samples

    rate, channels, start, end = grid
    interval = {"timelineStartFrame": start, "timelineEndFrame": end}
    audio = {"sampleRateHz": rate, "channels": channels, "sampleBits": 24, "outputFrames": end - start}
    if destination is None:
        return interval | preflight_audio(library, plans, DEFAULT_BLOCK_FRAMES, audio)
    measurement = None
    if measure_output:
        source_report = interval | (master_report or {}) | {"buses": [bus[0] for bus in buses],
                                                          "directSources": [report for report, _, _ in master_tracks]}
        measurement = PcmOutputMeasurement(channels, start, possible_source_union(source_report))
    observe = measurement.observe if measurement is not None else None
    inspect_staged = measurement.inspect_wav if measurement is not None else None
    with new_pcm24_wav(destination, channels=channels, rate=rate, frames=end - start,
                       inspect_staged=inspect_staged) as output:
        with ExitStack() as stack:
            sessions = [open_bus_streams(stack, library, bus, DEFAULT_BLOCK_FRAMES) for bus in buses]
            direct_streams = open_track_streams(stack, library, master_tracks, start)
            master = open_mix_gain(stack, library, master_gain_plan, DEFAULT_BLOCK_FRAMES, rate, channels)
            for frame in range(start, end, DEFAULT_BLOCK_FRAMES):
                outputs = {}
                for (tap, _, bus_levels, _), (streams, processor) in zip(buses, sessions, strict=True):
                    blocks = [next(stream) for stream in streams]
                    blocks.extend(outputs.pop(child) for child in tap.get("upstreamBusIds", []))
                    mixed = mix_aligned_blocks(blocks)
                    if processor is not None:
                        mixed = array("f", mixed)
                        processor.process(mixed)
                    if bus_levels is not None:
                        mixed = apply_channel_levels(mixed, channels, frame, bus_levels)
                    outputs[tap["targetChannelId"]] = mixed
                master_inputs = list(outputs.values())
                master_inputs.extend(next(stream) for stream in direct_streams)
                mixed = mix_aligned_blocks(master_inputs)
                if master is not None:
                    mixed = array("f", mixed)
                    master.process(mixed)
                if master_levels is not None:
                    mixed = apply_channel_levels(mixed, channels, frame, master_levels)
                write_pcm24_samples(output, mixed, observe=observe)
    if measurement is not None:
        audio |= measurement.output_report()
    return interval | {"audioResult": audio}


def render_multi_source_bus(archive, bus_id, sources, library, destination, source_ticks, *, post_fader=False,
                            bus_gain_lane=None, direct_sources=(), master_output=False, master_gain_lane=None,
                            native_rate=None, measure_output=False):
    project = open_preview_project(archive)
    bus, _ = prepare_bus_mix(project, bus_id, sources, direct_sources, source_ticks, LIMITS.max_expanded_bytes,
                             post_fader=post_fader or master_output, bus_gain_lane=bus_gain_lane, native_rate=native_rate,
                             report_spans=destination is None or measure_output)
    master_levels, master_report = (prepare_master_levels(project, [bus], bus[1], source_ticks, master_gain_lane,
                                                          report_spans=destination is None or measure_output)
                                    if master_output else (None, {}))
    return bus[0] | master_report | write_mixer_outputs(
        library, destination, [bus], bus[1], master_levels, master_report, measure_output=measure_output)


def bus_path_to_master(bus_id, buses, master_id):
    path = []
    seen = set()
    while bus_id != master_id:
        if bus_id in seen:
            raise ValueError("Selected Bus outputs contain a cycle.")
        if bus_id not in buses:
            raise ValueError("Every selected Bus must reach the master through saved Bus outputs.")
        seen.add(bus_id)
        path.append(bus_id)
        bus_id = buses[bus_id].get("outputChannelId")
    return path


def render_master_mix(archive, sources, direct_sources, gain_lanes, library, destination, source_ticks, *,
                      master_gain_lane=None, master_sources=(), native_rate=None, measure_output=False):
    source_buses = {}
    for selections, route in ((sources, "sources"), (direct_sources, "direct_sources")):
        for bus_id, channel_id, lane_id in selections:
            group = source_buses.setdefault(bus_id, {"sources": [], "direct_sources": []})
            group[route].append((channel_id, lane_id))
    project = open_preview_project(archive)
    production = read_gain_document(project, "productionSession")
    master = only([row for row in production["channels"] if row["kind"] == "master"], "saved master channel")
    channels = {channel["id"]: channel for channel in production["channels"] if channel["kind"] == "bus"}
    children = {}
    roots = set()
    for source in source_buses:
        if source not in channels:
            raise ValueError("Expected a saved Bus as the source destination.")
        path = bus_path_to_master(source, channels, master["id"])
        for bus_id in path:
            children.setdefault(bus_id, [])
        roots.add(path[-1])
    for child in children:
        if child not in roots:
            children[channels[child]["outputChannelId"]].append(child)
    order = tuple(TopologicalSorter(children).static_order())
    bus_gains = dict(gain_lanes)
    if len(bus_gains) != len(gain_lanes) or bus_gains.keys() - children.keys():
        raise ValueError("Select at most one gain lane for each included Bus.")
    remaining_bytes = LIMITS.max_expanded_bytes
    buses = {}
    master_tracks = []
    grid = None
    for bus_id in order:
        group = source_buses.get(bus_id, {"sources": (), "direct_sources": ()})
        bus, remaining_bytes = prepare_bus_mix(project, bus_id, **group, source_ticks=source_ticks,
                                               remaining_bytes=remaining_bytes, post_fader=True,
                                               upstream_grid=grid if children[bus_id] else None,
                                               bus_gain_lane=bus_gains.get(bus_id), native_rate=native_rate,
                                               report_spans=destination is None or measure_output)
        if grid is not None and bus[1] != grid:
            raise ValueError("All Buses must share the same Score frame grid and channel width.")
        grid = bus[1]
        if children[bus_id]:
            bus[0]["upstreamBusIds"] = children[bus_id]
        buses[bus_id] = bus
    direct = dict(master_sources)
    if len(direct) != len(master_sources):
        raise ValueError("Select each direct Master Audio Track once.")
    bus_track_lanes = {(channel_id, lane_id) for _, channel_id, lane_id in (*sources, *direct_sources)}
    if any(channel_id in direct and direct[channel_id] != lane_id for channel_id, lane_id in bus_track_lanes):
        raise ValueError("Use the same saved gain lane for a Track's Master and Bus routes.")
    for channel_id, lane_id in direct.items():
        channel = only([row for row in production["channels"] if row["kind"] == "audioTrack" and row["id"] == channel_id],
                       "direct Master Audio Track")
        if channel.get("outputChannelId") != master["id"]:
            raise ValueError("The selected Audio Track must route directly to the master channel.")
        report, contributions, levels, remaining_bytes = prepare_audio_track_gain(
            project, lane_id, channel_id, source_ticks, post_fader=True, max_input_bytes=remaining_bytes,
            native_rate=native_rate, report_spans=destination is None or measure_output)
        track_grid = audio_track_grid(report)
        if grid is not None and track_grid != grid:
            raise ValueError("All Master routes must share the same Score frame grid and channel width.")
        grid = track_grid
        master_tracks.append((report | {"outputChannelId": master["id"]}, contributions, levels))
    master_levels, master_report = prepare_master_levels(project, [buses[bus_id] for bus_id in order if bus_id in roots],
                                                         grid, source_ticks, master_gain_lane, report_spans=destination is None or measure_output)
    prepared = list(buses.values())
    if master_tracks:
        master_report["directSources"] = [report for report, _, _ in master_tracks]
    return master_report | {"buses": [bus[0] for bus in prepared]} | write_mixer_outputs(
        library, destination, prepared, grid, master_levels, master_report,
        master_tracks=master_tracks, measure_output=measure_output)


def inspect_mixer_gain(project, production, dsp, channel):
    if channel["audioChannels"] not in (1, 2):
        return {"mode": "unsupported", "reason": "Expected a mono or stereo mixer channel."}
    devices = channel["deviceIds"]
    if not devices:
        return {"mode": "native" if channel["kind"] == "audioTrack" else "none"}
    try:
        device_id = only(devices, "gain device in the selected preview chain")
        if dsp is None:
            raise ValueError("The project does not have a Portable DSP document.")
        lanes = production.get("automation", [])
        lane = only([row for row in lanes if row["target"].get("deviceId") == device_id], "saved gain automation lane")
        if lane["interpolation"] not in ("step", "linear") or lane["valueType"] != "number":
            raise ValueError("The lane must be normalized numeric step or linear automation of a device parameter.")
        graph, _, _, _ = inspect_gain_effect(project, dsp, lane, lanes)
        if graph["channels"] != channel["audioChannels"]:
            raise ValueError("The saved gain graph must match its mixer channel width.")
    except ValueError as error:
        return {"mode": "unsupported", "reason": str(error)}
    return {"mode": "portableGain", "laneId": lane["id"], "sampleRateHz": graph["sampleRateHz"]}


def list_mixer_routes(archive):
    project = open_preview_project(archive)
    production = read_gain_document(project, "productionSession")
    manifest = json.loads(project.read_member("manifest.json").copy_bytes())
    dsp = read_gain_document(project, "dsp") if any(row["role"] == "dsp" for row in manifest["documents"]) else None
    channels = production["channels"]
    master = only([channel for channel in channels if channel["kind"] == "master"], "saved master channel")
    buses = {channel["id"]: channel for channel in channels if channel["kind"] == "bus"}
    gains = {channel["id"]: inspect_mixer_gain(project, production, dsp, channel) for channel in channels
             if channel["kind"] in ("master", "bus", "audioTrack")}
    master_id = master["id"]
    widths = {channel["id"]: channel["audioChannels"] for channel in channels}
    source_rates = {asset["id"]: asset["sampleRateHz"] for asset in production.get("assets", []) if "sampleRateHz" in asset}
    rates_by_track = {}
    for region in production.get("audioRegions", []):
        asset_id = region.get("sourceAssetId")
        if not region["mute"] and asset_id in source_rates:
            rates_by_track.setdefault(region["channelId"], set()).add(source_rates[asset_id])

    def channel_row(channel):
        identifier = channel["id"]
        return {"channelId": identifier, "channels": widths[identifier], "gain": gains[identifier]}

    tracks = []
    for track in channels:
        if track["kind"] != "audioTrack":
            continue
        track_id = track["id"]
        output_id = track.get("outputChannelId")
        sends = [{field: send[field] for field in ("id", "targetChannelId", "preFader", "enabled")}
                 for send in track.get("sends", [])]
        row = channel_row(track) | {"outputChannelId": output_id, "nativeSampleRatesHz": sorted(rates_by_track.get(track_id, ())),
                                    "sends": sends, "masterRoutes": []}
        tracks.append(row)
        if production.get("audioModel") or any(group["channelId"] == track_id for group in production.get("audioTakeGroups", [])):
            row["sourceReason"] = "Audio Track preview requires ordinary native regions without Audio Model or Take Groups."
            continue
        gain = gains[track_id]
        if gain["mode"] == "unsupported":
            continue
        lane = gain.get("laneId", "-")
        routes = []
        if output_id == master_id:
            routes.append((master_id, ["--master-track-source", track_id, lane]))
        elif output_id in buses:
            routes.append((output_id, ["--master-bus-direct-source", output_id, track_id, lane]))
        routes.extend((bus_id, ["--master-bus-source", bus_id, track_id, lane])
                      for bus_id in dict.fromkeys(send["targetChannelId"] for send in sends) if bus_id in buses)
        for destination, arguments in routes:
            try:
                path = bus_path_to_master(destination, buses, master_id)
            except ValueError:
                continue
            stages = [*path, master_id]
            if any(widths[node] != widths[track_id] or gains[node]["mode"] == "unsupported" for node in stages):
                continue
            rates = {gains[node]["sampleRateHz"] for node in [track_id, *stages] if "sampleRateHz" in gains[node]}
            if len(rates) > 1:
                continue
            mixer_arguments = []
            for node in stages:
                stage_gain = gains[node]
                if stage_gain["mode"] == "portableGain":
                    mixer_arguments.extend(["--master-gain-lane", stage_gain["laneId"]] if node == master_id
                                           else ["--master-bus-gain-lane", node, stage_gain["laneId"]])
            route = {"channelPath": [track_id, *stages], "sourceArguments": arguments, "mixerArguments": mixer_arguments}
            if rates:
                route["requiredSampleRateHz"] = rates.pop()
            row["masterRoutes"].append(route)
    return {"master": channel_row(master), "buses": [channel_row(bus) | {"outputChannelId": bus.get("outputChannelId")}
                                                     for bus in buses.values()], "audioTracks": tracks}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("lane_id", nargs="?", help="Saved gain lane for a single source. Use --bus-source for a Bus mix.")
    parser.add_argument("--track-id", help="Require the saved gain device to belong to this Core track.")
    parser.add_argument("--source-ticks", type=int, nargs=2, metavar=("START", "END"),
                        help="Half-open Source Tick range. With an Audio Region, defaults to the whole clip.")
    parser.add_argument("--native-sample-rate", type=int, metavar="HZ",
                        help="Sample rate for Audio Tracks selected with '-' in place of a gain lane. No resampling.")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--audio-region-id", help="Render the bound native Audio Region's saved crop through the gain lane.")
    mode.add_argument("--audio-track-id", help="Render native clips on this Production Audio Track channel ID.")
    mode.add_argument("--bus-mix-id", help="Sum selected Sends and direct outputs into this Bus.")
    mode.add_argument("--list-mixer-routes", action="store_true", help="List saved mixer routes and candidate master preview arguments as JSON.")
    parser.add_argument("--bus-source", action="append", nargs=2, metavar=("CHANNEL_ID", "LANE_ID"),
                        help="Select a source track and its saved device gain lane. Repeat for a Bus mix.")
    parser.add_argument("--bus-direct-source", action="append", nargs=2, metavar=("CHANNEL_ID", "LANE_ID"),
                        help="Select a track's saved direct output to the Bus and its device gain lane.")
    parser.add_argument("--bus-gain-lane", help="Apply this saved Bus gain device to the aligned Sends before the fader.")
    parser.add_argument("--master-bus-source", action="append", nargs=3, metavar=("BUS_ID", "CHANNEL_ID", "LANE_ID"),
                        help="Include a track's saved Sends to this Bus in the master preview.")
    parser.add_argument("--master-bus-direct-source", action="append", nargs=3, metavar=("BUS_ID", "CHANNEL_ID", "LANE_ID"),
                        help="Include a track's saved direct output to this Bus in the master preview.")
    parser.add_argument("--master-bus-gain-lane", action="append", nargs=2, metavar=("BUS_ID", "LANE_ID"),
                        help="Apply the saved gain device on this Bus before it feeds the master.")
    parser.add_argument("--master-track-source", action="append", nargs=2, metavar=("CHANNEL_ID", "LANE_ID"),
                        help="Include an Audio Track routed directly to the master.")
    parser.add_argument("--master-gain-lane", help="Apply this saved Master gain device after summing Buses and before the master fader.")
    tap = parser.add_mutually_exclusive_group()
    tap.add_argument("--post-fader", action="store_true", help="Apply saved gain, pan and mute after the Audio Track device or Bus sum.")
    tap.add_argument("--master-output", action="store_true", help="Follow the selected Bus to the master and apply both sets of saved mixer controls.")
    tap.add_argument("--send-id", help="Preview one saved Audio Track Send at the input to its target Bus.")
    tap.add_argument("--send-bus-id", help="Sum the selected Audio Track's saved Sends to this Bus input.")
    parser.add_argument("--library", type=Path, help="Installed Portable DSP C shared library, required when a selected path uses a gain device.")
    destination = parser.add_mutually_exclusive_group()
    destination.add_argument("--output-wav", type=Path, help="New WAV for the processed audio.")
    destination.add_argument("--check-mix", action="store_true", help="Prepare the selected Audio Track, Bus or Master preview and report its grid without rendering.")
    parser.add_argument("--measure-output", action="store_true", help="Measure PCM peaks and silent frames while writing a Track, Bus or Master WAV.")
    args = parser.parse_args()
    if args.list_mixer_routes:
        if any(value is not None and value is not False for key, value in vars(args).items()
               if key not in ("project", "list_mixer_routes")):
            parser.error("--list-mixer-routes takes only the project path.")
        try:
            with args.project.open("rb") as source:
                result = list_mixer_routes(source.read(LIMITS.max_archive_bytes + 1))
        except (OSError, ValueError, SdkError) as error:
            parser.exit(1, f"{error}\n")
        print(json.dumps(result, allow_nan=False))
        return
    master_mix = args.master_bus_source or args.master_bus_direct_source or args.master_track_source
    if args.measure_output and (args.output_wav is None or not (args.audio_track_id or args.bus_mix_id or master_mix)):
        parser.error("--measure-output requires an Audio Track, Bus or Master WAV destination")
    if args.check_mix and not (args.audio_track_id or args.bus_mix_id or master_mix):
        parser.error("--check-mix requires an Audio Track, Bus or Master preview")
    output_selected = args.output_wav is not None or args.check_mix
    if args.native_sample_rate is not None and not (args.audio_track_id or args.bus_mix_id or master_mix):
        parser.error("--native-sample-rate requires an Audio Track, Bus or Master preview")
    if master_mix:
        if (not args.master_output or args.bus_mix_id is not None or args.audio_track_id is not None
                or args.audio_region_id is not None or args.bus_source or args.bus_direct_source
                or args.bus_gain_lane is not None or args.lane_id is not None or args.track_id is not None
                or not output_selected or args.source_ticks is None):
            parser.error("Master sources require --master-output, --source-ticks, and --output-wav or --check-mix.")
    elif args.master_bus_gain_lane:
        parser.error("--master-bus-gain-lane requires a master Bus source.")
    elif args.bus_mix_id is not None:
        if (not (args.bus_source or args.bus_direct_source) or args.lane_id is not None or args.track_id is not None
                or not output_selected or args.source_ticks is None):
            parser.error("--bus-mix-id requires a Send or direct source, --source-ticks, and --output-wav or --check-mix.")
    elif args.bus_source or args.bus_direct_source or args.bus_gain_lane is not None or args.lane_id is None:
        parser.error("provide a saved gain lane, or select a Bus and its sources with --bus-mix-id")
    if args.post_fader and args.audio_track_id is None and args.bus_mix_id is None:
        parser.error("--post-fader requires --audio-track-id or --bus-mix-id")
    if args.master_gain_lane is not None and not args.master_output:
        parser.error("--master-gain-lane requires --master-output")
    if args.master_output and args.bus_mix_id is None and not master_mix:
        parser.error("--master-output requires --bus-mix-id or master sources")
    if args.send_id is not None and args.audio_track_id is None:
        parser.error("--send-id requires --audio-track-id")
    if args.send_bus_id is not None and args.audio_track_id is None:
        parser.error("--send-bus-id requires --audio-track-id")
    if args.audio_region_id is not None:
        if args.library is None or args.output_wav is None or args.track_id is not None:
            parser.error("--audio-region-id requires --library and --output-wav and excludes --track-id")
    elif args.audio_track_id is not None:
        if not output_selected or args.source_ticks is None or args.track_id is not None:
            parser.error("--audio-track-id requires --source-ticks and --output-wav or --check-mix and excludes --track-id")
    elif args.bus_mix_id is None and not master_mix and (args.library is not None or args.output_wav is not None):
        parser.error("--library and --output-wav require an audio or Bus rendering mode")
    elif args.source_ticks is None:
        parser.error("supply --source-ticks or --audio-region-id")
    try:
        with args.project.open("rb") as source:
            archive = source.read(LIMITS.max_archive_bytes + 1)
        if master_mix:
            result = render_master_mix(archive, args.master_bus_source or (), args.master_bus_direct_source or (),
                                       args.master_bus_gain_lane or (), args.library, args.output_wav, args.source_ticks,
                                       master_gain_lane=args.master_gain_lane, master_sources=args.master_track_source or (),
                                       native_rate=args.native_sample_rate, measure_output=args.measure_output)
        elif args.audio_region_id is not None:
            result = render_audio_region_gain(archive, args.lane_id, args.audio_region_id, args.library,
                                              args.output_wav, source_ticks=args.source_ticks)
        elif args.audio_track_id is not None:
            result = render_audio_track_gain(archive, args.lane_id, args.audio_track_id, args.library, args.output_wav,
                                             args.source_ticks, post_fader=args.post_fader, send_id=args.send_id,
                                             send_bus_id=args.send_bus_id, native_rate=args.native_sample_rate,
                                             measure_output=args.measure_output)
        elif args.bus_mix_id is not None:
            result = render_multi_source_bus(archive, args.bus_mix_id, args.bus_source or (), args.library,
                                             args.output_wav, args.source_ticks, post_fader=args.post_fader,
                                             bus_gain_lane=args.bus_gain_lane, direct_sources=args.bus_direct_source or (),
                                             master_output=args.master_output, master_gain_lane=args.master_gain_lane,
                                             native_rate=args.native_sample_rate, measure_output=args.measure_output)
        else:
            result = prepare_gain_plan(archive, args.lane_id, *args.source_ticks, track_id=args.track_id)
        if args.check_mix:
            result["preflight"]["sourceTicks"] = args.source_ticks
            result["possibleSources"] = possible_mixer_sources(result)
    except (OSError, ValueError, SdkError, RuntimeError, MemoryError, EOFError, wave.Error) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(result, allow_nan=False))


if __name__ == "__main__":
    main()
