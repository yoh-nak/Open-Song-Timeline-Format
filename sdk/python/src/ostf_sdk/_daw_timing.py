"""DAWproject timeline bounds and source-frame plans for editable audio."""
from bisect import bisect_right
from copy import deepcopy
from fractions import Fraction
from xml.etree import ElementTree as ET

from . import _clip_tree
from ._note_exchange import LIMIT


def decimal(value):
    return str(float(value))


def warp_window(clip, require, path, duration=None):
    """Interpolate the visible range, including trims between authored points."""
    parent = clip.find("Warps")
    audio = parent.find("Audio")
    rate = int(audio.attrib["sampleRate"])
    if duration is None:
        duration = Fraction(clip.attrib["duration"])
    left = Fraction(clip.get("playStart", "0"))
    right = left + duration
    xs, ys = [], []
    for i, point in enumerate(parent.findall("Warp")):
        x, y = Fraction(point.attrib["time"]), Fraction(point.attrib["contentTime"])
        require(not xs or (x > xs[-1] and y > ys[-1]), "invalid", "WARP_ORDER", f"{path}/Warps/Warp[{i+1}]")
        xs.append(x)
        ys.append(y)
    require(xs[0] <= left < right <= xs[-1], "invalid", "WARP_COVERAGE", path)

    def interpolate(pos):
        k = min(len(xs)-2, bisect_right(xs, pos)-1)
        return ys[k] + (pos-xs[k]) * (ys[k+1]-ys[k]) / (xs[k+1]-xs[k])

    begin, stop = interpolate(left), interpolate(right)
    first, end = (int(t*rate + Fraction(1, 2)) for t in (begin, stop))
    frames = int(Fraction(audio.attrib["duration"])*rate + Fraction(1, 2))
    require(0 <= first < end <= frames, "invalid", "WARP_RANGE", path)
    markers = [[float((x-left)/duration), float((y-begin)/(stop-begin))]
               for x, y in zip(xs, ys) if left < x < right]
    require(len(markers) <= 128, "limit", "MARKERS", path)
    for a, b in zip([[0, 0]] + markers, markers + [[1, 1]]):
        require(a[0] < b[0] and a[1] < b[1], "unsupported", "WARP_PRECISION", path)
    warp = dict(cycleBeats=float(duration), markers=markers, preservePitch=audio.get("algorithm") == "stretch")
    return dict(startBeat=float(clip.attrib["time"]), startFrame=first, frameCount=end-first,
                sampleRate=rate, warp=warp)


def inspect(root, clock, require, *, resolve=False, lane_automation=False):
    """Validate references even on passthrough. Expand only on explicit request."""
    beat = seconds = None
    timelines = {e.get("id"): e for e in root.iter() if e.tag in ("Notes", "Audio", "Warps", "Clips", "Lanes") and e.get("id")}
    local_seconds = _clip_tree.containers(root, timelines, require, resolve and not lane_automation)
    nested = nested_lanes = warp_loops = seconds_fades = 0
    budget = LIMIT
    references = bounds = warped = seconds_groups = 0
    points = 0
    for i, clips in enumerate(root.iter("Clips")):
        in_seconds = clips.get("timeUnit") == "seconds"
        if in_seconds and resolve:
            seconds_groups += 1
            if clips not in local_seconds:
                clips.set("timeUnit", "beats")
        for j, clip in enumerate(clips):
            path = f"project.xml//Clips[{i+1}]/Clip[{j+1}]"
            ref = clip.get("reference")
            if not ref and not len(clip):
                require(not in_seconds, "unsupported", "EMPTY_CLOCK", path)
                continue
            content = timelines[ref] if ref else clip[0]
            nested += int(content.tag in ("Clips", "Lanes"))
            nested_lanes += int(content.tag == "Lanes")
            seconds_fades += int(clip.get("fadeTimeUnit") == "seconds")
            audio = content.tag == "Audio"
            if clips in local_seconds:
                local_notes = (content.tag == "Notes" and clip.get("contentTimeUnit") == "beats"
                               and content.get("timeUnit", "beats") == "beats")
                require(audio or local_notes, "unsupported", "NESTED_CLOCK", path)
                if local_notes:
                    # Only the parent placement determines the applicable tempo.
                    if "playStop" in clip.attrib:
                        require(Fraction(clip.get("playStop")) > Fraction(clip.get("playStart", "0")),
                                "invalid", "PLAY_STOP", path)
                        bounds += 1
                    continue
            is_warp = content.tag == "Warps"
            require(clip.get("contentTimeUnit", "beats") == ("seconds" if audio else "beats"),
                    "unsupported", "CONTENT_UNIT", path)
            if is_warp:
                require(not in_seconds, "unsupported", "WARP_CLOCK", path)
                warp_loops += int("loopStart" in clip.attrib)
            if ref and (audio or is_warp):
                references += 1
                if resolve:
                    budget -= len(ET.tostring(content, encoding="utf-8"))
                    require(budget >= 0, "limit", "EXPANSION", path)
                    content = deepcopy(content)
                    for elem in content.iter():
                        elem.attrib.pop("id", None)
                    clip.append(content)
                    del clip.attrib["reference"]
            start = Fraction(clip.attrib["time"])
            duration = Fraction(clip.get("duration", "0"))
            if "playStop" in clip.attrib:
                bounds += 1
                span = Fraction(clip.attrib["playStop"]) - Fraction(clip.get("playStart", "0"))
                require(span > 0, "invalid", "PLAY_STOP", path)
                if "loopStart" in clip.attrib:
                    # The archive can carry both fields. Only the beat-content
                    # note importer resolves their precedence before flattening.
                    require(not resolve and (not in_seconds or clip.get("contentTimeUnit") == "beats")
                            and content.tag == "Notes"
                            and content.get("timeUnit", "beats") == "beats",
                            "unsupported", "LOOP_STOP", path)
                    continue
                if in_seconds != audio:
                    if beat is None:
                        beat, seconds = clock(root)
                    span = (seconds(beat(start)+span)-start if in_seconds else beat(seconds(start)+span)-start)
                duration = min(duration, span) if duration else span
                require(0 < duration <= 2**31, "invalid", "PLAY_STOP", path)
                if resolve:
                    clip.set("duration", decimal(duration))
                    del clip.attrib["playStop"]
            if in_seconds and resolve and clips not in local_seconds:
                if beat is None:
                    beat, seconds = clock(root)
                require(clip.get("contentTimeUnit") is not None, "unsupported", "AMBIGUOUS_CLOCK", path)
                require(not any(k in clip.attrib for k in ("fadeInTime", "fadeOutTime"))
                        or clip.get("fadeTimeUnit") in ("beats", "seconds"), "unsupported", "FADE_CLOCK", path)
                clip.set("time", decimal(beat(start)))
                clip.set("duration", decimal(beat(start+duration)-beat(start)))
            if is_warp:
                warped += 1
                visible = ET.Element("Clip", dict(clip.attrib, duration=decimal(duration)))
                visible.append(content)
                for _, offset, length in _clip_tree.passes(clip, 0, duration, require, path):
                    points += len(content)-1
                    require(points <= 32768, "limit", "WARP_POINTS", path)
                    visible.set("playStart", decimal(offset))
                    warp_window(visible, require, path, length)
    result = dict(audioReferences=references, playStops=bounds, warpClips=warped, secondsGroups=seconds_groups)
    direct = sum(len(lane.findall("Notes")) for lane in root.iter("Lanes"))
    overrides = sum(1 for el in root.iter() if el.tag in ("Notes", "Audio", "Clips", "Warps")
                    and "track" in el.attrib)
    if direct:
        result["directNotes"] = direct
    if overrides:
        result["trackOverrides"] = overrides
    if nested_lanes:
        result["nestedLanes"] = nested_lanes
    if seconds_fades:
        result["secondsFades"] = seconds_fades
    if nested or warp_loops or seconds_fades or direct or overrides:
        result.update(nestedClips=nested, warpLoops=warp_loops)
        if resolve:
            result["expandedClips"] = _clip_tree.expand(root, clock, require, result)
    return result


def for_render(clip, edit, require, path):
    """Convert the selected, validated warp only. Never apply a second time map."""
    require("warp" not in edit and "sourceFrames" not in edit, "unsupported", "WARP_CONFLICT", path)
    window = warp_window(clip, require, path)
    audio = clip.find("Warps/Audio")
    audio.attrib.pop("algorithm", None)
    clip[:] = [audio]
    clip.set("contentTimeUnit", "seconds")
    clip.set("playStart", decimal(Fraction(window["startFrame"], window["sampleRate"])))
    return dict(edit, warp=window["warp"], sourceFrames=window["frameCount"])
