"""Project bounded, beat-based clip pan and volume envelopes onto arrangement tracks."""
from bisect import bisect_right
from fractions import Fraction
from xml.etree import ElementTree as ET


def tempo_changes(root):
    """Yield only beat positions where the held rate actually changes."""
    rate = Fraction(root.find("Transport/Tempo").get("value"))
    for point in root.findall("Arrangement/TempoAutomation/RealPoint"):
        new_rate = Fraction(point.get("value"))
        if new_rate != rate:
            yield Fraction(point.get("time"))
        rate = new_rate


def merge_matching(spans, require):
    """Compare exact affine functions on each shared half-open interval."""
    events = []
    mode = spans[0][2]
    for start, end, kind, points, final, path in spans:
        require(kind == mode, "unsupported", "AUTOMATION_SHAPE", path)
        for (a, va), (b, vb) in zip(points, points[1:] + [(end, final)]):
            slope = (vb-va)/(b-a) if mode == "linear" else 0
            line = (slope, va-slope*a)
            events.append((a, 1, line, path))
            events.append((b, -1, line, path))
    # Retire the ending segment before taking the next value at a shared beat.
    events.sort(key=lambda x: (x[0], x[1]))
    active = 0
    merged = []
    for time, delta, line, path in events:
        if delta < 0:
            active -= 1
            if not active:
                final = line[0]*time + line[1]
                merged.append((begin, time, mode, points, final, path))
        else:
            if active:
                require(line == current, "unsupported", "AUTOMATION_CONFLICT", path)
            else:
                begin, current = time, line
                points = [(time, line[0]*time + line[1])]
            active += 1
    return merged


class LanePoints:
    def __init__(self, root, require, charge, beat, seconds, stats, local_changes):
        self.local_changes = local_changes
        self.beat, self.seconds, self.stats = beat, seconds, stats
        self.cuts = list(tempo_changes(root)) if stats and stats.get("localCurves") else []
        self.require = require
        self.charge = charge
        self.targets = {param.get("id"): (track.get("id"), param)
                        for track in root.findall("Structure/Track")
                        for param in track.findall("Channel/*")
                        if param.tag in ("Pan", "Volume") and param.get("id")}
        self.outer = set()
        self.sources = {}
        self.windows = {}
        self.disabled = {"pan": 0, "volume": 0}

    def collect(self, curve, window, path):
        target = curve.find("Target").attrib["parameter"]
        if window is None:
            self.outer.add(target)
            return
        self.charge(path)
        if target not in self.targets:
            self.require(False, "unsupported", "AUTOMATION_TARGET", path)
        track, parameter = self.targets[target]
        self.require(track and parameter.get("unit") == curve.get("unit") and parameter.get("value") is not None,
                     "unsupported", "AUTOMATION_BASE", path)
        start, offset, length, enabled = window
        if not enabled:
            self.disabled[parameter.tag.lower()] += 1
            return
        if curve not in self.sources:
            times, values, modes = [], [], set()
            for point in curve.findall("RealPoint"):
                self.charge(path)
                times.append(Fraction(point.attrib["time"]))
                values.append(Fraction(point.attrib["value"]))
                modes.add(point.attrib["interpolation"])
            if (self.local_changes is not None and parameter.tag == "Pan"
                    and curve.get("unit") == "normalized" and modes == {"hold", "linear"}):
                self.local_changes.setdefault(target, []).append(path)
                modes = {"linear"}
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

        if curve.get("timeUnit") == "seconds":
            # Parent offsets are beats. Interpolate in local seconds before
            # projecting each pass onto the song's absolute beat grid.
            origin = self.seconds(start - offset)
            left = self.seconds(start) - origin
            right = self.seconds(start + length) - origin
            points = [(start, at(left))]
            i = bisect_right(times, left)
            while i < len(times) and times[i] < right:
                self.charge(path)
                points.append((self.beat(origin + times[i]), values[i]))
                i += 1
            if mode == "linear":
                k = bisect_right(self.cuts, start)
                while k < len(self.cuts) and self.cuts[k] < start + length:
                    self.charge(path)
                    cut = self.cuts[k]
                    local = self.seconds(cut) - origin
                    i = bisect_right(times, local)
                    if i < len(times) and times[i-1] != local and values[i-1] != values[i]:
                        self.stats["inserted"] += 1
                        self.require(self.stats["points"] + self.stats["inserted"] <= 32768,
                                     "limit", "EXPANSION", path)
                        points.append((cut, at(local)))
                    k += 1
                points.sort()
            self.stats["localWindows"] = self.stats.get("localWindows", 0) + 1
            self.windows.setdefault(target, []).append((start, start+length, mode, points, at(right), path))
            return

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
        report = {}
        for kind, disabled in self.disabled.items():
            if disabled:
                report.update({kind+"Targets": 0, kind+"Points": 0, kind+"Windows": 0,
                               "disabled"+kind.title()+"Windows": disabled})
        for target, spans in self.windows.items():
            track, parameter = self.targets[target]
            base = Fraction(parameter.attrib["value"])
            prefix = parameter.tag.lower()
            count = 0
            report[prefix+"Targets"] = report.get(prefix+"Targets", 0) + 1
            report[prefix+"Windows"] = report.get(prefix+"Windows", 0) + len(spans)
            report.setdefault("disabled"+prefix.title()+"Windows", 0)
            spans.sort(key=lambda row: row[0])
            if any(a[1] > b[0] for a, b in zip(spans, spans[1:])):
                spans = merge_matching(spans, self.require)
                report["mergedTargets"] = report.get("mergedTargets", 0) + 1
            mode = spans[0][2]
            path = spans[0][-1]
            self.require(target not in self.outer, "unsupported", "AUTOMATION_CONFLICT", path)
            curve = ET.Element("Points", timeUnit="beats", unit=parameter.attrib["unit"])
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
            report[prefix+"Points"] = report.get(prefix+"Points", 0) + count
        return report
