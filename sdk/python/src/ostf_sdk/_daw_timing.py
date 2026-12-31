"""DAWproject timeline bounds and source-frame plans for editable audio."""
from bisect import bisect_right
from copy import deepcopy
from fractions import Fraction
from xml.etree import ElementTree as ET

from . import _clip_tree
from ._lane_points import tempo_changes
from ._note_exchange import LIMIT


def decimal(value):
    return str(float(value))


def _warp_coordinates(parent, require, path):
    xs, ys = [], []
    for i, point in enumerate(parent.findall("Warp")):
        x, y = Fraction(point.attrib["time"]), Fraction(point.attrib["contentTime"])
        require(not xs or (x > xs[-1] and y > ys[-1]), "invalid", "WARP_ORDER", f"{path}/Warps/Warp[{i+1}]")
        xs.append(x)
        ys.append(y)
    return xs, ys


def warp_window(clip, require, path, duration=None, *, rebase_from=None):
    """Interpolate the visible range, including trims between authored points."""
    parent = clip.find("Warps")
    audio = parent.find("Audio")
    rate = int(audio.attrib["sampleRate"])
    if duration is None:
        duration = Fraction(clip.attrib["duration"])
    left = Fraction(clip.get("playStart", "0")) if rebase_from is None else rebase_from
    right = left + duration
    xs, ys = _warp_coordinates(parent, require, path)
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
    if rebase_from is not None:
        # Only edit the detached visible pass. Preserve the original audio
        # clock and all interior markers, interpolating both trim boundaries.
        parent[:] = [audio]
        visible = [(left, begin)]
        visible.extend((x, y) for x, y in zip(xs, ys) if left < x < right)
        visible.append((right, stop))
        for x, y in visible:
            ET.SubElement(parent, "Warp", time=decimal(x-left), contentTime=decimal(y))
        clip.attrib.pop("playStart", None)
        clip.attrib.pop("playStop", None)
    warp = dict(cycleBeats=float(duration), markers=markers, preservePitch=audio.get("algorithm") == "stretch")
    return dict(startBeat=float(clip.attrib["time"]), startFrame=first, frameCount=end-first,
                sampleRate=rate, warp=warp)


def _second_notes(clip, content, in_seconds, beat, seconds, stats, require, path):
    """Expand each audible second-based gate at its own absolute song position."""
    at = Fraction(clip.get("time"))
    start = at if in_seconds else seconds(at)
    origin = beat(start)
    play = Fraction(clip.get("playStart", "0"))
    stop = Fraction(clip.get("playStop")) if "playStop" in clip.attrib else None
    if "duration" in clip.attrib:
        duration = Fraction(clip.get("duration"))
        span = duration if in_seconds else seconds(at+duration)-start
    else:
        span = stop-play
        clip.set("duration", decimal(span if in_seconds else beat(start+span)-origin))
    out = _clip_tree.second_gates(clip, content, start, 0, span, beat, stats, require, path)
    clip[:] = [out]
    for key in ("playStart", "playStop", "loopStart", "loopEnd", "reference"):
        clip.attrib.pop(key, None)
    clip.set("contentTimeUnit", "beats")


def _split_lane_sources(root, require):
    """Separate implicit note and recording timelines before a lexical parent supplies seconds."""
    refs = {}
    for clip in root.iter("Clip"):
        if "reference" in clip.attrib:
            refs.setdefault(clip.get("reference"), []).append(clip)
    if not refs:
        return 0
    sources = {n.get("id"): n for n in root.iter() if n.get("id")}
    inherited = set()
    budget, visits = LIMIT, 32768
    plan, sizes = [], {}
    copies = 0

    def detached(source, path, ancestors=()):
        nonlocal budget, visits, copies
        require(source not in ancestors, "invalid", "CLIP_CYCLE", path)
        require(len(ancestors) < 8, "limit", "CLIP_DEPTH", path)
        if source not in sizes:
            nodes = list(source.iter())
            require(all(n.tag in ("Lanes", "Clips", "Clip", "Notes", "Note", "Audio", "File", "Warps", "Warp",
                                "Points", "Target", "RealPoint")
                        for n in nodes), "unsupported", "SHARED_LANE_CLOCK", path)
            sizes[source] = len(nodes), len(ET.tostring(source, encoding="utf-8"))
        count, size = sizes[source]
        visits -= count
        budget -= size
        require(visits >= 0 and budget >= 0, "limit", "EXPANSION", path)
        copies += 1
        copy = deepcopy(source)
        # Read every edge from the unmodified ID table. Audio stays linked to
        # its validated asset and is handled by the audio timing resolver.
        for item in list(copy.iter()):
            item.attrib.pop("id", None)
            key = item.get("reference")
            if key and sources[key].tag != "Audio":
                item.append(detached(sources[key], path, ancestors + (source,)))
                del item.attrib["reference"]
        return copy

    for index, lane in enumerate(list(root.iter("Lanes")), 1):
        if lane.get("timeUnit") != "seconds" and lane not in inherited:
            continue
        for child in lane:
            if "timeUnit" in child.attrib:
                continue
            if child.tag == "Lanes":
                inherited.add(child)
            placements = refs.get(child.get("id"))
            if not placements:
                continue
            path = f"project.xml//Lanes[{index}]/{child.tag}"
            for placement in placements:
                plan.append((placement, detached(child, path)))
    # Commit only after every source has passed the shared expansion limits.
    for placement, copy in plan:
        placement.append(copy)
        del placement.attrib["reference"]
    return copies


def lane_clocks(root, require):
    """Make inherited clocks explicit on a working tree, before resolving play stops."""
    split = _split_lane_sources(root, require) if root.find(".//Lanes[@timeUnit='seconds']") is not None else 0
    inherited = set()
    source_tags = {e.get("id"): e.tag for e in root.iter() if e.get("id")}
    referenced = {c.get("reference") for c in root.iter("Clip") if c.get("reference")}
    count = 0
    for index, lane in enumerate(root.iter("Lanes"), 1):
        if lane.get("timeUnit") != "seconds" and lane not in inherited:
            continue
        path = f"project.xml//Lanes[{index}]"
        count += 1
        lane.set("timeUnit", "beats")
        for child in lane:
            if "timeUnit" in child.attrib:
                continue
            # Reuse outside this lane could select a different clock.
            require(child.get("id") not in referenced, "unsupported", "SHARED_LANE_CLOCK", path)
            if child.tag == "Lanes":
                inherited.add(child)
                continue
            require(child.tag in ("Clips", "Notes", "Points"), "unsupported", "LANE_CLOCK", path)
            child.set("timeUnit", "seconds")
            if child.tag == "Clips":
                for clip in child:
                    # A silent interval inherits placement only. The direct
                    # group and opt-in checks still run in inspect().
                    if not len(clip) and not clip.get("reference"):
                        continue
                    if "contentTimeUnit" not in clip.attrib:
                        tag = clip[0].tag if len(clip) else source_tags.get(clip.get("reference"))
                        require(tag in ("Notes", "Audio"),
                                "unsupported", "AMBIGUOUS_CLOCK", path)
                        clip.set("contentTimeUnit", "seconds")
                    if "fadeTimeUnit" not in clip.attrib and ("fadeInTime" in clip.attrib or "fadeOutTime" in clip.attrib):
                        clip.set("fadeTimeUnit", "seconds")
    return count, split


def outer_lanes(lane, referenced=()):
    """Visit arrangement lanes without crossing a clip or a reusable timeline."""
    pending = [lane]
    while pending:
        node = pending.pop()
        if node.get("id") not in referenced:
            yield node
            pending.extend(reversed(node.findall("Lanes")))


def _second_curves(root, curves, clock, referenced, require, linearize_pan):
    """Map absolute automation to beats, preserving affine segments in real time."""
    beat, seconds = clock(root)
    cuts = [seconds(at) for at in tempo_changes(root)]
    allowed = set()
    arrangement = root.find("Arrangement/Lanes")
    if arrangement is not None:
        for lane in outer_lanes(arrangement, referenced):
            allowed.update(lane.findall("Points"))
    local = set(root.findall(".//Clip//Points"))
    pan_ids = {p.get("id") for p in root.findall("Structure/Track/Channel/Pan")} if linearize_pan else set()
    stats = dict(curves=len(curves), points=0, inserted=0)
    for i, curve in enumerate(curves, 1):
        path = f"project.xml//Points[@timeUnit='seconds'][{i}]"
        if curve in local:
            # The same source may be visited under several tempo windows.
            stats["localCurves"] = stats.get("localCurves", 0) + 1
            stats["points"] += len(curve.findall("RealPoint"))
            require(stats["points"] + stats["inserted"] <= 32768, "limit", "EXPANSION", path)
            continue
        require(curve in allowed, "unsupported", "LOCAL_SECONDS_POINTS", path)
        points = curve.findall("RealPoint")
        modes = {p.get("interpolation") for p in points}
        # Mixed track pan is linearized on the destination tick grid. Keep its
        # original control points and let production report the lost holds.
        mixed_pan = curve.get("unit") == "normalized" and curve.find("Target").get("parameter") in pan_ids
        require(len(modes) == 1 or mixed_pan, "unsupported", "INTERPOLATION", path)
        stats["points"] += len(points)
        require(stats["points"] + stats["inserted"] <= 32768, "limit", "EXPANSION", path)
        output = []
        previous = None
        for point in points:
            time = Fraction(point.get("time"))
            value = Fraction(point.get("value"))
            if previous is not None and modes == {"linear"} and value != last:
                k = bisect_right(cuts, previous)
                while k < len(cuts) and cuts[k] < time:
                    stats["inserted"] += 1
                    require(stats["points"] + stats["inserted"] <= 32768, "limit", "EXPANSION", path)
                    at = cuts[k]
                    v = last + (value-last) * (at-previous) / (time-previous)
                    output.append(ET.Element("RealPoint", time=decimal(beat(at)), value=decimal(v),
                                             interpolation="linear"))
                    k += 1
            point.set("time", decimal(beat(time)))
            output.append(point)
            previous, last = time, value
        curve[:] = [curve.find("Target"), *output]
        curve.set("timeUnit", "beats")
    return stats


def inspect(root, clock, require, *, resolve=False, lane_automation=False, resolve_notes=False,
            linearize_pan=False, local_changes=None, keep_audio_loops=False, note_spans=None, branch_windows=None,
            marker_tracks=()):
    """Validate references even on passthrough. Expand only on explicit request."""
    original = root
    relative_warps = 0
    loop_stops = []
    lane_count = split = 0
    if root.find(".//Lanes[@timeUnit='seconds']") is not None:
        if not resolve:
            root = deepcopy(root)
        lane_count, split = lane_clocks(root, require)
    beat = seconds = None
    timelines = {e.get("id"): e for e in root.iter() if e.tag in ("Notes", "Audio", "Warps", "Clips", "Lanes") and e.get("id")}
    local_seconds = _clip_tree.containers(root, timelines, require, resolve and not lane_automation)
    referenced = {c.get("reference") for c in root.iter("Clip") if c.get("reference")}
    # Reused lists must retain their original clock until all placements are emitted.
    # Child lanes share the arrangement origin. Stop at clip boundaries:
    # reused or windowed lists need the parent placement before expansion.
    direct_groups = set()
    pending = root.findall("Arrangement/Lanes/Lanes")
    marker_groups = {g for lane in pending if lane.get("track") in marker_tracks for g in lane.findall("Clips")}
    while pending:
        lane = pending.pop()
        direct_groups.update(lane.findall("Clips"))
        pending.extend(lane.findall("Lanes"))
    nested_groups = set(root.findall(".//Clip//Clips"))
    for key in referenced:
        source = timelines[key]
        if source.tag in ("Clips", "Lanes"):
            nested_groups.update(source.iter("Clips"))
    second_notes = dict(clips=0, notes=0, loops=0, references=0, visits=0)
    nested = nested_lanes = warp_loops = seconds_fades = 0
    budget = LIMIT
    references = bounds = warped = seconds_groups = 0
    points = 0
    for i, clips in enumerate(root.iter("Clips")):
        in_seconds = clips.get("timeUnit") == "seconds"
        inline_markers = in_seconds and not resolve and clips.find("Clip/Notes/Note") is not None
        if in_seconds and resolve:
            seconds_groups += 1
            if clips not in local_seconds:
                clips.set("timeUnit", "beats")
        for j, clip in enumerate(clips):
            path = f"project.xml//Clips[{i+1}]/Clip[{j+1}]"
            ref = clip.get("reference")
            if not ref and not len(clip):
                if in_seconds:
                    require(clips in direct_groups and clips not in nested_groups and "duration" in clip.attrib
                            and (clips in marker_groups if resolve else inline_markers),
                            "unsupported", "EMPTY_CLOCK", path)
                    if not resolve:
                        continue
                    if beat is None:
                        beat, seconds = clock(root)
                    start = Fraction(clip.get("time"))
                    stop = start + Fraction(clip.get("duration"))
                    clip.attrib.update(time=decimal(beat(start)), duration=decimal(beat(stop) - beat(start)))
                continue
            content = timelines[ref] if ref else clip[0]
            nested += int(content.tag in ("Clips", "Lanes"))
            nested_lanes += int(content.tag == "Lanes")
            seconds_fades += int(clip.get("fadeTimeUnit") == "seconds")
            audio = content.tag == "Audio"
            # The loop bounds control the source cursor. playStop only sets
            # the outer span when duration is absent. Leave note policy to
            # the existing note resolver and never edit the archived source.
            loop_stop = (content.tag in ("Audio", "Warps", "Clips", "Lanes")
                         and "loopStart" in clip.attrib and "playStop" in clip.attrib)
            explicit_span = loop_stop and "duration" in clip.attrib
            if loop_stop:
                require(Fraction(clip.get("playStop")) > Fraction(clip.get("playStart", "0")),
                        "invalid", "PLAY_STOP", path)
                if resolve:
                    loop_stops.append(dict(path=path, span="duration" if explicit_span else "playStop"))
                if explicit_span:
                    bounds += 1
                    if resolve:
                        del clip.attrib["playStop"]
            if content.tag == "Notes" and (clip.get("contentTimeUnit") == "seconds"
                                            or content.get("timeUnit") == "seconds"):
                require((clips in direct_groups or clips in nested_groups) and
                        clip.get("contentTimeUnit") == "seconds" and content.get("timeUnit", "seconds") == "seconds",
                        "unsupported", "NOTE_SECONDS_CLOCK", path)
                if "playStop" in clip.attrib:
                    require(Fraction(clip.get("playStop")) > Fraction(clip.get("playStart", "0")),
                            "invalid", "PLAY_STOP", path)
                if not resolve:
                    continue
                require(resolve_notes, "unsupported", "RESOLVE_NOTES", "/options/resolveNotes")
                if clips in nested_groups:
                    # The parent window and absolute tempo are known only during expansion.
                    continue
                if beat is None:
                    beat, seconds = clock(root)
                _second_notes(clip, content, in_seconds, beat, seconds, second_notes, require, path)
                content = clip[0]
            if clips in local_seconds:
                local_notes = (content.tag == "Notes" and clip.get("contentTimeUnit") == "beats"
                               and content.get("timeUnit", "beats") == "beats")
                local_group = content.tag in ("Clips", "Lanes") and clip.get("contentTimeUnit") == "beats"
                local_warp = content.tag == "Warps" and clip.get("contentTimeUnit") == "beats"
                require(audio or local_notes or local_group or local_warp, "unsupported", "NESTED_CLOCK", path)
                if local_group and "fadeTimeUnit" not in clip.attrib and any(
                        k in clip.attrib for k in ("fadeInTime", "fadeOutTime")):
                    require(False, "unsupported", "FADE_CLOCK", path)
                if local_warp:
                    # Validate the shared source even if a parent silences all passes.
                    points += len(content)-1
                    require(points <= 32768, "limit", "WARP_POINTS", path)
                    _warp_coordinates(content, require, path)
                    relative_warps += 1
                    warped += 1
                    references += int(bool(ref))
                    warp_loops += int("loopStart" in clip.attrib)
                if local_notes or local_group or local_warp:
                    # Only the parent placement determines the applicable tempo.
                    if "playStop" in clip.attrib:
                        require(Fraction(clip.get("playStop")) > Fraction(clip.get("playStart", "0")),
                                "invalid", "PLAY_STOP", path)
                        bounds += int(not explicit_span)
                    continue
            is_warp = content.tag == "Warps"
            require(clip.get("contentTimeUnit", "beats") == ("seconds" if audio else "beats"),
                    "unsupported", "CONTENT_UNIT", path)
            if is_warp:
                # A beat warp may be placed on an absolute seconds timeline.
                # A relative seconds group needs its parent tempo first.
                require(not in_seconds or (clips not in nested_groups and
                        clip.get("contentTimeUnit") == "beats"), "unsupported", "WARP_CLOCK", path)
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
            if "playStop" in clip.attrib and not explicit_span:
                bounds += 1
                span = Fraction(clip.attrib["playStop"]) - Fraction(clip.get("playStart", "0"))
                require(span > 0, "invalid", "PLAY_STOP", path)
                if "loopStart" in clip.attrib and not loop_stop:
                    # The beat-content note importer resolves note stops.
                    require(not resolve and (not in_seconds or clip.get("contentTimeUnit") == "beats")
                            and content.tag == "Notes"
                            and content.get("timeUnit", "beats") == "beats",
                            "unsupported", "LOOP_STOP", path)
                    continue
                if audio and not in_seconds and clips in nested_groups:
                    # The same seconds span has a different beat length at
                    # each placement. The local time is not a song position.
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
                if in_seconds:
                    # Warp offsets, loop bounds and coverage are in beats even
                    # during the read-only validation pass.
                    if beat is None:
                        beat, seconds = clock(root)
                    duration = beat(start+duration)-beat(start)
                warped += 1
                visible = ET.Element("Clip", dict(clip.attrib, duration=decimal(duration)))
                visible.append(content)
                for _, offset, length in _clip_tree.passes(clip, 0, duration, require, path):
                    points += len(content)-1
                    require(points <= 32768, "limit", "WARP_POINTS", path)
                    visible.set("playStart", decimal(offset))
                    warp_window(visible, require, path, length)
    if relative_warps and not resolve:
        # Preflight the same bounded placement walk without mutating the archive.
        inspect(deepcopy(original), clock, require, resolve=True, lane_automation=True, resolve_notes=True)
    result = dict(audioReferences=references, playStops=bounds, warpClips=warped, secondsGroups=seconds_groups)
    if loop_stops:
        result["loopStops"] = loop_stops
    if split and resolve:
        result["splitLaneReferences"] = split
    if lane_count:
        result["secondsLanes"] = lane_count
    curves = root.findall(".//Points[@timeUnit='seconds']")
    if curves:
        result["secondsAutomation"] = (_second_curves(root, curves, clock, referenced, require, linearize_pan)
                                       if resolve else dict(curves=len(curves)))
    lane_seconds = [n for n in root.findall(".//Lanes/Notes") if n.get("timeUnit") == "seconds"]
    if lane_seconds and resolve:
        require(resolve_notes, "unsupported", "RESOLVE_NOTES", "/options/resolveNotes")
        second_notes["lanes"] = len(lane_seconds)
    if second_notes["clips"] or "lanes" in second_notes:
        result["secondNotes"] = second_notes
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
    if nested or warp_loops or seconds_fades or direct or overrides or branch_windows:
        result.update(nestedClips=nested, warpLoops=warp_loops)
        if resolve:
            def resolve_warp(clip, offset, length, path):
                nonlocal points
                points += len(clip.find("Warps")) - 1
                require(points <= 32768, "limit", "WARP_POINTS", path)
                warp_window(clip, require, path, length, rebase_from=offset)
                result["relativeWarpWindows"] = result.get("relativeWarpWindows", 0) + 1

            result["expandedClips"] = _clip_tree.expand(root, clock, require, result, second_notes,
                                                       timelines, local_changes, resolve_warp, keep_audio_loops, note_spans,
                                                       branch_windows)
            if second_notes["clips"]:
                result["secondNotes"] = second_notes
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
