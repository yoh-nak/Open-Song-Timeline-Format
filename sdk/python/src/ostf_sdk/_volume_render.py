"""Print absolute volume automation only for complete, flat audio tracks."""
from bisect import bisect_right


class VolumeCurve:
    def __init__(self, curve, require, path):
        self.parameter = curve.find("Target").attrib["parameter"]
        self.unit = curve.get("unit")
        require(self.unit in ("linear", "decibel"), "unsupported", "VOLUME_UNIT", path)
        points = curve.findall("RealPoint")
        modes = {p.attrib["interpolation"] for p in points}
        self.times = [float(p.attrib["time"]) for p in points]
        self.values = [float(p.attrib["value"]) for p in points]
        require(len(modes) == 1 and self.times[0] == 0, "unsupported", "AUTOMATION_SHAPE", path)
        self.linear = modes.pop() == "linear"
        low, high = (-100, 24) if self.unit == "decibel" else (0, 16)
        require(all(low <= v <= high for v in self.values), "unsupported", "VOLUME_RANGE", path)

    def gain(self, beat):
        i = max(0, bisect_right(self.times, beat) - 1)
        value = self.values[i]
        if self.linear and i+1 < len(self.times):
            portion = (beat-self.times[i]) / (self.times[i+1]-self.times[i])
            value += portion * (self.values[i+1]-value)
        return 10 ** (value / 20) if self.unit == "decibel" else value


def volume_plan(root, edits, require):
    """Bind by parameter ID, never by lane order, track name or media path."""
    targets = {v.get("id"): (track, v) for track in root.findall("Structure/Track")
               for v in track.findall("Channel/Volume") if v.get("id")}
    destinations = {c.get("destination") for c in root.iter("Channel") if c.get("destination")}
    curves = {}
    path = "/options/renderVolumeAutomation"
    for lane in root.iter("Lanes"):
        for curve in lane.findall("Points"):
            key = curve.find("Target").attrib["parameter"]
            if key not in targets:
                continue
            track, volume = targets[key]
            target = track.get("id")
            require(target and track.get("contentType") == "audio" and
                    track.find("Channel").get("role") == "regular" and
                    track.find("Channel").get("id") not in destinations and
                    len(track.findall("Channel/Volume")) == 1,
                    "unsupported", "VOLUME_TRACK", path)
            require(target not in curves, "unsupported", "AUTOMATION_CONFLICT", path)
            curves[target] = (VolumeCurve(curve, require, path), lane, curve, volume)
    require(curves, "unsupported", "NO_VOLUME_CURVE", path)
    selected = {e["clip"] for e in edits if isinstance(e, dict) and type(e.get("clip")) is int}
    indices = {clip: i for i, clip in enumerate(root.iter("Clip"))}
    plan, covered = {}, set()

    def visit(lane, inherited=None):
        track = lane.get("track", inherited)
        for group in lane.findall("Clips"):
            for clip in group:
                # Empty timeline extensions carry no signal.
                if not len(clip) and "reference" not in clip.attrib:
                    continue
                require(track is not None, "unsupported", "MISSING_TRACK", path)
                if track not in curves:
                    continue
                index = indices[clip]
                location = f"project.xml//Clip[{index+1}]"
                require(len(clip) == 1 and clip[0].tag in ("Audio", "Warps"),
                        "unsupported", "VOLUME_TRACK", location)
                require(index in selected, "unsupported", "VOLUME_COVERAGE", location)
                plan[index] = curves[track][0]
                covered.add(track)
        for nested in lane.findall("Lanes"):
            visit(nested, track)

    visit(root.find("Arrangement/Lanes"))
    require(covered == set(curves), "unsupported", "VOLUME_COVERAGE", path)
    # Only mutate the transaction's private tree. One printed gain, no second fader.
    for envelope, lane, curve, volume in curves.values():
        lane.remove(curve)
        volume.set("value", "0" if envelope.unit == "decibel" else "1")
    return plan
