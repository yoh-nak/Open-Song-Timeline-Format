# SPDX-License-Identifier: MIT
"""Draw the comparison fixture's authored note events as a standalone SVG."""

from xml.etree import ElementTree as ET


def element(parent, tag, **attrs):
    return ET.SubElement(parent, tag, {key.replace("_", "-"): str(value) for key, value in attrs.items()})


def text(parent, content, x, y, **attrs):
    element(parent, "text", x=x, y=y, **attrs).text = content


def write_note_timeline(path, program):
    frames, rate = program["frames"], program["sampleRateHz"]
    lanes = {}
    for event in program["events"]:
        lanes.setdefault(event["noteId"], []).append(event)

    plot_x, plot_end = 184, 1008
    row_y, row_height = 104, 50
    bottom = row_y + row_height * len(lanes)
    height = bottom + 58

    def x(frame):
        return round(plot_x + frame * (plot_end - plot_x) / frames, 2)

    svg = ET.Element("svg", {"xmlns": "http://www.w3.org/2000/svg", "viewBox": f"0 0 1040 {height}",
                             "role": "img", "aria-labelledby": "title description"})
    element(svg, "title", id="title").text = "Portable DSP note event timeline"
    element(svg, "desc", id="description").text = (
        "The note program used for the CLAP and C ABI WAV comparison. "
        "Each note has the same horizontal frame scale. Release tails and chokes are shown separately."
    )
    element(svg, "rect", width=1040, height=height, rx=14, fill="#f7f9f8")
    group = element(svg, "g", font_family="system-ui, sans-serif", fill="#172f3a")
    text(group, "Note events", 28, 36, font_size=24, font_weight=700)
    text(group, f"{rate:,} Hz  ·  {frames / rate:g} s", 1008, 35, font_size=15, text_anchor="end")
    text(group, "Frame", 28, 76, font_size=14, font_weight=700)

    for tick in range(5):
        frame = frames * tick // 4
        px = x(frame)
        element(group, "line", x1=px, x2=px, y1=84, y2=bottom, stroke="#c6d2d6")
        anchor = "start" if tick == 0 else "end" if tick == 4 else "middle"
        text(group, f"{frame:,}", px, 76, text_anchor=anchor, font_size=13)

    for index, (note_id, events) in enumerate(lanes.items()):
        start, end = events[0], events[-1]
        if start["kind"] != "note-on" or end["kind"] not in ("note-off", "note-choke"):
            raise ValueError("Expected one completed interval per fixture note")
        y = row_y + index * row_height
        lane = element(group, "g", data_note_id=note_id)
        text(lane, f"Note {note_id}", 28, y + 13, font_size=16, font_weight=700)
        text(lane, f"{start['frequencyHz']:.2f} Hz", 28, y + 32, font_size=13)
        first, last = start["frame"], end["frame"]
        gate = element(lane, "rect", x=x(first), y=y, width=round(x(last) - x(first), 2), height=14, rx=3,
                       fill="#187a74", data_start_frame=first, data_end_frame=last)
        element(gate, "title").text = f"Frames {first:,}–{last:,}, initial gain {start['linearGain']:g}"
        if end["kind"] == "note-off":
            tail = min(last + program["releaseFrames"], frames)
            element(lane, "rect", x=x(last), y=y, width=round(x(tail) - x(last), 2), height=14,
                    fill="#b8dfd5", data_release_start=last, data_release_end=tail)
        else:
            element(lane, "line", x1=x(last), x2=x(last), y1=y - 3, y2=y + 17,
                    stroke="#a74337", stroke_width=3, data_choke_frame=last)

        for event in events[1:-1]:
            frame = event["frame"]
            label = (f"{event['frequencyHz']:.2f} Hz" if event["kind"] == "note-frequency"
                     else f"Gain {event['linearGain']:g}")
            marker = element(lane, "g", data_event=event["kind"], data_frame=frame)
            element(marker, "title").text = f"Frame {frame:,}: {label}"
            element(marker, "circle", cx=x(frame), cy=y + 7, r=5, fill="#663da8", stroke="#fff")
            text(marker, f"{frame:,}  ·  {label}", x(frame), y + 33, font_size=13, text_anchor="middle")

    legend_y = bottom + 31
    for px, label, color in ((28, "Held", "#187a74"), (131, "Release", "#b8dfd5"), (258, "Choke", "#a74337")):
        element(group, "rect", x=px, y=legend_y - 11, width=16, height=11, rx=2, fill=color)
        text(group, label, px + 23, legend_y, font_size=13)
    ET.indent(svg)
    with path.open("xb") as destination:
        ET.ElementTree(svg).write(destination, encoding="utf-8", xml_declaration=True)
