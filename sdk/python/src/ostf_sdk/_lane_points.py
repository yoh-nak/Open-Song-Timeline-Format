"""Project bounded, beat-based clip pan envelopes onto arrangement tracks."""
from bisect import bisect_right
from fractions import Fraction
from xml.etree import ElementTree as ET


class LanePoints:
    def __init__(self, root, require, charge):
        self.require = require
        self.charge = charge
        self.targets = {pan.get("id"): (track.get("id"), pan)
                        for track in root.findall("Structure/Track")
                        for pan in track.findall("Channel/Pan") if pan.get("id")}
        self.outer = set()
        self.sources = {}
        self.windows = {}
        self.disabled = 0

    def collect(self, curve, window, path):
        target = curve.find("Target").attrib["parameter"]
        if window is None:
            self.outer.add(target)
            return
        self.charge(path)
        if target not in self.targets:
            self.require(False, "unsupported", "AUTOMATION_TARGET", path)
        track, pan = self.targets[target]
        self.require(track and pan.get("unit") == "normalized" and pan.get("value") is not None,
                     "unsupported", "AUTOMATION_BASE", path)
        start, offset, length, enabled = window
        if not enabled:
            self.disabled += 1
            return
        if curve not in self.sources:
            times, values, modes = [], [], set()
            for point in curve.findall("RealPoint"):
                self.charge(path)
                times.append(Fraction(point.attrib["time"]))
                values.append(Fraction(point.attrib["value"]))
                modes.add(point.attrib["interpolation"])
            self.require(len(modes) == 1 and times[0] == 0,
                         "unsupported", "AUTOMATION_SHAPE", path)
            self.sources[curve] = times, values, modes.pop()
        times, values, mode = self.sources[curve]

        def at(time):
            i = bisect_right(times, time) - 1
            if mode == "hold" or i+1 == len(times):
                return values[i]
            ratio = (time-times[i]) / (times[i+1]-times[i])
            return values[i] + ratio * (values[i+1]-values[i])

        # Half-open passes. A point exactly on a loop end belongs to neither
        # the previous held segment nor the next pass's source start.
        points = [(start, at(offset))]
        i = bisect_right(times, offset)
        while i < len(times) and times[i] < offset+length:
            self.charge(path)
            points.append((start + times[i]-offset, values[i]))
            i += 1
        self.windows.setdefault(target, []).append((start, start+length, mode, points,
                                                     at(offset+length), path))

    def apply(self, arrangement, require_space):
        lanes = {}
        for lane in arrangement.iter("Lanes"):
            if lane.get("track"):
                lanes.setdefault(lane.get("track"), lane)
        count = 0
        for target, spans in self.windows.items():
            track, pan = self.targets[target]
            base = Fraction(pan.attrib["value"])
            spans.sort(key=lambda row: row[0])
            mode = spans[0][2]
            path = spans[0][-1]
            self.require(target not in self.outer, "unsupported", "AUTOMATION_CONFLICT", path)
            curve = ET.Element("Points", timeUnit="beats", unit="normalized")
            ET.SubElement(curve, "Target", parameter=target)
            last = None

            def add(time, value):
                nonlocal last, count
                self.charge(path)
                t = float(time)
                self.require(last is None or t > last, "unsupported", "AUTOMATION_GRID", path)
                ET.SubElement(curve, "RealPoint", time=str(t), value=str(float(value)), interpolation=mode)
                last = t
                count += 1

            if spans[0][0] > 0:
                add(0, base)
            for i, (start, end, kind, points, final, path) in enumerate(spans):
                self.require(kind == mode, "unsupported", "AUTOMATION_SHAPE", path)
                self.require(not i or spans[i-1][1] <= start, "unsupported", "AUTOMATION_CONFLICT", path)
                joined = i and spans[i-1][1] == start
                if mode == "linear":
                    prior = spans[i-1][4] if joined else base
                    self.require(start == 0 or prior == points[0][1], "unsupported", "AUTOMATION_JUMP", path)
                for time, value in points:
                    add(time, value)
                if i+1 == len(spans) or spans[i+1][0] > end:
                    self.require(mode == "hold" or final == base, "unsupported", "AUTOMATION_JUMP", path)
                    add(end, base)
            require_space(curve, path)
            if track not in lanes:
                lanes[track] = ET.SubElement(arrangement, "Lanes", track=track)
            lanes[track].append(curve)
        if not self.windows and not self.disabled:
            return {}
        return dict(panTargets=len(self.windows), panPoints=count,
                    panWindows=sum(map(len, self.windows.values())), disabledPanWindows=self.disabled)
