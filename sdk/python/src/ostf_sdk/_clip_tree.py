"""Bounded materialization of beat-based clip containers and warped loops."""
from copy import deepcopy
from fractions import Fraction
from xml.etree import ElementTree as ET

from ._note_exchange import LIMIT
from ._lane_points import LanePoints


def trim_notes(events, left, right, counts):
    """Keep the silent outer tail. The playback cursor clips the first attack."""
    kept = []
    for event in events:
        at = Fraction(event.get("time"))
        end = at + Fraction(event.get("duration"))
        if end <= left or at >= right:
            counts["omitted"] += 1
            continue
        if end > right or at < left:
            counts["shortened"] += 1
        if end > right:
            event.set("duration", str(float(right-at)))
        kept.append(event)
    events[:] = kept


def passes(clip, visible_start, visible_end, require, path):
    """Yield local destination start, source start and length, including partial passes."""
    offset = Fraction(clip.get("playStart", "0")) + visible_start
    dest = visible_start
    if "loopStart" not in clip.attrib:
        yield dest, offset, visible_end - dest
        return
    left, right = Fraction(clip.attrib["loopStart"]), Fraction(clip.attrib["loopEnd"])
    if offset >= right:
        offset = left + (offset-left) % (right-left)
    while dest < visible_end:
        length = min(right-offset, visible_end-dest)
        require(length > 0, "invalid", "LOOP_RANGE", path)
        yield dest, offset, length
        dest += length
        offset = left


def second_gates(clip, content, start, visible, span, beat, stats, require, path, *, virtual=False):
    """Convert the audible interval [visible, span) in source seconds to relative beats."""
    origin = beat(start + visible)
    looping = "loopStart" in clip.attrib
    if "playStop" in clip.attrib and not looping:
        span = min(span, Fraction(clip.get("playStop")) - Fraction(clip.get("playStart", "0")))
    out = ET.Element("Notes", timeUnit="beats")
    if "track" in content.attrib:
        out.set("track", content.get("track"))
    if span <= visible:
        return out
    for dest, offset, length in passes(clip, visible, span, require, path):
        stats["visits"] += 1 + len(content)
        require(stats["visits"] <= 32768, "limit", "EXPANSION", path)
        for n in content:
            onset = Fraction(n.get("time"))
            release = onset + Fraction(n.get("duration"))
            left = max(onset, offset)
            right = min(release, offset+length)
            if right <= left:
                continue
            attack = beat(start + dest + left - offset)
            end = beat(start + dest + right - offset)
            ET.SubElement(out, "Note", dict(n.attrib, time=str(float(attack-origin)), duration=str(float(end-attack))))
            stats["notes"] += 1
    stats["clips"] += int(not virtual)
    stats["loops"] += int(looping)
    stats["references"] += int("reference" in clip.attrib)
    out[:] = sorted(out, key=lambda n: Fraction(n.get("time")))
    return out


def containers(root, timelines, require, resolve):
    """Check every inline or referenced clip list for cycles, including silent branches."""
    active, depths, local_seconds = set(), {}, set()

    def visit(group, depth):
        require(group not in active, "invalid", "CLIP_CYCLE", "/project/Arrangement")
        require(depth <= 8, "limit", "CLIP_DEPTH", "/project/Arrangement")
        if group in depths:
            return depths[group]
        active.add(group)
        height = 1
        for item in group:
            if group.tag == "Lanes":
                if item.tag == "Points":
                    require(not resolve, "unsupported", "LANE_CONTENT", "/project/Arrangement/Lanes/Points")
                    continue
                child = item
            else:
                ref = item.get("reference")
                if not ref and not len(item):
                    continue
                child = timelines[ref] if ref else item[0]
            if child.tag in ("Clips", "Lanes"):
                # The placement clock and the playback cursor can differ.
                require(group.get("timeUnit") != "seconds" or item.get("contentTimeUnit") == "beats",
                        "unsupported", "NESTED_CLOCK", "/project/Arrangement")
                if child.get("timeUnit") == "seconds":
                    local_seconds.add(child)
                height = max(height, 1 + visit(child, depth+1))
        active.remove(group)
        depths[group] = height
        require(height <= 8, "limit", "CLIP_DEPTH", "/project/Arrangement")
        return height

    for group in root.iter("Clips"):
        visit(group, 1)
    return local_seconds


def expand(root, clock, require, report, second_notes, timelines, local_changes, resolve_warp, keep_audio_loops, note_spans=None,
           branch_windows=None):
    """Render the visible hierarchy to independent clips, retaining shared media paths."""
    beat, seconds = clock(root)
    visits, remaining = 32768, LIMIT
    outputs = []
    sizes = {}

    def charge(path):
        nonlocal visits
        visits -= 1
        require(visits >= 0, "limit", "EXPANSION", path)

    automation = LanePoints(root, require, charge, beat, seconds, report.get("secondsAutomation"), local_changes)
    locations = {node: f"project.xml//Points[{i}]" for i, node in enumerate(root.iter("Points"), 1)}

    def require_space(curve, path):
        nonlocal remaining
        remaining -= len(ET.tostring(curve, encoding="utf-8"))
        require(remaining >= 0, "limit", "EXPANSION", path)

    def audio_passes(clip, start, left, right, path):
        # Source offsets are seconds, even across held tempo changes.
        origin = seconds(start)
        for dest, offset, span in passes(clip, seconds(left)-origin, seconds(right)-origin, require, path):
            at = beat(origin+dest)
            yield at-start, offset, beat(origin+dest+span)-at

    # Keep virtual wrappers separate from the input until every reference has been read.
    wrappers, virtual = {}, set()

    def lists(node, track, path=None, window=None):
        # Stop at Clips. Their content is visited only within its playback window.
        if path is not None:
            charge(path)
        if node.tag == "Clips":
            yield node, track
            return
        if node.tag == "Notes":
            if node not in wrappers:
                group = ET.Element("Clips")
                stop = max((Fraction(n.attrib["time"]) + Fraction(n.attrib["duration"])
                            for n in node), default=0)
                if stop:
                    wrapper = ET.SubElement(group, "Clip", time="0", duration=str(float(stop)))
                    if node.get("timeUnit") == "seconds":
                        group.set("timeUnit", "seconds")
                        wrapper.set("contentTimeUnit", "seconds")
                    wrapper.append(node)
                wrappers[node] = group
                virtual.add(group)
            yield wrappers[node], track
            return
        for item in node:
            if item.tag == "Points":
                automation.collect(item, window, locations[item])
            elif item.tag in ("Lanes", "Clips", "Notes"):
                yield from lists(item, node.get("track", track), path, window)

    windows = {}
    routed_notes = {}
    routed_counts = {}
    local_counts = {}
    prefixes = {}
    ordered = note_spans is not None and note_spans.get("arrangementOrder", False)


    def emit(clip, origin, lower, upper, enabled, name, path, out, track, parents=(), local_seconds=False):
        nonlocal remaining
        charge(path)
        ref = clip.get("reference")
        child = timelines[ref] if ref else next(iter(clip), None)
        at = Fraction(clip.attrib["time"])
        local_notes = local_seconds and child is not None and child.tag == "Notes"
        second_content = (child is not None and child.tag == "Notes"
                          and clip.get("contentTimeUnit") == "seconds")
        duration = Fraction(clip.get("duration", "0"))
        if local_seconds:
            # Re-evaluate every placement, as a shared list can span different tempi.
            base = seconds(origin) + at
            start = beat(base)
            if local_notes and "duration" not in clip.attrib:
                span = Fraction(clip.get("playStop")) - Fraction(clip.get("playStart", "0"))
                end = beat(base + span) if second_content else start + span
            else:
                end = beat(base+duration)
        else:
            start = origin + at
            end = start + duration
            if second_content:
                base = seconds(start)
                if "duration" not in clip.attrib:
                    end = beat(base + Fraction(clip.get("playStop")) - Fraction(clip.get("playStart", "0")))
        if local_seconds and child is not None and child.tag in ("Clips", "Lanes", "Warps") and "playStop" in clip.attrib:
            stop = start + Fraction(clip.get("playStop")) - Fraction(clip.get("playStart", "0"))
            end = min(end, stop) if "duration" in clip.attrib else stop
        if child is not None and child.tag == "Audio" and "playStop" in clip.attrib:
            span = Fraction(clip.get("playStop")) - Fraction(clip.get("playStart", "0"))
            stop = beat(seconds(start) + span)
            end = min(end, stop) if "duration" in clip.attrib else stop
        separate = branch_windows is not None and clip in branch_windows
        if separate and branch_windows[clip] is not None:
            end = min(end, start + branch_windows[clip])
        left, right = max(start, lower), end if upper is None else min(end, upper)
        if right <= left:
            return
        if note_spans is not None and (parents or separate) and child is not None and child.tag == "Notes":
            # Nested leaves are recorded only when reached through a visible parent pass.
            note_spans.setdefault(clip, (None, 0))
        enabled = enabled and clip.get("enable") != "false"
        name = clip.get("name", name)
        if child is None:
            attrs = dict(clip.attrib, time=str(float(left)), duration=str(float(right-left)))
            if not enabled:
                attrs["enable"] = "false"
            result = ET.Element("Clip", attrs)
            remaining -= len(ET.tostring(result, encoding="utf-8"))
            require(remaining >= 0, "limit", "EXPANSION", path)
            out.append(result)
            return
        container = child.tag in ("Clips", "Lanes")
        if not container:
            target = child.get("track", track)
            if child.tag == "Warps":
                require(child[0].get("track", target) == target,
                        "unsupported", "WARP_TRACK", path)
            if target != track:
                out = routed.setdefault(target, [])
            if parents or child in wrappers:
                require(target is not None, "unsupported", "MISSING_TRACK", path)
        if second_content:
            visible = seconds(left) - base
            span = seconds(right) - base
            notes = second_gates(clip, child, base, visible, span, beat, second_notes, require, path,
                                 virtual=not parents and child in wrappers and not ref)
            if parents:
                second_notes["nested"] = second_notes.get("nested", 0) + 1
            elif child not in wrappers:
                second_notes["sourcePlacements"] = second_notes.get("sourcePlacements", 0) + 1
            notes.attrib.pop("track", None)
            result = ET.Element("Clip", time=str(float(left)), duration=str(float(right-left)),
                                contentTimeUnit="beats")
            if name is not None:
                result.set("name", name)
            if not enabled:
                result.set("enable", "false")
            result.append(notes)
            remaining -= len(ET.tostring(result, encoding="utf-8"))
            require(remaining >= 0, "limit", "EXPANSION", path)
            out.append(result)
            return
        split = container or child.tag == "Warps"
        if child.tag == "Audio":
            split = "loopStart" in clip.attrib
        edges = parents + ((start, end, clip),)
        if child.tag == "Notes" and "loopStart" in clip.attrib and (separate or left > start):
            split = True
        fade_limits = None
        if child.tag == "Audio":
            intervals = audio_passes(clip, start, left, right, path)
            if split and keep_audio_loops:
                # Pass a single visible loop to the native region writer. Its
                # cursor includes parent trims, including any skipped cycles.
                visible = []
                for interval in intervals:
                    require(len(visible) < 256, "limit", "AUDIO_WINDOWS", path)
                    visible.append(interval)
                cursor = visible[0][1]
                rate = int(child.get("sampleRate"))
                bounds = (cursor, Fraction(clip.get("loopStart")), Fraction(clip.get("loopEnd")))
                # A playable fragment may not expose the original loop end.
                # Keep the previous split result if it cannot be replayed.
                if (all((value * rate).denominator == 1 for value in bounds)
                        and Fraction(str(float(cursor))) == cursor
                        and bounds[2] <= Fraction(child.get("duration"))):
                    for _ in range(len(visible)-1):
                        charge(path)
                    fade_limits = (visible[0][2], visible[-1][2])
                    intervals = [(left-start, cursor, right-left)]
                    split = False
                    report["placedAudioLoops"] = report.get("placedAudioLoops", 0) + 1
                else:
                    intervals = visible
                    report["unmappedAudioLoops"] = report.get("unmappedAudioLoops", 0) + 1
        elif split:
            intervals = passes(clip, left-start, right-start, require, path)
        else:
            intervals = [(left-start, Fraction(clip.get("playStart", "0")) + left-start, right-left)]
        for dest, offset, length in intervals:
            charge(path)
            pos = start + dest
            if container:
                for group, target in lists(child, track, path, (pos, offset, length, enabled)):
                    target = group.get("track", target)
                    destination = out if track == target else routed.setdefault(target, [])
                    for nested in group:
                        emit(nested, pos-offset, pos, pos+length, enabled, name, path,
                             destination, target, edges, group.get("timeUnit") == "seconds")
                continue
            if child not in sizes:
                sizes[child] = len(ET.tostring(child, encoding="utf-8"))
            attrs = dict(clip.attrib, time=str(float(pos)), duration=str(float(length)))
            attrs.pop("reference", None)
            if child.tag == "Audio":
                attrs.pop("playStop", None)
            if name is not None:
                attrs["name"] = name
            if not enabled:
                attrs["enable"] = "false"
            if split:
                attrs.pop("loopStart", None)
                attrs.pop("loopEnd", None)
            if offset or "playStart" in attrs:
                attrs["playStart"] = str(float(offset))
            # Only audio touching the original boundary inherits its fade.
            if child.tag in ("Audio", "Warps"):
                fades = [Fraction(0), Fraction(0)]
                for begin, stop, owner in edges:
                    incoming = Fraction(owner.get("fadeInTime", "0"))
                    outgoing = Fraction(owner.get("fadeOutTime", "0"))
                    if owner.get("fadeTimeUnit", "seconds" if local_seconds and owner is clip else "beats") == "seconds":
                        if pos == begin:
                            incoming = beat(seconds(begin)+incoming) - begin
                        if pos+length == stop:
                            outgoing = stop - beat(max(0, seconds(stop)-outgoing))
                    if pos == begin:
                        fades[0] = max(fades[0], incoming)
                    if pos+length == stop:
                        fades[1] = max(fades[1], outgoing)
                attrs.pop("fadeTimeUnit", None)
                for key, fade, limit in zip(("fadeInTime", "fadeOutTime"), fades, fade_limits or (length, length)):
                    attrs.pop(key, None)
                    if fade:
                        attrs[key] = str(float(min(limit, fade)))
            result = ET.Element("Clip", attrs)
            remaining -= sizes[child] + len(ET.tostring(result, encoding="utf-8"))
            require(remaining >= 0, "limit", "EXPANSION", path)
            copy = deepcopy(child)
            for item in copy.iter():
                item.attrib.pop("track", None)
                item.attrib.pop("id", None)
            if local_notes:
                counts = report.setdefault("nestedSecondsNotes", dict(placements=0, shortened=0, omitted=0))
                counts["placements"] += 1
                stop = result.attrib.pop("playStop", None)
                if "loopStart" not in clip.attrib:
                    limit = min(offset+length, Fraction(stop)) if stop is not None else offset+length
                    trim_notes(copy, offset, limit, counts)
            result.append(copy)
            if note_spans is not None and (parents or separate) and child.tag == "Notes" and not ref:
                # In an unsplit loop only use the first pass for source note ordinals.
                span = min(length, Fraction(clip.get("loopEnd")) - offset) if "loopEnd" in clip.attrib else length
                windows[result] = (clip, offset, span)
            if local_seconds and child.tag == "Warps":
                resolve_warp(result, offset, length, path)
            if note_spans is not None and child.tag == "Notes" and out is not owner_output:
                # Record the ordinal within the routed stream before merging local clips.
                ordinal = routed_counts.get(target, 0)
                routed_counts[target] = ordinal + 1
                routed_notes.setdefault(outer_clip, {}).setdefault(target, []).append((ordinal, result))
            out.append(result)

    def remember(clip, result, index):
        window = windows.pop(result, None)
        if window is not None:
            leaf, offset, length = window
            if leaf is clip:
                # The outer clip also owns the aggregate span. Keep its source visits separate.
                note_spans.setdefault((leaf, "direct"), []).append((index, offset, length))
            elif not offset and length == Fraction(leaf.get("duration", "0")):
                if not note_spans[leaf][1]:
                    note_spans[leaf] = (index, 1)
            elif not note_spans[leaf][1]:
                note_spans.setdefault((leaf, "windows"), []).append((index, offset, length))

    arrangement = root.find("Arrangement/Lanes")
    routed, existing, last_groups = {}, {}, {}
    for group, inherited in lists(arrangement, None):
        track = group.get("track", inherited)
        if group in virtual:
            out = routed.setdefault(track, [])
        else:
            original = []
            existing.setdefault(inherited, original)
            outputs.append((group, original))
            out = original if track == inherited else routed.setdefault(track, [])
        note_index = 0
        if ordered and group not in virtual and track == inherited:
            last_groups[track] = out
            note_index = prefixes.get(track, 0) + local_counts.get(track, 0)
        if ordered and out is existing.get(track):
            # Earlier lanes have already emitted their routed visits. Insert these
            # before the local clips, leaving later routes for the final append.
            prefix = routed.pop(track, [])
            out.extend(prefix)
            note_index = sum(c.find("Notes") is not None for c in prefix)
            prefixes[track] = note_index
        for i, clip in enumerate(group):
            outer_clip, owner_output = clip, out
            before = len(out)
            local = group.get("timeUnit") == "seconds"
            # No parent trim. Let emit derive the end from duration or playStop.
            emit(clip, 0, 0, None,
                 True, None, f"project.xml//Clips/Clip[{i+1}]", out, track, local_seconds=local)
            if note_spans is not None:
                count = 0
                for result in out[before:]:
                    if result.find("Notes") is not None:
                        remember(clip, result, note_index + count)
                        count += 1
                note_spans[clip] = (note_index, count)
                note_index += count
        if note_spans is not None and (out is existing.get(track) or out is last_groups.get(track)):
            local_counts[track] = note_index - prefixes.get(track, 0)
    # Use one virtual visit range per parent. It starts with local visits, then
    # each destination slice in first-encounter order, independent of lane order.
    for owner, routes in routed_notes.items():
        start, count = note_spans[owner]
        spans = []
        for dest, visits in routes.items():
            ordinal = visits[0][0]
            if ordinal >= prefixes.get(dest, 0):
                ordinal += local_counts.get(dest, 0)
            spans.append((dest, ordinal, len(visits)))
            for _, result in visits:
                remember(owner, result, start + count)
                count += 1
        note_spans[owner] = (start, count)
        note_spans[owner, "routes"] = spans
    for lane in root.iter("Lanes"):
        for notes in lane.findall("Notes"):
            lane.remove(notes)
    empty_lanes = {lane.get("track"): lane for lane in arrangement.findall("Lanes")
                   if ordered and set(lane.attrib) == {"track"} and all(n.tag == "Points" for n in lane)}
    for track, clips in routed.items():
        if not clips:
            continue
        if track in existing:
            last_groups.get(track, existing[track]).extend(clips)
        else:
            lane = empty_lanes.get(track)
            if lane is None:
                lane = ET.SubElement(arrangement, "Lanes", track=track)
            outputs.append((ET.SubElement(lane, "Clips"), clips))
    for group, out in outputs:
        group[:] = out
        if group.get("timeUnit") == "seconds":
            group.set("timeUnit", "beats")
        group.attrib.pop("id", None)
        group.attrib.pop("track", None)
    report.update(automation.apply(arrangement, require_space))
    return sum(len(out) for _, out in outputs)
