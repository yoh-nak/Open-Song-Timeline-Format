# SPDX-License-Identifier: MIT
"""Draw the window peaks from a Portable DSP WAV inspection as a static SVG."""

import argparse
import json
from pathlib import Path
from xml.etree import ElementTree as ET


PLOT_X = 72
PLOT_WIDTH = 500
ROW_HEIGHT = 94
PEAK_HEIGHT = 56


def integer_field(record, name, minimum):
    value = record.get(name)
    if type(value) is not int or not minimum <= value <= 2**32 - 1:
        raise ValueError(f"Expected a valid integer for {name}.")
    return value


def check_windows(report, channels, start, frames):
    width = integer_field(report, "framesPerWindow", 1)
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


def draw_preview(report):
    if (not isinstance(report, dict) or report.get("operation") != "inspect"
            or integer_field(report, "resultVersion", 1) != 1):
        raise ValueError("Expected a version 1 Portable DSP WAV inspection result.")
    channels = integer_field(report, "channels", 1)
    if channels not in (1, 2):
        raise ValueError("Expected mono or stereo peak windows.")
    frames = integer_field(report, "frames", 0)
    rate = integer_field(report, "sampleRateHz", 1)
    start = integer_field(report, "startFrame", 0) if "startFrame" in report else 0
    if ("startFrame" in report or "sourceFrames" in report) and (
            "startFrame" not in report or start + frames > integer_field(report, "sourceFrames", 0)):
        raise ValueError("The measured range exceeds the source frame count.")
    windows = check_windows(report, channels, start, frames)

    height = 64 + channels * ROW_HEIGHT
    svg = ET.Element("svg", {
        "xmlns": "http://www.w3.org/2000/svg", "viewBox": f"0 0 594 {height}",
        "width": "594", "height": str(height), "role": "img", "aria-labelledby": "title",
    })
    svg_element(svg, "title", id="title").text = "PCM16 WAV peak envelope"
    svg_element(svg, "rect", width=594, height=height, rx=12, fill="#f8fafc")
    labels = svg_element(svg, "g", fill="#183449", font_family="sans-serif", font_size=12)
    svg_element(labels, "text", x=PLOT_X, y=25, font_size=14).text = f"{rate:,} Hz · {frames:,} frames"
    colors = ("#176b68", "#355799")
    for channel in range(channels):
        baseline = 96 + channel * ROW_HEIGHT
        svg_element(labels, "text", x=20, y=baseline - 26).text = f"CH {channel + 1}"
        svg_element(labels, "text", x=PLOT_X - 10, y=baseline + 4, text_anchor="end").text = "0"
        svg_element(labels, "text", x=PLOT_X - 10, y=baseline - PEAK_HEIGHT + 4, text_anchor="end").text = "1"
        for y in (baseline, baseline - PEAK_HEIGHT):
            svg_element(svg, "line", x1=PLOT_X, y1=y, x2=PLOT_X + PLOT_WIDTH, y2=y, stroke="#c5d4de")
        marks = svg_element(svg, "g", fill=colors[channel], data_channel=channel + 1)
        for window in windows:
            first = window["startFrame"]
            last = first + window["frames"]
            x = frame_position(first, start, frames)
            width = frame_position(last, start, frames) - x
            peak_height = window["peakLinear"][channel] * PEAK_HEIGHT
            svg_element(marks, "rect", x=x, y=baseline - peak_height, width=width, height=peak_height,
                        data_start_frame=first, data_frames=window["frames"])
        if len(windows) <= 12:
            for window in windows[1:]:
                x = frame_position(window["startFrame"], start, frames)
                svg_element(svg, "line", x1=x, y1=baseline - PEAK_HEIGHT, x2=x, y2=baseline,
                            stroke="#647e8d", stroke_dasharray="3 3")

    axis_y = height - 22
    svg_element(labels, "text", x=PLOT_X, y=axis_y).text = f"Frame {start:,}"
    if frames:
        svg_element(labels, "text", x=PLOT_X + PLOT_WIDTH, y=axis_y, text_anchor="end").text = f"{start + frames:,}"
    ET.indent(svg)
    return ET.tostring(svg, encoding="unicode") + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inspection", type=Path, help="JSON result with window peaks")
    parser.add_argument("output", type=Path, help="New SVG file to create")
    args = parser.parse_args()
    try:
        with args.inspection.open(encoding="utf-8-sig") as source:
            svg = draw_preview(json.load(source))
        with args.output.open("x", encoding="utf-8", newline="\n") as output:
            output.write(svg)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
