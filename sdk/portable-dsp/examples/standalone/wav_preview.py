# SPDX-License-Identifier: MIT
"""Draw or compare window peaks from Portable DSP WAV inspections."""

import argparse
from dataclasses import dataclass
import json
from pathlib import Path
from xml.etree import ElementTree as ET


PLOT_X = 72
PLOT_WIDTH = 500
ROW_HEIGHT = 94
PEAK_HEIGHT = 56
PEAK_COMPARISON_VERSION = 1


def integer_field(record, name, minimum):
    value = record.get(name)
    if type(value) is not int or not minimum <= value <= 2**32 - 1:
        raise ValueError(f"Expected a valid integer for {name}.")
    return value


def check_windows(report, channels, start, frames, width):
    windows = report.get("windows")
    if not isinstance(windows, list) or len(windows) != (frames + width - 1) // width or len(windows) > 4096:
        raise ValueError("The number of peak windows does not match the measured range.")
    for index, window in enumerate(windows):
        first = start + index * width
        if (not isinstance(window, dict) or integer_field(window, "startFrame", 0) != first
                or integer_field(window, "frames", 1) != min(width, start + frames - first)):
            raise ValueError("A peak window does not match the measured frame range.")
        peaks = window.get("peakLinear")
        if (not isinstance(peaks, list) or len(peaks) != channels
                or any(type(peak) not in (int, float) or not 0 <= peak <= 1 for peak in peaks)):
            raise ValueError("Expected one linear peak from 0 to 1 per channel.")
    return windows


def svg_element(parent, tag, **attributes):
    return ET.SubElement(parent, tag, {key.replace("_", "-"): str(value) for key, value in attributes.items()})


def frame_position(frame, start, frames):
    return PLOT_X + (frame - start) * PLOT_WIDTH / frames


@dataclass(frozen=True)
class PreviewTimeline:
    rate: int
    channels: int
    start: int
    frames: int
    frames_per_window: int


def read_preview(report):
    if (not isinstance(report, dict) or report.get("operation") != "inspect"
            or integer_field(report, "resultVersion", 1) != 1):
        raise ValueError("Expected a version 1 Portable DSP WAV inspection result.")
    sample_bits(report)
    channels = integer_field(report, "channels", 1)
    if channels not in (1, 2):
        raise ValueError("Expected mono or stereo peak windows.")
    frames = integer_field(report, "frames", 0)
    rate = integer_field(report, "sampleRateHz", 1)
    start = integer_field(report, "startFrame", 0) if "startFrame" in report else 0
    if ("startFrame" in report or "sourceFrames" in report) and (
            "startFrame" not in report or start + frames > integer_field(report, "sourceFrames", 0)):
        raise ValueError("The measured range exceeds the source frame count.")
    width = integer_field(report, "framesPerWindow", 1)
    return PreviewTimeline(rate, channels, start, frames, width), check_windows(report, channels, start, frames, width)


def read_aligned_previews(report, comparison):
    timeline, original = read_preview(report)
    processed_timeline, processed = read_preview(comparison)
    if timeline != processed_timeline:
        raise ValueError("Comparison requires matching sample rates, channels, frame ranges and window sizes.")
    return timeline, original, processed


def sample_bits(report):
    bits = report.get("sampleBits", 16)
    if type(bits) is not int or bits not in (16, 24):
        raise ValueError("Expected a PCM16 or PCM24 inspection.")
    if "sourceContainerBits" in report:
        container = report["sourceContainerBits"]
        if type(container) is not int or container != 32 or bits != 24:
            raise ValueError("Expected 24 valid bits for a 32-bit PCM container.")
    return bits


def read_rms(report, channels):
    levels = report.get("levels")
    if not isinstance(levels, list) or len(levels) != channels:
        raise ValueError("RMS comparison requires one RMS level per channel in both inspections.")
    rms = []
    for level in levels:
        value = level.get("rmsLinear") if isinstance(level, dict) else None
        if type(value) not in (int, float) or not 0 <= value <= 1:
            raise ValueError("Expected a linear RMS level from 0 to 1 per channel.")
        rms.append(value)
    return rms


def window_levels(window, channels, field, minimum, maximum):
    values = window.get(field)
    if (not isinstance(values, list) or len(values) != channels
            or any(type(level) not in (int, float) or not minimum <= level <= maximum for level in values)):
        label = "RMS" if field == "rmsLinear" else "DC offset"
        raise ValueError(f"Expected one linear {label} value from {minimum} to {maximum} per channel in each comparison window.")
    return values


def rms_difference(before, after):
    return {
        "beforeRmsLinear": before,
        "afterRmsLinear": after,
        "rmsDeltaLinear": [current - prior for prior, current in zip(before, after)],
    }


def crest_factors(values, peaks, channels):
    if (not isinstance(values, list) or len(values) != channels
            or not isinstance(peaks, list) or len(peaks) != channels):
        raise ValueError("Expected one crest factor and peak per channel.")
    for value, peak in zip(values, peaks):
        if (type(peak) not in (int, float) or not 0 <= peak <= 1
                or (peak == 0 and value is not None)
                or (peak > 0 and (type(value) not in (int, float) or not 1 <= value < float("inf")))):
            raise ValueError("Expected a finite crest factor of at least 1 for a nonzero peak and null for silence.")
    return values


def range_crest_factors(report, channels):
    levels = report.get("levels")
    if (not isinstance(levels, list) or len(levels) != channels
            or any(not isinstance(level, dict) or "crestFactorLinear" not in level for level in levels)):
        raise ValueError("Crest factor comparison requires one crest factor per channel in both inspections.")
    return crest_factors([level["crestFactorLinear"] for level in levels],
                         [level.get("peakLinear") for level in levels], channels)


def crest_factor_difference(before, after):
    return {
        "beforeCrestFactorLinear": before,
        "afterCrestFactorLinear": after,
        "crestFactorDeltaLinear": [current - prior if prior is not None and current is not None else None
                                   for prior, current in zip(before, after)],
    }


PCM16_LIMIT_FIELDS = ("negativeSamples", "positiveSamples")


def window_pcm16_limits(window, channels):
    counts = window.get("pcm16Limits")
    if not isinstance(counts, list) or len(counts) != channels:
        raise ValueError("Expected one PCM16 limit count object per channel in each comparison window.")
    for channel in counts:
        if (not isinstance(channel, dict) or channel.keys() != set(PCM16_LIMIT_FIELDS)
                or any(type(count) is not int or count < 0 for count in channel.values())
                or sum(channel.values()) > window["frames"]):
            raise ValueError("Expected nonnegative PCM16 limit counts totaling at most the number of frames.")
    return counts


def window_peak_frames(window, channels):
    frames = window.get("peakFrames")
    if not isinstance(frames, list) or len(frames) != channels:
        raise ValueError("Expected one peak frame per channel in each comparison window.")
    start = window["startFrame"]
    end = start + window["frames"]
    for frame, peak in zip(frames, window["peakLinear"]):
        if peak == 0 and frame is None:
            continue
        if peak == 0 or type(frame) is not int or not start <= frame < end:
            raise ValueError("Expected an in-window peak frame for a nonzero peak and null for silence.")
    return frames


def window_stereo_similarity(window):
    value = window.get("stereoSimilarity")
    peaks = window["peakLinear"]
    if len(peaks) == 1 or 0 in peaks:
        if "stereoSimilarity" in window and value is None:
            return None
    elif type(value) in (int, float) and -1 <= value <= 1:
        return value
    raise ValueError("Expected stereo similarity from -1 to 1, or null when a channel is missing or silent.")


MID_SIDE_FIELDS = ("midLinear", "sideLinear")


def window_mid_side_levels(window, channels, field, label):
    value = window.get(field)
    if channels == 1:
        if field in window and value is None:
            return None
    elif (isinstance(value, dict) and value.keys() == set(MID_SIDE_FIELDS)
          and all(type(level) in (int, float) and 0 <= level <= 1 for level in value.values())):
        return value
    raise ValueError(f"Expected linear Mid/Side {label} from 0 to 1 for stereo, or null for mono.")


def compare_peaks(report, comparison, *, include_rms=False, include_window_rms=False,
                  include_crest_factor=False, include_window_crest_factor=False,
                  include_window_dc_offset=False, include_window_pcm16_limits=False,
                  include_window_peak_frames=False, include_stereo_window_similarity=False,
                  include_mid_side_window_rms=False, include_mid_side_window_peaks=False):
    timeline, original, processed = read_aligned_previews(report, comparison)
    before_bits, after_bits = sample_bits(report), sample_bits(comparison)
    before_dc_max = 1 - 1 / (2 ** (before_bits - 1))
    after_dc_max = 1 - 1 / (2 ** (after_bits - 1))
    windows = []
    for before_window, after_window in zip(original, processed):
        before = before_window["peakLinear"]
        after = after_window["peakLinear"]
        window = {
            "startFrame": before_window["startFrame"],
            "frames": before_window["frames"],
            "beforePeakLinear": before,
            "afterPeakLinear": after,
            "peakDeltaLinear": [current - prior for prior, current in zip(before, after)],
        }
        if include_window_rms:
            window.update(rms_difference(window_levels(before_window, timeline.channels, "rmsLinear", 0, 1),
                                         window_levels(after_window, timeline.channels, "rmsLinear", 0, 1)))
        if include_window_crest_factor:
            window.update(crest_factor_difference(
                crest_factors(before_window.get("crestFactorLinear"), before, timeline.channels),
                crest_factors(after_window.get("crestFactorLinear"), after, timeline.channels),
            ))
        if include_window_dc_offset:
            before_dc = window_levels(before_window, timeline.channels, "dcOffsetLinear", -1, before_dc_max)
            after_dc = window_levels(after_window, timeline.channels, "dcOffsetLinear", -1, after_dc_max)
            window.update({
                "beforeDcOffsetLinear": before_dc,
                "afterDcOffsetLinear": after_dc,
                "dcOffsetDeltaLinear": [current - prior for prior, current in zip(before_dc, after_dc)],
            })
        if include_window_pcm16_limits:
            before_limits = window_pcm16_limits(before_window, timeline.channels)
            after_limits = window_pcm16_limits(after_window, timeline.channels)
            window.update({
                "beforePcm16Limits": before_limits,
                "afterPcm16Limits": after_limits,
                "pcm16LimitsDelta": [
                    {key: current[key] - prior[key] for key in PCM16_LIMIT_FIELDS}
                    for prior, current in zip(before_limits, after_limits)
                ],
            })
        if include_window_peak_frames:
            before_frames = window_peak_frames(before_window, timeline.channels)
            after_frames = window_peak_frames(after_window, timeline.channels)
            window.update({
                "beforePeakFrames": before_frames,
                "afterPeakFrames": after_frames,
                "peakFrameDelta": [
                    current - prior if prior is not None and current is not None else None
                    for prior, current in zip(before_frames, after_frames)
                ],
            })
        if include_stereo_window_similarity:
            before_similarity = window_stereo_similarity(before_window)
            after_similarity = window_stereo_similarity(after_window)
            window.update({
                "beforeStereoSimilarity": before_similarity,
                "afterStereoSimilarity": after_similarity,
                "stereoSimilarityDelta": (
                    after_similarity - before_similarity
                    if before_similarity is not None and after_similarity is not None else None
                ),
            })
        for enabled, field, suffix, label in (
            (include_mid_side_window_rms, "midSideRms", "MidSideRms", "RMS"),
            (include_mid_side_window_peaks, "midSidePeak", "MidSidePeak", "peak"),
        ):
            if not enabled:
                continue
            before_mid_side = window_mid_side_levels(before_window, timeline.channels, field, label)
            after_mid_side = window_mid_side_levels(after_window, timeline.channels, field, label)
            window.update({
                f"before{suffix}": before_mid_side,
                f"after{suffix}": after_mid_side,
                f"{field}Delta": (
                    {key: after_mid_side[key] - before_mid_side[key] for key in MID_SIDE_FIELDS}
                    if timeline.channels == 2 else None
                ),
            })
        windows.append(window)
    result = {
        "operation": "comparePeaks",
        "resultVersion": PEAK_COMPARISON_VERSION,
        "sampleRateHz": timeline.rate,
        "channels": timeline.channels,
        "startFrame": timeline.start,
        "frames": timeline.frames,
        "framesPerWindow": timeline.frames_per_window,
        "windows": windows,
    }
    if 24 in (before_bits, after_bits):
        result.update(beforeSampleBits=before_bits, afterSampleBits=after_bits)
        for field, inspected in (("beforeSourceContainerBits", report), ("afterSourceContainerBits", comparison)):
            if "sourceContainerBits" in inspected:
                result[field] = inspected["sourceContainerBits"]
    if include_rms:
        before_rms = read_rms(report, timeline.channels)
        after_rms = read_rms(comparison, timeline.channels)
        result.update(rms_difference(before_rms, after_rms))
    if include_crest_factor:
        result.update(crest_factor_difference(range_crest_factors(report, timeline.channels),
                                             range_crest_factors(comparison, timeline.channels)))
    return result


def draw_channels(svg, labels, timeline, windows, offset=0, series=None, *, plot_rms=False):
    colors = ("#176b68", "#355799")
    for channel in range(timeline.channels):
        baseline = 96 + channel * ROW_HEIGHT + offset
        svg_element(labels, "text", x=20, y=baseline - 26).text = f"CH {channel + 1}"
        svg_element(labels, "text", x=PLOT_X - 10, y=baseline + 4, text_anchor="end").text = "0"
        svg_element(labels, "text", x=PLOT_X - 10, y=baseline - PEAK_HEIGHT + 4, text_anchor="end").text = "1"
        for y in (baseline, baseline - PEAK_HEIGHT):
            svg_element(svg, "line", x1=PLOT_X, y1=y, x2=PLOT_X + PLOT_WIDTH, y2=y, stroke="#c5d4de")
        marks = svg_element(svg, "g", fill=colors[channel], data_channel=channel + 1)
        if plot_rms:
            marks.set("fill-opacity", "0.35")
        if series:
            marks.set("data-series", series)
        for window in windows:
            first = window["startFrame"]
            last = first + window["frames"]
            x = frame_position(first, timeline.start, timeline.frames)
            width = frame_position(last, timeline.start, timeline.frames) - x
            peak_height = window["peakLinear"][channel] * PEAK_HEIGHT
            svg_element(marks, "rect", x=x, y=baseline - peak_height, width=width, height=peak_height,
                        data_start_frame=first, data_frames=window["frames"])
            if plot_rms:
                rms = window_levels(window, timeline.channels, "rmsLinear", 0, 1)[channel]
                y = baseline - rms * PEAK_HEIGHT
                svg_element(marks, "line", x1=x, y1=y, x2=x + width, y2=y, stroke=colors[channel],
                            stroke_width=2, data_measure="rms", data_start_frame=first)
        if len(windows) <= 12:
            for window in windows[1:]:
                x = frame_position(window["startFrame"], timeline.start, timeline.frames)
                svg_element(svg, "line", x1=x, y1=baseline - PEAK_HEIGHT, x2=x, y2=baseline,
                            stroke="#647e8d", stroke_dasharray="3 3")


def draw_markers(svg, timeline, markers, offset, series):
    if not isinstance(markers, list) or len(markers) > 4096:
        raise ValueError("Expected up to 4096 frame markers.")
    group = svg_element(svg, "g", data_markers=series or "single", fill="#964727",
                        font_family="sans-serif", font_size=11)
    previous_frame = timeline.start
    previous_label_end = PLOT_X - 8
    bottom = 96 + (timeline.channels - 1) * ROW_HEIGHT + offset
    for marker in markers:
        if not isinstance(marker, dict):
            raise ValueError("Expected a frame and label for each plot marker.")
        frame = integer_field(marker, "frame", timeline.start)
        label = marker.get("label")
        if frame < previous_frame or frame > timeline.start + timeline.frames:
            raise ValueError("Plot markers must be ordered within the measured frame range.")
        if not isinstance(label, str) or not 1 <= len(label) <= 48 or not label.isprintable():
            raise ValueError("Expected a printable plot marker label of 1 to 48 characters.")
        previous_frame = frame
        x = frame_position(frame, timeline.start, timeline.frames) if timeline.frames else PLOT_X
        line = svg_element(group, "line", x1=x, y1=40 + offset, x2=x, y2=bottom + 4,
                           stroke="#a84f32", stroke_dasharray="4 3", data_frame=frame)
        svg_element(line, "title").text = f"{label} · frame {frame:,}"
        label_width = len(label) * 7
        plot_end = PLOT_X + PLOT_WIDTH
        label_left = min(max(x - label_width / 2, PLOT_X), plot_end - label_width)
        label_left = max(label_left, previous_label_end + 8)
        if label_left + label_width <= plot_end and label_left <= x + 16:
            svg_element(group, "text", x=label_left, y=bottom + 17).text = label
            previous_label_end = label_left + label_width


def draw_preview(report, *, comparison=None, plot_rms=False, markers=None, compared_markers=None):
    if comparison is None:
        timeline, original = read_preview(report)
        panels = [(None, original, markers)]
        spacing = 0
    else:
        timeline, original, processed = read_aligned_previews(report, comparison)
        panels = [("before", original, markers), ("after", processed, compared_markers)]
        spacing = 30
    if markers is not None or compared_markers is not None:
        spacing += 20
    panel_height = timeline.channels * ROW_HEIGHT + spacing
    height = 64 + len(panels) * panel_height
    svg = ET.Element("svg", {
        "xmlns": "http://www.w3.org/2000/svg", "viewBox": f"0 0 594 {height}",
        "width": "594", "height": str(height), "role": "img", "aria-labelledby": "title",
    })
    before_bits = sample_bits(report)
    encoding = f"PCM{before_bits}" if comparison is None or before_bits == sample_bits(comparison) else "PCM16 / PCM24"
    plot_type = "envelope" if comparison is None else "comparison"
    measures = "peak and RMS" if plot_rms else "peak"
    svg_element(svg, "title", id="title").text = f"{encoding} WAV {measures} {plot_type}"
    svg_element(svg, "rect", width=594, height=height, rx=12, fill="#f8fafc")
    labels = svg_element(svg, "g", fill="#183449", font_family="sans-serif", font_size=12)
    svg_element(labels, "text", x=PLOT_X, y=25, font_size=14).text = (
        f"{timeline.rate:,} Hz · {timeline.frames:,} frames"
    )
    if plot_rms:
        svg_element(labels, "text", x=PLOT_X + PLOT_WIDTH, y=25, text_anchor="end").text = "Bars: peak · Lines: RMS"
    for index, (series, windows, panel_markers) in enumerate(panels):
        offset = 0
        if series:
            offset = 30 + index * panel_height
            svg_element(labels, "text", x=PLOT_X, y=25 + offset, font_weight="bold").text = series.capitalize()
        draw_channels(svg, labels, timeline, windows, offset, series, plot_rms=plot_rms)
        if panel_markers is not None:
            draw_markers(svg, timeline, panel_markers, offset, series)

    axis_y = height - 22
    svg_element(labels, "text", x=PLOT_X, y=axis_y).text = f"Frame {timeline.start:,}"
    if timeline.frames:
        svg_element(labels, "text", x=PLOT_X + PLOT_WIDTH, y=axis_y, text_anchor="end").text = (
            f"{timeline.start + timeline.frames:,}"
        )
    ET.indent(svg)
    return ET.tostring(svg, encoding="unicode") + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inspection", type=Path, help="JSON result with window peaks")
    parser.add_argument("output", type=Path, help="New SVG or JSON file to create")
    parser.add_argument("--compare", type=Path, help="JSON inspection result for the processed WAV")
    parser.add_argument("--format", choices=("svg", "json"), default="svg",
                        help="Output format. JSON requires the comparison input.")
    parser.add_argument("--plot-rms", action="store_true", help="Show window RMS lines over the SVG peak bars.")
    parser.add_argument("--markers", type=Path, help="JSON array of frame and label pairs for the first SVG panel.")
    parser.add_argument("--compare-markers", type=Path, help="JSON array of frame and label pairs for the second SVG panel.")
    parser.add_argument("--include-rms", action="store_true", help="Include range RMS differences in the JSON output")
    parser.add_argument("--include-window-rms", action="store_true", help="Include per-window RMS differences in JSON")
    parser.add_argument("--include-crest-factor", action="store_true", help="Include range crest factor differences in JSON")
    parser.add_argument("--include-window-crest-factor", action="store_true", help="Include per-window crest factor differences in JSON")
    parser.add_argument("--include-window-dc-offset", action="store_true", help="Include per-window DC offset differences in JSON")
    parser.add_argument("--include-window-pcm16-limits", action="store_true", help="Include per-window PCM16 limit count differences in JSON")
    parser.add_argument("--include-window-peak-frames", action="store_true", help="Include per-window peak positions and differences in JSON")
    parser.add_argument("--include-stereo-window-similarity", action="store_true", help="Include per-window stereo similarity differences in JSON")
    parser.add_argument("--include-mid-side-window-rms", action="store_true", help="Include per-window Mid/Side RMS differences in JSON")
    parser.add_argument("--include-mid-side-window-peaks", action="store_true", help="Include per-window Mid/Side peak differences in JSON")
    args = parser.parse_args()
    if args.format == "json" and not args.compare:
        parser.error("--format json requires --compare")
    if args.plot_rms and args.format != "svg":
        parser.error("--plot-rms requires SVG output")
    if (args.markers or args.compare_markers) and args.format != "svg":
        parser.error("Plot markers require SVG output")
    if args.compare_markers and not args.compare:
        parser.error("--compare-markers requires --compare")
    if args.include_rms and args.format != "json":
        parser.error("--include-rms requires --format json")
    if args.include_window_rms and args.format != "json":
        parser.error("--include-window-rms requires --format json")
    if (args.include_crest_factor or args.include_window_crest_factor) and args.format != "json":
        parser.error("Crest factor comparison requires --format json")
    if args.include_window_dc_offset and args.format != "json":
        parser.error("--include-window-dc-offset requires --format json")
    if args.include_window_pcm16_limits and args.format != "json":
        parser.error("--include-window-pcm16-limits requires --format json")
    if args.include_window_peak_frames and args.format != "json":
        parser.error("--include-window-peak-frames requires --format json")
    if args.include_stereo_window_similarity and args.format != "json":
        parser.error("--include-stereo-window-similarity requires --format json")
    if args.include_mid_side_window_rms and args.format != "json":
        parser.error("--include-mid-side-window-rms requires --format json")
    if args.include_mid_side_window_peaks and args.format != "json":
        parser.error("--include-mid-side-window-peaks requires --format json")
    try:
        original = json.loads(args.inspection.read_text(encoding="utf-8-sig"))
        comparison = json.loads(args.compare.read_text(encoding="utf-8-sig")) if args.compare else None
        if args.compare and comparison is None:
            raise ValueError("Expected a version 1 Portable DSP WAV inspection result for the comparison.")
        if args.format == "json":
            compared = compare_peaks(original, comparison, include_rms=args.include_rms,
                                     include_window_rms=args.include_window_rms,
                                     include_crest_factor=args.include_crest_factor,
                                     include_window_crest_factor=args.include_window_crest_factor,
                                     include_window_dc_offset=args.include_window_dc_offset,
                                     include_window_pcm16_limits=args.include_window_pcm16_limits,
                                     include_window_peak_frames=args.include_window_peak_frames,
                                     include_stereo_window_similarity=args.include_stereo_window_similarity,
                                     include_mid_side_window_rms=args.include_mid_side_window_rms,
                                     include_mid_side_window_peaks=args.include_mid_side_window_peaks)
            result = json.dumps(compared, indent=2, allow_nan=False) + "\n"
        else:
            markers = json.loads(args.markers.read_text(encoding="utf-8-sig")) if args.markers else None
            compared_markers = json.loads(args.compare_markers.read_text(encoding="utf-8-sig")) if args.compare_markers else None
            if (args.markers and markers is None) or (args.compare_markers and compared_markers is None):
                raise ValueError("Expected a JSON array of plot markers.")
            result = draw_preview(original, comparison=comparison, plot_rms=args.plot_rms,
                                  markers=markers, compared_markers=compared_markers)
        with args.output.open("x", encoding="utf-8", newline="\n") as output:
            output.write(result)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
