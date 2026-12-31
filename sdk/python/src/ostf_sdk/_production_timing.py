# SPDX-License-Identifier: MIT
"""Exchange editable two-point source maps or explicitly print selected region edits."""
from base64 import b64decode, b64encode
import zlib
from collections import Counter
from copy import deepcopy
import json
import re
from fractions import Fraction
from hashlib import sha256
from xml.etree import ElementTree as ET

from . import _arrangement_archive as archive
from ._daw_timing import inspect as inspect_timing, outer_lanes, warp_window
from ._clip_render import render_clips
from ._dawproject import beat
from ._legacy_production import Window


def placements(project, regions, sources, require):
    native = [r["id"] for r in regions if r["playbackMode"] == "native"]
    positions = iter(project.inspect_native_audio_region_placements(native, 2000000) if native else ())
    windows = []
    for i, row in enumerate(regions):
        if row["playbackMode"] == "native":
            windows.append(next(positions))
            continue
        checked = project.inspect_fit_audio_region_frame(row["id"], row["startTick"], 2000000)
        require(checked.pitch_policy == row["pitchPolicy"] and
                Fraction(int(checked.source_frame.numerator), int(checked.source_frame.denominator))
                == row["sourceStartFrame"], "invalid", "FIT_BINDING", f"/audioRegions/{i}")
        windows.append(Window(checked.channel_id, checked.source_asset_id,
                              sources[checked.source_asset_id]["sampleRateHz"],
                              row["sourceStartFrame"], row["sourceFrameCount"]))
    return windows


def frame_count(clip, rate, seconds):
    start = Fraction(clip.get("time"))
    stop = start + Fraction(clip.get("duration"))
    return int(seconds(stop)*rate + Fraction(1, 2)) - int(seconds(start)*rate + Fraction(1, 2))


def fit_clip(clip, row, pos):
    audio = clip[0]
    clip.remove(audio)
    clip.set("contentTimeUnit", "beats")
    clip.set("playStart", "0")
    warp = ET.SubElement(clip, "Warps", timeUnit="beats", contentTimeUnit="seconds")
    audio.set("algorithm", "stretch" if row["pitchPolicy"] == "preserve" else "repitch")
    warp.append(audio)
    for time, offset in (("0", 0), (clip.get("duration"), pos.source_frame_count)):
        ET.SubElement(warp, "Warp", time=time,
                      contentTime=beat(pos.source_start_frame+offset, pos.sample_rate_hz))


def check_warp(clip, require, path, printing, *, split=False):
    warp = clip.find("Warps")
    require(not any(k in clip.attrib for k in ("loopStart", "playStop", "reference")) and
            clip.get("fadeTimeUnit", "beats") == "beats" and "track" not in warp.attrib
            and "track" not in warp.find("Audio").attrib,
            "unsupported", "WARP_CLIP", path)
    if not printing:
        points = warp.findall("Warp")
        require((split or len(points) == 2) and Fraction(clip.get("playStart", "0")) == 0
                and Fraction(points[0].get("time")) == 0
                and Fraction(points[-1].get("time")) == Fraction(clip.get("duration")),
                "unsupported", "WARP_PRINT_REQUIRED", path)
        rate = int(warp.find("Audio").get("sampleRate"))
        for point in points:
            exact = Fraction(point.get("contentTime")) * rate
            require(abs(exact-round(exact)) <= Fraction(1, 10**6), "unsupported", "FRAME_GRID", path)


def _plain_group(group):
    """Only self-contained native audio. Never permit routing overrides or external references."""
    ids = {node.get("id") for node in group.iter("Audio") if node.get("id")}
    return (group.tag == "Clips" and group.find(".//Audio") is not None and
            all(node.tag in ("Clips", "Clip", "Audio", "File") and "track" not in node.attrib
                and "loopStart" not in node.attrib
                and ("reference" not in node.attrib or node.get("reference") in ids)
                for node in group.iter()))


def _shared_lane(lane):
    """Only local WAV trees with a shared container or warp map and no track override."""
    if lane.tag != "Lanes" or set(lane.attrib) - {"timeUnit"}:
        return False
    ids = {node.get("id"): node.tag for node in lane.iter() if node.get("id")}
    shared = False
    local = set(lane.findall(".//Clip//Points"))
    # Shared timeline definitions can themselves contain Clips. Their points
    # cannot be assumed to use absolute time when the lane is referenced.
    referenced = {n.get("reference") for n in lane.iter("Clip") if n.get("reference")}
    for group in outer_lanes(lane, referenced):
        local.update(group.findall("Points"))
    for node in lane.iter():
        if node.tag == "Points" and node not in local:
            return False
        if node.tag not in ("Lanes", "Clips", "Clip", "Audio", "File", "Warps", "Warp",
                            "Points", "Target", "RealPoint") or "track" in node.attrib:
            return False
        if "reference" in node.attrib:
            kind = ids.get(node.get("reference"))
            if kind not in ("Clips", "Lanes", "Audio", "Warps"):
                return False
            shared |= kind in ("Clips", "Lanes", "Warps")
    return shared and lane.find(".//Audio") is not None


def _lane_controls(track):
    """Roles that survive a native session round trip without unit conversion."""
    return {p.tag: p.get("id") for p in track.findall("Channel/*")
            if p.get("id") and (p.tag, p.get("unit")) in (("Pan", "normalized"), ("Volume", "decibel"))}


def _envelope_tree(node):
    return (node.tag in ("Lanes", "Points") and node.find(".//RealPoint") is not None
            and all(child.tag in ("Lanes", "Points", "Target", "RealPoint")
                    and "track" not in child.attrib for child in node.iter()))


def _seconds_chain(node):
    """One inline list inheriting seconds from its immediate lane."""
    while node.tag == "Lanes" and len(node) == 1:
        if node.attrib == {"timeUnit": "seconds"}:
            return node[0].tag == "NoteGroup" and node[0].get("inheritedSeconds") == "true"
        if node.attrib not in ({}, {"timeUnit": "beats"}):
            break
        node = node[0]
    return False


def _map_note_clock(group, convert, ppq, *, to_seconds):
    """Map both gate endpoints at their absolute positions, including tempo cuts."""
    def position(value):
        return Fraction(round(value * ppq), ppq) if to_seconds else value

    def number(value):
        return beat(value.numerator, value.denominator)

    for clip in group:
        if (len(clip) != 1 or clip[0].tag != "Notes" or not len(clip[0])
                or set(clip.attrib) - {"time", "duration", "enable", "name"}
                or clip[0].attrib or "duration" not in clip.attrib):
            return False
        start = position(Fraction(clip.get("time")))
        span = position(Fraction(clip.get("duration")))
        origin = convert(start)
        clip.attrib.update(time=number(origin), duration=number(convert(start + span) - origin))
        for note in clip[0]:
            offset = position(Fraction(note.get("time")))
            length = position(Fraction(note.get("duration")))
            if offset < 0 or length <= 0 or offset + length > span:
                return False
            attack = convert(start + offset)
            release = convert(start + offset + length)
            note.attrib.update(time=number(attack - origin), duration=number(release - attack))
    return True


def _note_layout(node):
    """Slots carry placement constraints, never note content."""
    slots = node.findall(".//NoteGroup")
    if not slots:
        return _envelope_tree(node)
    nested = {slot for lane in node.findall(".//Lanes") for slot in lane.findall("NoteGroup")}
    direct = set(node.findall("NoteGroup"))
    if not nested:
        return False
    plain = node.find(".//Points") is None
    seconds = plain and _seconds_chain(node)
    if plain and not seconds:
        # Without automation, accept only partitioned, beat-based note trees.
        if any(
                n.tag != "Lanes" or set(n.attrib) - {"timeUnit"} or n.get("timeUnit", "beats") != "beats"
                or not len(n) for n in node.iter() if n.tag != "NoteGroup"):
            return False
    for slot in slots:
        if len(slot) or (slot not in nested and slot not in direct):
            return False
        if len(slots) == 1 and not plain:
            if slot.attrib:
                return False
        elif (set(slot.attrib) - ({"inheritedSeconds"} if seconds else {"implicitBeats"}) != {"count", "sha256"}
              or ("implicitBeats" in slot.attrib and ((not direct and not plain) or slot.get("implicitBeats") != "true"))
              or not 1 <= len(slot.get("count")) <= 5
              or not slot.get("count").isascii() or not slot.get("count").isdigit()
              or slot.get("count").startswith("0") or len(slot.get("sha256")) != 64):
            return False
    return all(n.tag in ("Lanes", "Points", "Target", "RealPoint", "NoteGroup")
               and "track" not in n.attrib for n in node.iter()) and (plain or node.find(".//RealPoint") is not None)


def _note_partition(clips, ppq):
    """Identify an ordered run in the session tick grid, independent of XML formatting."""
    digest = sha256()
    for clip in clips:
        rows = []
        # Projected score data is already encoded as archive trees.
        _, attrs, children = archive.tree(clip) if isinstance(clip, ET.Element) else clip
        for node in (attrs, *(note[1] for notes in children for note in notes[2])):
            if node.get("time") is None or node.get("duration") is None:
                return None
            rows.append([round(Fraction(node.get(k)) * ppq) for k in ("time", "duration")]
                        + [node.get("key"), node.get("channel"), node.get("enable", "true")])
        digest.update(json.dumps(rows, separators=(",", ":")).encode())
    return dict(count=str(len(clips)), sha256=digest.hexdigest())


def _mixed_note_children(lane, clock, referenced, ppq, to_beat):
    groups = lane.findall(".//Clips")
    if not groups or lane.find(".//Notes/Note") is None:
        return {}
    if any(n.tag not in ("Lanes", "Clips", "Clip", "Notes", "Note", "Points", "Target", "RealPoint")
           or "track" in n.attrib or "reference" in n.attrib or n.get("id") in referenced
           for child in lane for n in child.iter()):
        return {}
    if any(n.tag not in ("Clips", "Clip", "Notes", "Note") for g in groups for n in g.iter()):
        return {}
    if len(lane.findall(".//Notes")) != sum(len(g.findall(".//Notes")) for g in groups):
        return {}
    children = {c: {} for c in lane.findall("Lanes") if c.find(".//Clips") is not None}
    direct = lane.findall("Clips")
    plain = lane.find(".//Points") is None
    if not children:
        return {}
    if direct or plain:
        # A direct group occupies a sibling position beside child lanes.
        # Only admit groups whose original clock can be represented exactly.
        if lane.get("timeUnit", clock) != "beats" or any(set(g.attrib) - {"timeUnit"} for g in groups):
            return {}
        children.update((group, {}) for group in direct)
    elif not any(c.find(".//Points") is not None for c in children):
        return {}
    if len(groups) == 1 and not plain:
        return children

    if plain and len(groups) == 1 and not groups[0].attrib:
        child = next(iter(children))
        node = child
        while len(node) == 1 and node[0].tag == "Lanes":
            node = node[0]
        if node.get("timeUnit") == "seconds":
            projected = deepcopy(groups[0])
            if not _map_note_clock(projected, to_beat(), ppq, to_seconds=False):
                return {}
            attrs = _note_partition(projected, ppq)
            if not attrs:
                return {}
            children[child][groups[0]] = dict(attrs, inheritedSeconds="true")
            return children

    # Only inline, beat-based lists with one generated clip per source clip.
    # An empty duration marker is permitted only at the very end.
    def visit(node, inherited):
        unit = node.get("timeUnit", inherited)
        if node.tag == "Clips":
            yield node, unit
            return
        for sub in node:
            if sub.tag == "Lanes":
                yield from visit(sub, unit)
            elif sub.tag == "Clips":
                yield sub, sub.get("timeUnit", unit)

    for child, partitions in children.items():
        for group, unit in visit(child, lane.get("timeUnit", clock)):
            if unit != "beats" or group.find("Clip/Notes/Note") is None:
                return {}
            for clip in group:
                if not len(clip) and group is groups[-1] and clip is group[-1]:
                    continue
                if (clip.find("Notes/Note") is None or clip.get("contentTimeUnit", "beats") != "beats"
                        or clip[0].get("timeUnit", "beats") != "beats"
                        or set(clip.attrib) & {"playStart", "playStop", "loopStart", "loopEnd"}):
                    return {}
            attrs = _note_partition(group, ppq)
            if not attrs:
                return {}
            if (direct or plain) and "timeUnit" not in group.attrib:
                attrs["implicitBeats"] = "true"
            partitions[group] = attrs
    return children


def capture_shared_lanes(root, ppq, *, note_envelopes=False, issues=None):
    """Save lexical clocks before expansion separates references by placement."""
    layouts = {}
    lanes = root.findall("Arrangement/Lanes/Lanes")
    counts = Counter(lane.get("track") for lane in lanes)
    note_tracks = {t.get("id") for t in root.findall("Structure/Track") if t.get("contentType") != "audio"}
    referenced = {c.get("reference") for c in root.iter("Clip") if c.get("reference")}
    if not lanes:
        return layouts
    clock = root.find("Arrangement/Lanes").get("timeUnit", "beats")
    controls = {track.get("id"): {key: role for role, key in _lane_controls(track).items()}
                for track in root.findall("Structure/Track")}
    owners = {key: (track, role) for track, mapping in controls.items() for key, role in mapping.items()}
    from functools import lru_cache

    @lru_cache(maxsize=1)
    def to_beat():
        return archive.step_clock(root)[0]

    for lane_index, lane in enumerate(lanes):
        track = lane.get("track")
        if not track or counts[track] != 1:
            continue
        if track in note_tracks:
            if not note_envelopes or lane.get("id") in referenced:
                continue
            candidate = ET.Element("Lanes")
            mixed = _mixed_note_children(lane, clock, referenced, ppq, to_beat)
            plain = lane.find(".//Points") is None
            for index, child in enumerate(lane):
                eligible = (child in mixed or _envelope_tree(child)) and not any(
                    n.get("id") in referenced for n in child.iter())
                if (not eligible and issues is not None and child.tag == "Lanes"
                        and child.find(".//Clips") is not None and (plain or child.find(".//Points") is not None)):
                    issues.append(dict(code="LAYOUT_UNAVAILABLE",
                                       path=f"/project/Arrangement/Lanes/{lane_index}/{index}"))
                if eligible:
                    envelope = deepcopy(child)
                    if child in mixed:
                        # The snapshot carries placement only, never authored notes.
                        for source, slot in zip(child.iter("Clips"), envelope.iter("Clips"), strict=True):
                            slot.clear()
                            slot.tag = "NoteGroup"
                            slot.attrib.update(mixed[child].get(source, {}))
                    if lane.get("timeUnit", clock) == "seconds":
                        envelope.attrib.setdefault("timeUnit", "seconds")
                    candidate.append(envelope)
            if not len(candidate):
                continue
            if plain and not _note_layout(candidate):
                if issues is not None:
                    issues.append(dict(code="LAYOUT_UNAVAILABLE", path=f"/project/Arrangement/Lanes/{lane_index}"))
                continue
        else:
            if lane.find(".//Clip[@reference]") is None:
                continue
            candidate = deepcopy(lane)
            del candidate.attrib["track"]
            if not _shared_lane(candidate):
                continue
        # Only absolute track envelopes can address a different channel.
        outer = {target for group in outer_lanes(candidate) for target in group.findall("Points/Target")}
        for target in candidate.iter("Target"):
            owner, role = owners.get(target.get("parameter"), (None, None))
            if not role or (owner != track and target not in outer):
                break
            target.set("parameter", role)
            if owner != track:
                target.set("owner", owner)
        else:
            layouts[track] = candidate
    return layouts


def capture_layout(root):
    layouts = {}
    for lane in root.findall("Arrangement/Lanes/Lanes"):
        groups = lane.findall("Clips")
        if len(groups) != 1 or not _plain_group(groups[0]):
            continue
        group = groups[0]
        if group.find(".//Clip/Clips") is not None or group.find(".//Clip[@reference]") is not None:
            layouts[lane.get("track")] = deepcopy(group)
    return layouts


def _partition_matches(slots, clips, ppq):
    offset = 0
    for slot in slots:
        size = int(slot.get("count"))
        part = clips[offset:offset+size]
        expected = {k: v for k, v in slot.attrib.items() if k not in ("implicitBeats", "inheritedSeconds")}
        if len(part) != size or _note_partition(part, ppq) != expected:
            return False
        offset += size
    return offset == len(clips)


def _projected_clips(project, regular):
    """The score writer emits one lane per regular track in Structure order."""
    def children(node, tag):
        return [child for child in node[2] if child[0] == tag]

    arrangement, = children(project, "Arrangement")
    lanes, = children(arrangement, "Lanes")
    return {key: children(lane, "Clips")[0] for key, lane in zip(regular, children(lanes, "Lanes"), strict=True)}


def describe_layout(layouts, regular, descriptors, report, warn, projected, references, note_spans):
    groups, envelopes = {}, {}
    # Incoming visits belong to their parent clip, not to the recipient's
    # authored note groups. Match partitions against only the local clips.
    incoming = {}
    for _, (_, _, parent), _, _, extra in references:
        if extra.get("splitWindows"):
            for dest, start, size in note_spans.get((parent, "routes"), []):
                incoming.setdefault(dest, set()).update(range(start, start + size))
    projected_groups = None
    for key, group in layouts.items():
        if key not in regular or (not regular[key][1] and not _note_layout(group)):
            continue
        slots = group.findall(".//NoteGroup")
        # Legacy single slots with automation have no partition metadata.
        if slots and "count" in slots[0].attrib:
            if projected_groups is None:
                projected_groups = _projected_clips(projected["project"], regular)
            clips = projected_groups[key][2]
            if key in incoming:
                clips = [c for i, c in enumerate(clips) if i not in incoming[key]]
            if not _partition_matches(slots, clips, report["ppq"]):
                warn("LAYOUT_UNAVAILABLE", "/project/Arrangement")
                continue
        for target in group.iter("Target"):
            owner = target.attrib.pop("owner", None)
            if owner is not None:
                if owner not in regular:
                    warn("LAYOUT_UNAVAILABLE", "/project/Arrangement")
                    return
                target.set("parameter", target.get("parameter")+"@"+regular[owner][0])
        for file in group.iter("File"):
            source = descriptors.get(file.get("path"))
            if source is None:
                warn("LAYOUT_UNAVAILABLE", "/project/Arrangement")
                return
            file.set("path", "audio/"+source["sha256"]+".wav")
        channel, audio = regular[key]
        destination = groups if audio else envelopes
        destination[channel] = archive.tree(group)
    if groups or envelopes:
        snapshot = dict(sourceSha256=report["outputSha256"], groups=groups)
        if envelopes:
            snapshot["noteEnvelopes"] = envelopes
            if len(json.dumps(snapshot, separators=(",", ":")).encode()) > 16384:
                del snapshot["noteEnvelopes"]
                warn("LAYOUT_UNAVAILABLE", "/project/Arrangement")
                if not groups:
                    return
        if len(json.dumps(snapshot, separators=(",", ":")).encode()) <= 16384:
            report["audioLayoutSnapshot"] = snapshot
        else:
            warn("LAYOUT_UNAVAILABLE", "/project/Arrangement")


_CURSORS = {"playStart", "playStop", "loopStart", "loopEnd"}


def _note_placement(clip, to_beat):
    """Retain the parent playback windows on an unbranched reference path."""
    parents = []
    while clip.find("Clips") is not None:
        group = clip.find("Clips")
        if (len(group) != 1 or set(group.attrib) - {"timeUnit"} or group.get("timeUnit", "beats") != "beats"
                or set(clip.attrib) - {"time", "duration", "contentTimeUnit", "playStart", "loopStart", "loopEnd"}
                or clip.get("contentTimeUnit", "beats") != "beats" or "duration" not in clip.attrib):
            return None
        child = group[0]
        span = Fraction(clip.get("duration"))
        if not parents and to_beat:
            at = Fraction(clip.get("time"))
            span = to_beat(at+span) - to_beat(at)
        if "duration" not in child.attrib:
            return None
        window = {k: clip.get(k) for k in ("playStart", "loopStart", "loopEnd") if k in clip.attrib}
        frame = [clip.get("time"), clip.get("duration")]
        if window or Fraction(child.get("time")) + Fraction(child.get("duration")) > span + Fraction(1, 10**12):
            frame.append(window)
        parents.append(frame)
        clip = child
    if clip.find("Notes") is None and not clip.get("reference"):
        return None
    return clip, parents


def _branch_leaves(clip, *, track, slots=False, source=False):
    """Snapshots may point to expanded visits but cannot supply note events."""
    if clip.tag != "Clip" or "time" not in clip.attrib:
        return []
    if "duration" not in clip.attrib and not (
            "playStop" in clip.attrib and len(clip) == 1 and clip[0].tag == ("InlineNotes" if slots else "Notes")):
        return []
    if clip.get("contentTimeUnit", "beats") != "beats":
        return []
    allowed = {"time", "duration", "contentTimeUnit", "name", "enable"} | _CURSORS
    if clip.get("reference"):
        return [clip] if not len(clip) and not set(clip.attrib) - allowed - {"reference"} else []
    if len(clip) == 1 and not set(clip.attrib) - allowed:
        notes = clip[0]
        if slots and notes.tag == "InlineNotes":
            return [clip]
        allowed_notes = {"timeUnit", "id"} if source else {"timeUnit"}
        if (not slots and notes.tag == "Notes" and len(notes) and not set(notes.attrib) - allowed_notes
                and notes.get("timeUnit", "beats") == "beats"):
            return [clip]
    if len(clip) != 1 or set(clip.attrib) - allowed or "playStop" in clip.attrib:
        return []
    return _container_leaves(clip[0], track=track, slots=slots, source=source)


def _note_container(clip):
    return len(clip) == 1 and clip[0].tag in ("Clips", "Lanes")


def _container_leaves(group, *, track, slots, source):
    # Follow the expander's document order. Routed groups need separate track bindings.
    if (group.tag not in ("Clips", "Lanes") or set(group.attrib) - {"timeUnit", "track"}
            or ("track" in group.attrib and group.get("track") not in track)
            or group.get("timeUnit", "beats") != "beats"):
        return []
    visit = _branch_leaves if group.tag == "Clips" else _container_leaves
    leaves = []
    for child in group:
        branch = visit(child, track=track, slots=slots, source=source)
        if not branch:
            return []
        leaves.extend(branch)
    return leaves


def _intact_inline_window(leaf, to_beat=None, *, split=False):
    """Check the original gates before note_stops mutates or removes them."""
    start = Fraction(leaf.get("playStart", "0"))
    if "duration" in leaf.attrib:
        span = Fraction(leaf.get("duration"))
        if to_beat:
            at = Fraction(leaf.get("time"))
            span = to_beat(at + span) - to_beat(at)
        end = start + span
    else:
        end = Fraction(leaf.get("playStop"))
    windows = []
    if "loopEnd" in leaf.attrib:
        left, right = Fraction(leaf.get("loopStart")), Fraction(leaf.get("loopEnd"))
        length = end - start
        if split and start >= right:
            start = left + (start - left) % (right - left)
        end = min(start + length, right)
        remaining = length - (end - start)
        if split and remaining > 0:
            # All later passes start at left. Only the longest is needed here.
            # _inline_slot checks actual visits after parent clipping.
            windows.append((left, min(left + remaining, right)))
    elif "playStop" in leaf.attrib:
        end = min(end, Fraction(leaf.get("playStop")))
    windows.append((start, end))
    for note in leaf[0]:
        onset = Fraction(note.get("time"))
        release = onset + Fraction(note.get("duration"))
        if not any(a <= onset and release <= b for a, b in windows):
            return False
    return True


def branch_windows(leaves):
    """Freeze source bounds before note_stops resolves references and removes playStop."""
    return {leaf: (Fraction(leaf.get("playStop")) - Fraction(leaf.get("playStart", "0"))
                   if "playStop" in leaf.attrib and "loopStart" not in leaf.attrib else None)
            for leaf in leaves}


def _rebind_note_groups(tree, tracks):
    # Only called after validating every explicit binding against the recorded tracks.
    # Snapshot IDs are strip IDs, independent of generated DAWproject IDs.
    for node in tree.iter():
        if node.tag in ("Lanes", "Clips") and "track" in node.attrib:
            node.set("track", tracks[node.get("track")])


def _standalone(clip, leaves):
    return (bool(leaves) and not any(n.get("reference") for n in leaves)
            and (_note_container(clip) or bool(_CURSORS.intersection(clip.attrib))))


def _destination_groups(lane, ppq):
    """Remember direct beat partitions and curve positions, never note events."""
    if set(lane.attrib) != {"track"} or len(lane.findall("Clips")) < 2:
        return None
    layout = []
    for child in lane:
        if child.tag == "Points":
            layout.append(None)
        elif (child.tag == "Clips" and child.attrib in ({}, {"timeUnit": "beats"}) and len(child)
              and all(c.find("Notes/Note") is not None and not _CURSORS.intersection(c.attrib)
                      and c.get("contentTimeUnit", "beats") == "beats" for c in child)):
            part = _note_partition(child, ppq)
            if not part:
                return None
            layout.append([part["count"], part["sha256"], "timeUnit" in child.attrib])
        else:
            return None
    return layout


def _marker_ticks(attrs, ppq):
    if set(attrs) != {"time", "duration"}:
        return None
    times = [Fraction(attrs[k]) * ppq for k in ("time", "duration")]
    ticks = [round(t) for t in times]
    if ticks[0] < 0 or ticks[1] <= 0 or any(abs(t - n) > Fraction(1, 10**6) for t, n in zip(times, ticks)):
        return None
    return ticks


def _capture_markers(lane, seconds, ppq):
    lists = lane.findall("Clips")
    if not any(not len(c) and not c.get("reference") for group in lists for c in group):
        return []
    # Seconds lists keep padding in a separate beat list immediately after them.
    if seconds:
        if (len(lists) != 2 or lists[1].attrib != {"timeUnit": "beats"}
                or any(not len(c) and not c.get("reference") for c in lists[0])
                or any(len(c) or c.get("reference") for c in lists[1])):
            return None
    elif len(lists) != 1:
        return None
    result = []
    for i, clip in enumerate(lists[-1], len(lists[0]) if seconds else 0):
        if len(clip) or clip.get("reference"):
            continue
        attrs = {k: v for k, v in clip.attrib.items() if k in ("name", "enable")}
        ticks = _marker_ticks({k: v for k, v in clip.attrib.items() if k not in attrs}, ppq)
        if ticks is None:
            return None
        result.append(([i, *ticks], attrs))
    return result


def _local_note_groups(groups, clock, to_beat, ppq):
    """Compare on the score grid while keeping original group and content clocks."""
    layout, notes = [], []
    lane = ET.Element("Lanes")
    flat = ET.SubElement(lane, "Clips")
    for group in groups:
        item = [len(group), "timeUnit" in group.attrib]
        layout.append(item)
        if group.get("timeUnit", clock) == "beats":
            flat.extend(group)
            notes.extend(c for c in group if len(c))
            continue
        units = [c.get("contentTimeUnit") for c in group if len(c)]
        if not units or not set(units) <= {"beats", "seconds"}:
            return None
        # Markers occupy positions, but have no note content clock.
        item.append(units[0] if len(set(units)) == 1 else units)
        projected = deepcopy(group)
        flat.extend(projected)
        empty = [c for c in projected if not len(c)]
        if empty:
            if any("duration" not in c.attrib for c in empty):
                return None
            item.append(len(empty))
            _map_local_positions(empty, to_beat)
            projected[:] = [c for c in projected if len(c)]
        for clip, unit in zip(projected, units, strict=True):
            if clip.find("Notes/Note") is None or "duration" not in clip.attrib:
                return None
            del clip.attrib["contentTimeUnit"]
            if not _map_local_clip(clip, unit, to_beat, ppq, to_seconds=False):
                return None
        notes.extend(projected)
    markers = _capture_markers(lane, False, ppq)
    if markers is not None:
        return layout, _note_partition(notes, ppq), markers


def _map_local_clip(clip, unit, convert, ppq, *, to_seconds):
    if unit == "seconds":
        return _map_note_clock([clip], convert, ppq, to_seconds=to_seconds)
    _map_local_positions([clip], convert)
    return True


def _valid_local_group(item, lane_seconds):
    if not (isinstance(item, list) and len(item) in (2, 3, 4)
            and type(item[0]) is int and item[0] >= 0 and type(item[1]) is bool):
        return False
    if not item[1] and (len(item) >= 3) != lane_seconds:
        return False
    if len(item) == 2:
        return True
    count, _, units, *markers = item
    if not count or (markers and not (type(markers[0]) is int and 0 < markers[0] < count)):
        return False
    if isinstance(units, list):
        return (len(units) == count - sum(markers)
                and all(u in ("beats", "seconds") for u in units))
    return units in ("beats", "seconds")


def _map_local_positions(group, convert):
    for clip in group:
        start = Fraction(clip.get("time"))
        origin = convert(start)
        span = convert(start + Fraction(clip.get("duration"))) - origin
        clip.attrib.update(time=beat(origin.numerator, origin.denominator),
                           duration=beat(span.numerator, span.denominator))


def capture_local_markers(root, ppq, issues):
    """Direct lists with no incoming, outgoing or nested note visits."""
    to_beat = None
    lanes = root.findall("Arrangement/Lanes/Lanes")
    counts = Counter(lane.get("track") for lane in lanes)
    incoming = {node.get("track") for lane in lanes for child in lane
                for node in child.iter() if node.get("track")}
    referenced = {c.get("reference") for c in root.iter("Clip") if c.get("reference")}
    result = {}
    for i, lane in enumerate(lanes):
        track = lane.get("track")
        groups = lane.findall("Clips")
        if not any(g.find("Clip/Notes/Note") is not None for g in groups):
            continue
        flat = [c for g in groups for c in g]
        clock = lane.get("timeUnit", root.find("Arrangement/Lanes").get("timeUnit", "beats"))
        curves = [[j, c.get("unit"), "seconds" if c.get("timeUnit") == "seconds" else "timeUnit" in c.attrib]
                  for j, c in enumerate(lane) if c.tag == "Points"]
        timed = any(g.get("timeUnit", clock) == "seconds" for g in groups)
        grouped = len(groups) > 1 or bool(curves) or timed
        if not grouped and not any(not len(c) and not c.get("reference") for c in flat):
            continue
        if (not track or counts[track] != 1 or track in incoming
                or lane.find("Lanes") is not None or (clock == "seconds" and not (curves or timed))
                or (grouped and (len(lane) != len(groups) + len(curves)
                                 or any(set(g.attrib) - {"timeUnit"} for g in groups)
                                 or any(c.get("unit") not in ("normalized", "decibel")
                                        for c in lane.findall("Points"))))
                or any(n.get("id") in referenced for n in lane.iter())
                or any(c.get("reference") or (len(c) and c.find("Notes/Note") is None)
                       or _CURSORS.intersection(c.attrib) for c in flat)):
            issues.append(dict(code="LAYOUT_UNAVAILABLE", path=f"/project/Arrangement/Lanes/{i}"))
            continue
        if timed and to_beat is None:
            to_beat, _ = archive.step_clock(root)
        captured = _local_note_groups(groups, clock, to_beat, ppq)
        if captured is None:
            issues.append(dict(code="LAYOUT_UNAVAILABLE", path=f"/project/Arrangement/Lanes/{i}"))
            continue
        layout, partition, markers = captured
        result[track] = (markers, partition, layout if grouped else None, curves, clock)
    return result


def capture_note_references(root, *, standalone=False, split_shared=False, ppq=None):
    """Index intact beat sources and reference trees before expansion."""
    lanes = root.findall("Arrangement/Lanes/Lanes")
    counts = Counter(l.get("track") for l in lanes)
    lane_order = {t: i for i, t in enumerate(counts) if counts[t] == 1}
    note_tracks = {lane.get("track") for lane in lanes if lane.find(".//Audio") is None}
    # A valid note destination may exist only in Structure. Keep this distinct
    # from an empty Lanes element and from a lane containing an empty Clips list.
    shells = {lane.get("track"): "empty" for lane in lanes
              if not len(lane) and set(lane.attrib) == {"track"}}
    partitions = {}
    for lane in lanes:
        if set(lane.attrib) != {"track"} or not len(lane):
            continue
        if all(n.tag == "Points" for n in lane):
            shells[lane.get("track")] = "curves"
        elif ppq and (layout := _destination_groups(lane, ppq)):
            partitions[lane.get("track")] = layout
    for track in root.findall("Structure/Track"):
        key = track.get("id")
        if (key and key not in counts and track.get("contentType", "notes") == "notes"
                and track.find("Channel") is not None and track.find("Channel").get("role") == "regular"):
            note_tracks.add(key)
            lane_order[key] = len(counts) + len(shells)
            shells[key] = "absent"
    sources, placements, branches = {}, [], []
    references = Counter(c.get("reference") for c in root.iter("Clip") if c.get("reference"))
    # Discover sources before visiting lanes so that forward references work too.
    owners = {}
    tail_indices = {}
    if standalone or split_shared:
        for clip in root.findall("Arrangement/Lanes/Lanes/Clips/Clip"):
            if "loopStart" not in clip.attrib and not _note_container(clip):
                continue
            ids = {n.get("id") for n in clip.iter("Notes") if n.get("id")}
            # Mixed source/reference trees also need the branch splitting option.
            mixed = clip.find(".//Clip[@reference]") is not None
            if ids and ids.issubset(references) and (split_shared if mixed else standalone):
                owners[clip] = ids
    source_ids = {key for ids in owners.values() for key in ids}
    to_beat, _ = archive.step_clock(root)
    for lane in lanes:
        track = lane.get("track")
        groups = [g for g in lane.findall("Clips") if any(len(c) or c.get("reference") for c in g)]
        if (not track or counts[track] != 1 or len(groups) != 1 or lane.find("Lanes/Clips") is not None
                or lane.find(".//Lanes/Notes") is not None or lane.find("Notes") is not None
                or "track" in groups[0].attrib):
            continue
        seconds = groups[0].get("timeUnit") == "seconds"
        originals = [c for c in groups[0] if len(c) or c.get("reference")]
        if standalone and ppq:
            markers = _capture_markers(lane, seconds, ppq)
            if markers != []:
                tail_indices[track] = markers
        entries = [_note_placement(c, to_beat if seconds else None) for c in originals]
        for index, entry in enumerate(entries):
            placement = originals[index]
            owner = placement in owners
            leaves = _branch_leaves(placement, track=note_tracks, source=owner) if standalone or entry is None else []
            single = (split_shared and len(leaves) == 1 and leaves[0].get("reference") in source_ids)
            local = standalone and _standalone(placement, leaves)
            if entry is None or local or single:
                if local or single or (len(leaves) > 1 and any(n.get("reference") for n in leaves)):
                    if owner:
                        for identifier in owners[placement]:
                            sources[identifier] = (track, index, seconds, placement)
                    # Detaching playStop references mutates the source XML on import.
                    refs = [(leaf, leaf.get("reference")) for leaf in leaves]
                    if any(not _intact_inline_window(leaf, to_beat if seconds and leaf is placement else None,
                                                     split=local or split_shared)
                           for leaf, key in refs if key is None):
                        branches.append(((track, index, placement), refs, seconds, None))
                        continue
                    tree = deepcopy(placement)
                    for events in tree.iter("Notes"):
                        events.clear()
                        events.tag = "InlineNotes"
                    branches.append(((track, index, placement), refs, seconds, tree))
                continue
            clip, parents = entry
            if clip.get("contentTimeUnit", "beats") != "beats" or "duration" not in clip.attrib:
                continue
            notes = clip.find("Notes")
            cursor = {k: clip.get(k) for k in sorted(_CURSORS) if k in clip.attrib}
            if notes is not None and notes.get("id") and not cursor and len(notes) and not parents:
                if notes.get("timeUnit", "beats") == "beats" and "track" not in notes.attrib:
                    end = Fraction(clip.get("duration"))
                    if seconds:
                        start = Fraction(clip.get("time"))
                        end = to_beat(start+end)-to_beat(start)
                    if all(Fraction(n.get("time")) + Fraction(n.get("duration")) <= end for n in notes):
                        sources[notes.get("id")] = (track, index, seconds, originals[index])
            elif clip.get("reference"):
                extra = {}
                if parents:
                    extra.update(parents=parents, offset=clip.get("time"))
                    if any(len(frame) == 3 for frame in parents):
                        extra["leafDuration"] = clip.get("duration")
                if seconds:
                    extra["targetUnit"] = "seconds"
                placements.append(((track, index, originals[index]), clip.get("reference"), cursor, extra))
    rows = [(sources[key], pos, key, cursor, extra)
            for pos, key, cursor, extra in placements if key in sources]
    for pos, leaves, seconds, tree in branches:
        bindings = {key: sources.get(key) for _, key in leaves if key is not None}
        extra = dict(branch=tree, _laneOrder=lane_order, _shells=shells, _partitions=partitions, targetUnit="seconds" if seconds else "beats")
        if pos[2] in owners:
            if pos[2].find("Notes") is not None:
                extra["sourceId"] = pos[2].find("Notes").get("id")
            else:
                # The outer placement can contain several independently referenced groups.
                extra["sourceLeaves"] = {leaf[0].get("id"): i for i, (leaf, ref) in enumerate(leaves)
                                         if ref is None and leaf[0].get("id")}
            extra["sourceUses"] = {key: references[key] for key in owners[pos[2]]}
        if pos[0] in tail_indices and ("sourceLeaves" in extra or source_ids.intersection(bindings)):
            extra["_markers"] = tail_indices.pop(pos[0])
        rows.append((bindings, pos, None, leaves, extra))
    return rows


def _inline_slot(leaf, spans, start, count):
    """Prefer the old full-visit encoding. Otherwise locate every uncut gate."""
    index, full = spans[leaf]
    direct = spans.get((leaf, "direct"))
    slot = ET.Element("InlineNotes", {k: v for k, v in leaf[0].attrib.items() if k != "id"})
    if direct and not direct[0][1]:
        # A direct first pass covers all gates by construction.
        index, full = direct[0][0], True
    elif direct:
        full = False
    if full and start <= index < start + count:
        slot.set("visit", str(index - start))
        return slot
    events = []
    for n in leaf[0]:
        onset = Fraction(n.get("time"))
        events.append((onset, onset + Fraction(n.get("duration"))))
    # resolve_notes sorts by clipped onset, retaining source order on ties.
    # Decimal seconds at tempo boundaries may miss a beat by a fraction of a tick.
    epsilon = Fraction(1, 10**13)
    picks = [None] * len(events)
    for index, left, length in direct or spans.get((leaf, "windows"), ()):
        if not start <= index < start + count or not 0 <= left < 10**12:
            return None
        right = left + length
        visible = sorted((max(left, a), i) for i, (a, b) in enumerate(events) if a < right and b > left)
        for ordinal, (_, i) in enumerate(visible):
            a, b = events[i]
            if picks[i] is None and left <= a + epsilon and b <= right + epsilon:
                picks[i] = ET.Element("Pick", visit=str(index - start), ordinal=str(ordinal),
                                      offset=beat(left.numerator, left.denominator))
    if not picks or None in picks:
        return None
    slot.extend(picks)
    return slot


def _read_picks(slot, visits, lookup, used, require, path):
    notes = ET.Element("Notes")
    selected = set()
    for pick in slot:
        attrs = pick.attrib
        require(pick.tag == "Pick" and not len(pick) and set(attrs) == {"visit", "ordinal", "offset"}
                and all(len(attrs[k]) <= 9 and attrs[k].isascii() and attrs[k].isdigit()
                        for k in ("visit", "ordinal"))
                and re.fullmatch(r"[0-9]{1,12}[.][0-9]{1,18}", attrs["offset"]),
                "invalid", "LAYOUT_NOTE_BRANCH", path)
        index, ordinal = int(attrs["visit"]), int(attrs["ordinal"])
        require(index < visits and index not in used and (index, ordinal) not in selected,
                "invalid", "LAYOUT_NOTE_POSITION", path)
        events = lookup(index)
        require(ordinal < len(events), "invalid", "LAYOUT_NOTE_POSITION", path)
        selected.add((index, ordinal))
        note = deepcopy(events[ordinal])
        onset = Fraction(note.get("time")) + Fraction(attrs["offset"])
        note.set("time", beat(onset.numerator, onset.denominator))
        notes.append(note)
    used.update(i for i, _ in selected)
    return notes


def _markers_fit(markers, padding, duration):
    """Never discard generated padding or extend the projected song."""
    end = max(start + length for _, start, length in markers)
    if not padding:
        return end < duration
    return end <= duration and len(padding) == 1 and any(m[1:] == padding[0] for m in markers)


_TAIL_BYTES = 65536


def _tail_json(attributes):
    return json.dumps(attributes, ensure_ascii=False, separators=(",", ":"), allow_nan=False).encode()


def _compact_tail_attributes(refs):
    """Only retry oversized snapshots. Bound total inflated bytes across rows."""
    remaining = _TAIL_BYTES
    for row in refs:
        if "tailAttributes" not in row:
            continue
        raw = _tail_json(row["tailAttributes"])
        if len(raw) > remaining:
            continue
        encoded = b64encode(zlib.compress(raw)).decode("ascii")
        if len(encoded) + 6 < len(json.dumps(row["tailAttributes"], separators=(",", ":"))):
            row["tailAttributesZlib"] = encoded
            del row["tailAttributes"]
            remaining -= len(raw)


def _fit_tail_attributes(snapshot, warn):
    """Prefer the previous wire form, then share identical marker attributes."""
    refs = [*snapshot.get("noteReferences", []), *snapshot.get("noteMarkers", {}).values()]
    original = [(row, row["tailAttributes"]) for row in refs if "tailAttributes" in row]
    if not original or len(json.dumps(snapshot, separators=(",", ":")).encode()) <= 16384:
        return
    _compact_tail_attributes(refs)
    if len(json.dumps(snapshot, separators=(",", ":")).encode()) <= 16384:
        return

    for row, attrs in original:
        row.pop("tailAttributesZlib", None)
        unique, lookup, indices = [], {}, []
        for item in attrs:
            key = (item.get("name"), item.get("enable"))
            if key not in lookup:
                lookup[key] = len(unique)
                unique.append(item)
            indices.append(lookup[key])
        if len(unique) < len(attrs):
            row["tailAttributeIndices"] = indices
            row["tailAttributes"] = unique
        else:
            row["tailAttributes"] = attrs
    _compact_tail_attributes(refs)
    if len(json.dumps(snapshot, separators=(",", ":")).encode()) <= 16384:
        return

    # The flags are useful even when a set of distinct names cannot fit.
    warn("LAYOUT_UNAVAILABLE", "/project/Arrangement")
    for row, attrs in original:
        row.pop("tailAttributeIndices", None)
        row.pop("tailAttributesZlib", None)
        flags = [{"enable": item["enable"]} if "enable" in item else {} for item in attrs]
        if any(flags):
            row["tailAttributes"] = flags
        else:
            row.pop("tailAttributes", None)
    _compact_tail_attributes(refs)
    if len(json.dumps(snapshot, separators=(",", ":")).encode()) > 16384:
        for row, _ in original:
            row.pop("tailAttributes", None)
            row.pop("tailAttributesZlib", None)


def _expand_tail_attributes(value, remaining, require, path):
    """Accept one complete zlib stream containing compact UTF-8 JSON."""
    require(isinstance(value, str), "invalid", "LAYOUT_TAIL_ATTRIBUTES", path)
    try:
        decoder = zlib.decompressobj()
        raw = decoder.decompress(b64decode(value, validate=True), remaining + 1)
        if len(raw) > remaining:
            require(False, "limit", "LAYOUT_TAIL_ATTRIBUTES", path)
        if not decoder.eof or decoder.unused_data or decoder.unconsumed_tail:
            raise ValueError
        attrs = json.loads(raw.decode("utf-8"))
        if _tail_json(attrs) != raw:
            raise ValueError
    except (ValueError, RecursionError, zlib.error):
        require(False, "invalid", "LAYOUT_TAIL_ATTRIBUTES", path)
    return attrs, remaining - len(raw)


def _describe_markers(extra, captured, clips, report, duration):
    markers = [item for item, _ in captured]
    attributes = [attrs for _, attrs in captured]
    padding = [_marker_ticks(c[1], report["ppq"]) for c in clips if not c[2]]
    if not markers or not _markers_fit(markers, padding, duration):
        return False
    if len(markers) == 1:
        # Retain the single-marker wire format for older consumers.
        extra["tailIndex"] = markers[0][0]
        if not padding:
            extra["tailTicks"] = markers[0][1:]
    else:
        extra["tailMarkers"] = markers
    if any(attributes) and ("tailIndex" in extra or "tailMarkers" in extra):
        extra["tailAttributes"] = attributes
    return True


def describe_local_markers(local, regular, report, warn, projected, duration):
    if not local:
        return
    groups = _projected_clips(projected["project"], regular)
    entries = {}
    for track, (markers, partition, layout, curves, clock) in local.items():
        if track not in regular or regular[track][1]:
            continue
        clips = groups[track][2]
        notes = [c for c in clips if c[2]]
        row = {}
        if (not partition or _note_partition(notes, report["ppq"]) != partition
                or (not markers and len(notes) != len(clips))
                or (markers and not _describe_markers(row, markers, clips, report, duration))):
            warn("LAYOUT_UNAVAILABLE", "/project/Arrangement")
            continue
        if layout:
            row["localGroups"] = layout
            if curves:
                row["localCurves"] = curves
            if clock == "seconds":
                row["localLaneSeconds"] = True
        entries[regular[track][0]] = row
    if not entries:
        return
    snapshot = deepcopy(report.get("audioLayoutSnapshot", dict(sourceSha256=report["outputSha256"], groups={})))
    snapshot["noteMarkers"] = entries
    # Previously fitted reference rows can already consume the inflation
    # budget. Never re-encode or drop their metadata to fit another lane.
    if "noteReferences" not in snapshot:
        _fit_tail_attributes(snapshot, warn)
    if len(json.dumps(snapshot, separators=(",", ":")).encode()) <= 16384:
        report["audioLayoutSnapshot"] = snapshot
    else:
        warn("LAYOUT_UNAVAILABLE", "/project/Arrangement")


def describe_note_references(rows, regular, report, warn, note_spans, projected, duration):
    if not rows:
        return
    refs = []
    projected_groups = None
    uses = Counter()
    loop_sources = {placement for _, (_, _, placement), _, _, extra in rows if "sourceUses" in extra}
    # Count earlier fully routed parents on the same track as extra positions.
    # This keeps every source binding distinct even when no local notes intervene.
    gaps = {}
    preceding = Counter()
    for _, (track, _, clip), _, _, extra in rows:
        routes = note_spans.get((clip, "routes"))
        if routes:
            start, count = note_spans[clip]
            if count == sum(n for _, _, n in routes):
                if preceding[track]:
                    extra["gapOffset"] = preceding[track]
                gaps[clip] = -1 - start - preceding[track]
                preceding[track] += 1
    for origin, (target, j, placement), key, cursor, extra in rows:
        j, count = note_spans.get(placement, (j, 1))
        if key is None:
            bindings = {}
            for identifier, binding in origin.items():
                if binding is None:
                    break
                source, index, seconds, original = binding
                index, size = note_spans.get(original, (index, 1))
                if (size != 1 and original not in loop_sources) or source not in regular or regular[source][1]:
                    break
                bindings[identifier] = [regular[source][0], gaps.get(original, index), "seconds" if seconds else "beats"]
            if (extra["branch"] is None or target not in regular or regular[target][1] or len(bindings) != len(origin)
                    or not count or not all(leaf in note_spans for leaf, _ in cursor)):
                warn("LAYOUT_UNAVAILABLE", "/project/Arrangement")
                continue
            if "_markers" in extra:
                if projected_groups is None:
                    projected_groups = _projected_clips(projected["project"], regular)
                captured = extra.pop("_markers") or []
                if not _describe_markers(extra, captured, projected_groups[target][2], report, duration):
                    warn("LAYOUT_UNAVAILABLE", "/project/Arrangement")
            inline = [_inline_slot(leaf, note_spans, j, count) for leaf, ref in cursor if ref is None]
            if None in inline:
                warn("LAYOUT_UNAVAILABLE", "/project/Arrangement")
                continue
            for slot, source in zip(extra["branch"].iter("InlineNotes"), inline, strict=True):
                slot.attrib.update(source.attrib)
                slot.extend(source)
            tracks = {target: regular[target][0]}
            lane_order = extra.pop("_laneOrder")
            shells = extra.pop("_shells")
            partitions = extra.pop("_partitions")
            routes = note_spans.get((placement, "routes"), [])
            if routes:
                if (not extra.get("splitWindows") or sum(n for _, _, n in routes) > count
                        or any(t == target or t not in lane_order or t not in regular or regular[t][1] for t, _, _ in routes)):
                    warn("LAYOUT_UNAVAILABLE", "/project/Arrangement")
                    continue
                tracks.update((t, regular[t][0]) for t, _, _ in routes)
                extra["routes"] = [[tracks[t], start, n] for t, start, n in routes]
                extra["routeOrder"] = [lane_order[t] for t in tracks]
                extra["arrangementOrder"] = True
                empty = {tracks[t]: shells[t] for t, _, _ in routes if t in shells}
                if empty:
                    extra["routeLanes"] = empty
                grouped = {tracks[t]: partitions[t] for t, _, _ in routes if t in partitions}
                if grouped:
                    extra["routeGroups"] = grouped
            if any(g.get("track") not in tracks for g in extra["branch"].iter() if "track" in g.attrib):
                warn("LAYOUT_UNAVAILABLE", "/project/Arrangement")
                continue
            uses.update(ref for _, ref in cursor if ref is not None)
            _rebind_note_groups(extra["branch"], tracks)
            extra["branch"] = archive.tree(extra["branch"])
            refs.append(dict(target=[regular[target][0], gaps.get(placement, j)], visits=count, bindings=bindings, **extra))
            continue
        source, i, seconds, original = origin
        i, source_count = note_spans.get(original, (i, 1))
        if ((source_count != 1 and original not in loop_sources) or not count
                or (count > 1 and "leafDuration" not in extra)):
            warn("LAYOUT_UNAVAILABLE", "/project/Arrangement")
            continue
        if "leafDuration" in extra:
            extra["visits"] = count
        if source not in regular or target not in regular or regular[source][1] or regular[target][1]:
            continue
        if seconds:
            extra["sourceUnit"] = "seconds"
        refs.append(dict(source=[regular[source][0], gaps.get(original, i)], target=[regular[target][0], j],
                         id=key, cursor=cursor, **extra))
    if loop_sources:
        uses.update(r["id"] for r in refs if "id" in r)
        for row in refs:
            if any(uses[k] != count for k, count in row.pop("sourceUses", {}).items()):
                warn("LAYOUT_UNAVAILABLE", "/project/Arrangement")
                return
    if not refs:
        return
    snapshot = dict(report.get("audioLayoutSnapshot", dict(sourceSha256=report["outputSha256"], groups={})))
    snapshot["noteReferences"] = refs
    _fit_tail_attributes(snapshot, warn)
    if len(json.dumps(snapshot, separators=(",", ":")).encode()) <= 16384:
        report["audioLayoutSnapshot"] = snapshot
    else:
        warn("LAYOUT_UNAVAILABLE", "/project/Arrangement")


def _restore_destination_groups(lane, layout, ppq, require, path):
    groups = lane.findall("Clips")
    curves = lane.findall("Points")
    require(len(groups) == 1 and len(lane) == 1 + len(curves) and not groups[0].attrib,
            "unsupported", "LAYOUT_NOTE_GROUP", path)
    clips = groups[0]
    parts, children = [], []
    offset = point = 0
    for item in layout:
        if item is None:
            require(point < len(curves), "invalid", "LAYOUT_NOTE_GROUP", path)
            children.append(curves[point])
            point += 1
            continue
        require(isinstance(item, list) and len(item) == 3 and type(item[2]) is bool
                and isinstance(item[0], str) and item[0].isascii() and item[0].isdigit()
                and len(item[0]) <= 9 and not item[0].startswith("0") and isinstance(item[1], str),
                "invalid", "LAYOUT_NOTE_GROUP", path)
        parts.append(ET.Element("NoteGroup", count=item[0], sha256=item[1]))
        group = ET.Element("Clips", {"timeUnit": "beats"} if item[2] else {})
        end = offset + int(item[0])
        group.extend(clips[offset:end])
        children.append(group)
        offset = end
    require(point == len(curves) and len(parts) >= 2 and _partition_matches(parts, clips, ppq),
            "unsupported", "LAYOUT_NOTE_GROUP", path)
    lane[:] = children


def _restore_note_references(rows, root, strips, targets, ppq, require, path, decode, song_end, local_markers):
    lanes = {l.get("track"): l for l in root.findall("Arrangement/Lanes/Lanes")}
    clips = {}
    for key, (track, _) in strips.items():
        if key not in targets and track in lanes:
            clips[key] = [c for c in lanes[track].findall("Clips/Clip") if c.find("Notes") is not None]

    anchors = {}
    offsets = {}
    for row in rows:
        if not isinstance(row, dict) or not row.get("routes") or row.get("arrangementOrder") is not True:
            continue
        pos = row.get("target")
        if isinstance(pos, list) and len(pos) == 2 and type(pos[1]) is int and pos[1] < 0:
            channel, index = pos
            offset = row.get("gapOffset", 0)
            require(isinstance(channel, str) and channel in clips and type(offset) is int
                    and ("gapOffset" not in row or offset > 0)
                    and 0 <= -1-index-offset <= len(clips[channel]) and (channel, index) not in anchors,
                    "invalid", "LAYOUT_NOTE_POSITION", path)
            anchors[channel, index] = ET.Element("Clip")
            offsets[channel, index] = offset

    # Earlier snapshots used only distinct gaps and omitted offsets throughout.
    numbered = {channel for (channel, _), offset in offsets.items() if offset}
    preceding = Counter()
    for channel, index in sorted(anchors, reverse=True):
        if channel in numbered:
            require(offsets[channel, index] == preceding[channel], "invalid", "LAYOUT_NOTE_POSITION", path)
            preceding[channel] += 1

    def lookup(pos):
        if (isinstance(pos, list) and len(pos) == 2 and isinstance(pos[0], str)
                and type(pos[1]) is int and tuple(pos) in anchors):
            return anchors[tuple(pos)]
        require(isinstance(pos, list) and len(pos) == 2 and isinstance(pos[0], str)
                and pos[0] in clips and type(pos[1]) is int and 0 <= pos[1] < len(clips[pos[0]]),
                "invalid", "LAYOUT_NOTE_POSITION", path)
        clip = clips[pos[0]][pos[1]]
        require(not _CURSORS.intersection(clip.attrib), "unsupported", "LAYOUT_NOTE_CONFLICT", path)
        return clip

    sources, destinations, clocks, consumed = {}, {}, {}, set()
    trees = {}
    loop_sources = {}
    tail_indices = {}
    tail_attributes = {}
    tail_budget = _TAIL_BYTES
    linked = set()
    lane_order = {}
    route_lanes, route_groups = {}, {}
    for row in rows:
        if not isinstance(row, dict):
            continue
        if "sourceLeaves" in row:
            require(isinstance(row["sourceLeaves"], dict) and row["sourceLeaves"]
                    and "sourceId" not in row, "invalid", "LAYOUT_NOTE_BRANCH", path)
        keys = [row["sourceId"]] if "sourceId" in row else row.get("sourceLeaves", {})
        for key in keys:
            require(isinstance(key, str) and key and key not in loop_sources and "branch" in row,
                    "invalid", "LAYOUT_NOTE_BRANCH", path)
            loop_sources[key] = lookup(row.get("target"))

    def bind(pos, unit, identifier=None):
        clip = lookup(pos)
        require(unit in ("beats", "seconds") and clocks.setdefault(pos[0], unit) == unit,
                "invalid", "LAYOUT_NOTE_CLOCK", path)
        if identifier in loop_sources:
            require(clip is loop_sources[identifier], "unsupported", "LAYOUT_NOTE_CONFLICT", path)
            linked.add(identifier)
        elif identifier is not None:
            require(clip not in consumed and sources.setdefault(clip, identifier) == identifier,
                    "unsupported", "LAYOUT_NOTE_CONFLICT", path)
        return clip

    def read_markers(channel, row):
        nonlocal tail_budget
        if "tailMarkers" in row:
            markers = row["tailMarkers"]
            require(isinstance(markers, list) and len(markers) >= 2 and channel not in tail_indices
                    and "tailTicks" not in row and "tailIndex" not in row,
                    "invalid", "LAYOUT_NOTE_POSITION", path)
            previous = -1
            for item in markers:
                require(isinstance(item, list) and len(item) == 3 and all(type(t) is int for t in item)
                        and item[0] > previous and item[1] >= 0 and item[2] > 0 and sum(item[1:]) <= song_end,
                        "invalid", "LAYOUT_NOTE_POSITION", path)
                previous = item[0]
            tail_indices[channel] = markers
        if "tailTicks" in row:
            ticks = row["tailTicks"]
            require("tailIndex" in row and isinstance(ticks, list) and len(ticks) == 2
                    and all(type(t) is int for t in ticks) and ticks[0] >= 0
                    and ticks[1] > 0 and sum(ticks) < song_end,
                    "invalid", "LAYOUT_NOTE_POSITION", path)
        if "tailIndex" in row:
            require(type(row["tailIndex"]) is int
                    and channel not in tail_indices, "invalid", "LAYOUT_NOTE_POSITION", path)
            tail_indices[channel] = [[row["tailIndex"], *row.get("tailTicks", [])]]
        if "tailAttributeIndices" in row:
            require("tailMarkers" in row and ("tailAttributes" in row or "tailAttributesZlib" in row),
                    "invalid", "LAYOUT_TAIL_ATTRIBUTES", path)
        if "tailAttributes" in row or "tailAttributesZlib" in row:
            if "tailAttributesZlib" in row:
                require("tailAttributes" not in row, "invalid", "LAYOUT_TAIL_ATTRIBUTES", path)
                attributes, tail_budget = _expand_tail_attributes(
                    row["tailAttributesZlib"], tail_budget, require, path)
            else:
                attributes = row["tailAttributes"]
            require(("tailIndex" in row or "tailMarkers" in row) and isinstance(attributes, list)
                    and any(attributes), "invalid", "LAYOUT_TAIL_ATTRIBUTES", path)
            count = len(tail_indices[channel])
            if "tailAttributeIndices" in row:
                indices = row["tailAttributeIndices"]
                require(isinstance(indices, list) and len(indices) == count and len(attributes) < count
                        and all(type(i) is int and 0 <= i < len(attributes) for i in indices)
                        and len(set(indices)) == len(attributes),
                        "invalid", "LAYOUT_TAIL_ATTRIBUTES", path)
            else:
                require(len(attributes) == count, "invalid", "LAYOUT_TAIL_ATTRIBUTES", path)
            for attrs in attributes:
                require(isinstance(attrs, dict) and set(attrs) <= {"name", "enable"}
                        and attrs.get("enable", "true") in ("true", "false")
                        and isinstance(attrs.get("name", ""), str) and len(attrs.get("name", "")) <= 1024
                        and not re.search(r"[\x00-\x08\x0b\x0c\x0e-\x1f\ud800-\udfff\ufffe\uffff]", attrs.get("name", "")),
                        "invalid", "LAYOUT_TAIL_ATTRIBUTES", path)
            # Validate each value once, then share it until writing the XML.
            tail_attributes[channel] = ([attributes[i] for i in indices]
                                        if "tailAttributeIndices" in row else attributes)

    for row in rows:
        require(isinstance(row, dict), "invalid", "LAYOUT_NOTE_REFERENCE", path)
        visits = None
        if "branch" in row:
            require(set(row) - {"splitWindows", "sourceId", "sourceLeaves", "tailIndex", "tailTicks", "tailMarkers", "tailAttributes", "tailAttributesZlib", "tailAttributeIndices", "routes", "routeOrder", "arrangementOrder", "gapOffset", "routeLanes", "routeGroups"} == {"branch", "bindings", "target", "targetUnit", "visits"}
                    and row.get("splitWindows", True) is True
                    and type(row["visits"]) is int and row["visits"] > 0 and isinstance(row["bindings"], dict),
                    "invalid", "LAYOUT_NOTE_BRANCH", path)
            tree = decode(row["branch"])
            target = bind(row["target"], row["targetUnit"])
            channel, start = row["target"]
            tracks = {channel: strips[channel][0]}
            routes = row.get("routes", [])
            require(isinstance(routes, list) and ("routes" not in row or routes and row.get("splitWindows")),
                    "invalid", "LAYOUT_NOTE_POSITION", path)
            local = row["visits"]
            for route in routes:
                require(isinstance(route, list) and len(route) == 3 and isinstance(route[0], str)
                        and route[0] in clips and route[0] not in tracks and type(route[1]) is int
                        and type(route[2]) is int and route[1] >= 0 and route[2] > 0
                        and sum(route[1:]) <= len(clips[route[0]]), "invalid", "LAYOUT_NOTE_POSITION", path)
                dest, offset, size = route
                tracks[dest] = strips[dest][0]
                local -= size
            require("arrangementOrder" not in row or (routes and row["arrangementOrder"] is True),
                    "invalid", "LAYOUT_NOTE_POSITION", path)
            shells = row.get("routeLanes", {})
            require(isinstance(shells, dict) and ("routeLanes" not in row or
                    (shells and row.get("arrangementOrder") and set(shells) <= set(tracks) - {channel})),
                    "invalid", "LAYOUT_NOTE_POSITION", path)
            groups = row.get("routeGroups", {})
            require(isinstance(groups, dict) and ("routeGroups" not in row or
                    (groups and row.get("arrangementOrder") and set(groups) <= set(tracks) - {channel} - set(shells))),
                    "invalid", "LAYOUT_NOTE_GROUP", path)
            for dest, _, _ in routes:
                layout = groups.get(dest)
                require((dest not in groups or isinstance(layout, list))
                        and route_groups.setdefault(tracks[dest], layout) == layout,
                        "invalid", "LAYOUT_NOTE_GROUP", path)
                state = shells.get(dest, "clips")
                require(state in ("empty", "absent", "curves", "clips") and (dest not in shells or state != "clips")
                        and route_lanes.setdefault(tracks[dest], state) == state,
                        "invalid", "LAYOUT_NOTE_POSITION", path)
            order = row.get("routeOrder", [])
            require(isinstance(order, list) and ("routeOrder" in row) == bool(routes)
                    and (not routes or len(order) == len(tracks)), "invalid", "LAYOUT_NOTE_POSITION", path)
            for track_id, rank in zip(tracks.values(), order):
                require(type(rank) is int and rank >= 0 and lane_order.setdefault(track_id, rank) == rank,
                        "invalid", "LAYOUT_NOTE_POSITION", path)
            if start < 0:
                require(local == 0, "invalid", "LAYOUT_NOTE_POSITION", path)
                start = -1 - start - offsets[channel, start]
            else:
                require("gapOffset" not in row and 0 < local <= len(clips[channel]) - start, "invalid", "LAYOUT_NOTE_POSITION", path)
            visits = clips[channel][start:start + local]
            for dest, offset, size in routes:
                visits.extend(clips[dest][offset:offset + size])
            leaves = _branch_leaves(tree, track=tracks, slots=True)
            local = row.get("splitWindows") and _standalone(tree, leaves)
            single = (row.get("splitWindows") and len(leaves) == 1 and leaves[0].get("reference") in loop_sources)
            if "sourceId" in row:
                require(local and leaves == [tree] and "loopStart" in tree.attrib,
                        "unsupported", "LAYOUT_NOTE_BRANCH", path)
            require((local or single or (len(leaves) > 1 and row["bindings"]))
                    and {n.get("reference") for n in leaves if n.get("reference")} == set(row["bindings"]),
                    "unsupported", "LAYOUT_NOTE_BRANCH", path)
            for key, binding in row["bindings"].items():
                require(isinstance(binding, list) and len(binding) == 3, "invalid", "LAYOUT_NOTE_BRANCH", path)
                bind(binding[:2], binding[2], key)
            _rebind_note_groups(tree, tracks)
            read_markers(channel, row)
            used = set()
            for leaf in leaves:
                if leaf.get("reference"):
                    continue
                slot = leaf[0]
                unit = slot.attrib.pop("timeUnit", None)
                require(unit in (None, "beats"), "invalid", "LAYOUT_NOTE_BRANCH", path)
                if len(slot) and not slot.attrib:
                    leaf[0] = _read_picks(slot, row["visits"],
                                          lambda i: visits[i].find("Notes"),
                                          used, require, path)
                    if unit:
                        leaf[0].set("timeUnit", unit)
                    continue
                value = slot.get("visit", "")
                require(not len(slot) and set(slot.attrib) == {"visit"} and len(value) <= 9
                        and value.isascii() and value.isdigit() and str(int(value)) == value,
                        "invalid", "LAYOUT_NOTE_BRANCH", path)
                index = int(value)
                require(index < row["visits"] and index not in used, "invalid", "LAYOUT_NOTE_POSITION", path)
                used.add(index)
                leaf[0] = deepcopy(visits[index].find("Notes"))
                if unit:
                    leaf[0].set("timeUnit", unit)
            if "sourceId" in row:
                tree[0].set("id", row["sourceId"])
            if "sourceLeaves" in row:
                require(_note_container(tree) and row.get("splitWindows") is True,
                        "unsupported", "LAYOUT_NOTE_BRANCH", path)
                for identifier, index in row["sourceLeaves"].items():
                    require(type(index) is int and 0 <= index < len(leaves)
                            and leaves[index].find("Notes") is not None and "id" not in leaves[index][0].attrib,
                            "invalid", "LAYOUT_NOTE_POSITION", path)
                    leaves[index][0].set("id", identifier)
            trees[target] = tree
        else:
            require(set(row) - {"parents", "offset", "sourceUnit", "targetUnit", "visits", "leafDuration"}
                    == {"source", "target", "id", "cursor"}
                    and isinstance(row["id"], str) and row["id"] and isinstance(row["cursor"], dict)
                    and set(row["cursor"]) <= _CURSORS and all(isinstance(v, str) for v in row["cursor"].values()),
                    "invalid", "LAYOUT_NOTE_REFERENCE", path)
            bind(row["source"], row.get("sourceUnit", "beats"), row["id"])
            target = bind(row["target"], row.get("targetUnit", "beats"))
        if "branch" not in row and {"parents", "offset", "visits", "leafDuration"}.intersection(row):
            parents = row.get("parents")
            require(isinstance(parents, list) and 1 <= len(parents) <= 8
                    and isinstance(row.get("offset"), str)
                    and all(isinstance(pair, list) and len(pair) in (2, 3)
                            and all(isinstance(v, str) for v in pair[:2])
                            and (len(pair) == 2 or (isinstance(pair[2], dict)
                                 and set(pair[2]) <= {"playStart", "loopStart", "loopEnd"}
                                 and all(isinstance(v, str) for v in pair[2].values()))) for pair in parents),
                    "invalid", "LAYOUT_NOTE_PARENT", path)
            windowed = any(len(pair) == 3 for pair in parents)
            require(windowed == ("visits" in row) == ("leafDuration" in row)
                    and (not windowed or (type(row["visits"]) is int and row["visits"] > 0
                                         and isinstance(row["leafDuration"], str))),
                    "invalid", "LAYOUT_NOTE_PARENT", path)
        channel, start = row["target"]
        if visits is None:
            require(start >= 0, "invalid", "LAYOUT_NOTE_POSITION", path)
            end = start + row.get("visits", 1)
            require(end <= len(clips[channel]), "invalid", "LAYOUT_NOTE_POSITION", path)
            visits = clips[channel][start:end]
        for visit in visits:
            require(visit not in consumed and visit not in sources
                    and not _CURSORS.intersection(visit.attrib), "unsupported", "LAYOUT_NOTE_CONFLICT", path)
            consumed.add(visit)
        destinations[target] = row
    require(linked == set(loop_sources), "unsupported", "LAYOUT_NOTE_CONFLICT", path)
    require(len(set(sources.values())) == len(sources), "unsupported", "LAYOUT_NOTE_CONFLICT", path)

    def signature(clip):
        result = []
        for n in (clip, *clip.findall("Notes/Note")):
            ticks = []
            for name in ("time", "duration"):
                tick = Fraction(n.get(name))*ppq
                require(abs(round(tick)-tick) <= Fraction(1, 10**6), "unsupported", "LAYOUT_NOTE_REPLAY", path)
                ticks.append(round(tick))
            attrs = {k: v for k, v in n.attrib.items() if k not in ("time", "duration", "contentTimeUnit")}
            if n is clip:
                attrs.setdefault("enable", "true")
            result.append((ticks, attrs))
        return result

    for row in rows:
        for dest, _, _ in row.get("routes", []):
            clocks.setdefault(dest, "beats")
    for channel, row in local_markers.items():
        require(channel in clips and clips[channel] and channel not in clocks and isinstance(row, dict)
                and set(row) <= {"tailIndex", "tailTicks", "tailMarkers", "tailAttributes",
                                 "tailAttributesZlib", "tailAttributeIndices", "localGroups", "localCurves",
                                 "localLaneSeconds"}
                and ("localLaneSeconds" not in row or ("localGroups" in row and row["localLaneSeconds"] is True))
                and ("localCurves" not in row or "localGroups" in row)
                and ("tailIndex" in row or "tailMarkers" in row
                     or set(row) - {"localCurves", "localLaneSeconds"} == {"localGroups"}),
                "invalid", "LAYOUT_NOTE_POSITION", path)
        if "localGroups" in row:
            layout = row["localGroups"]
            require(isinstance(layout, list) and layout
                    and all(_valid_local_group(item, "localLaneSeconds" in row) for item in layout)
                    and (len(layout) >= 2 or "localCurves" in row or len(layout[0]) >= 3),
                    "invalid", "LAYOUT_NOTE_GROUP", path)
        if "localCurves" in row:
            slots = row["localCurves"]
            require(isinstance(slots, list) and 1 <= len(slots) <= 2, "invalid", "LAYOUT_NOTE_CURVE", path)
            previous = -1
            for item in slots:
                require(isinstance(item, list) and len(item) == 3 and type(item[0]) is int
                        and previous < item[0] < len(layout) + len(slots)
                        and item[1] in ("normalized", "decibel")
                        and (type(item[2]) is bool or item[2] == "seconds"),
                        "invalid", "LAYOUT_NOTE_CURVE", path)
                previous = item[0]
        if "tailIndex" in row or "tailMarkers" in row:
            read_markers(channel, row)
        clocks[channel] = "beats"
    expected = {strips[key][0]: [signature(c) for c in clips[key]] for key in clocks}
    # Insert parents before collapsing visits. Empty end markers stay last.
    for (channel, index), anchor in sorted(anchors.items()):
        group = lanes[strips[channel][0]].find("Clips")
        require(group is not None and anchor in trees, "unsupported", "LAYOUT_NOTE_POSITION", path)
        group.insert(-1 - index - offsets[channel, index], anchor)
    # Preserve the entire expanded signature, then collapse only the recorded visits.
    to_beat, seconds = archive.step_clock(root)
    redundant = consumed.difference(destinations)
    for key in clocks:
        group = lanes[strips[key][0]].find("Clips")
        group[:] = [c for c in group if c not in redundant]
        if key in tail_indices:
            markers = [c for c in group if not len(c) and c not in trees]
            entries = tail_indices[key]
            if len(entries[0]) == 1:
                # Legacy snapshots only reposition generated padding.
                require(len(markers) == 1, "unsupported", "LAYOUT_NOTE_POSITION", path)
            else:
                padding = [_marker_ticks(c.attrib, ppq) for c in markers]
                require(_markers_fit(entries, padding, song_end), "unsupported", "LAYOUT_NOTE_POSITION", path)
            for marker in markers:
                group.remove(marker)
            for ordinal, (index, *ticks) in enumerate(entries):
                require(0 <= index <= len(group) and (clocks[key] == "beats" or index == len(group)),
                        "unsupported", "LAYOUT_NOTE_POSITION", path)
                marker = (ET.Element("Clip", time=beat(ticks[0], ppq), duration=beat(ticks[1], ppq))
                          if ticks else markers[0])
                if key in tail_attributes:
                    marker.attrib.update(tail_attributes[key][ordinal])
                group.insert(index, marker)
        layout = local_markers.get(key, {}).get("localGroups")
        if layout:
            # Boundaries count all children, including the restored empty clips.
            require(sum(item[0] for item in layout) == len(group),
                    "unsupported", "LAYOUT_NOTE_GROUP", path)
            lane = lanes[strips[key][0]]
            start = 0
            groups = []
            lane_seconds = local_markers[key].get("localLaneSeconds", False)
            if lane_seconds:
                lane.set("timeUnit", "seconds")
            for size, explicit, *content in layout:
                unit = "seconds" if content else "beats"
                child = ET.Element("Clips", {"timeUnit": unit} if explicit else {})
                child.extend(group[start:start + size])
                if content:
                    empty = [c for c in child if not len(c)]
                    sounding = [c for c in child if len(c)]
                    require(len(empty) == (content[1] if len(content) == 2 else 0)
                            and all(c.find("Notes/Note") is not None for c in sounding),
                            "unsupported", "LAYOUT_NOTE_GROUP", path)
                    _map_local_positions(empty, seconds)
                    units = content[0] if isinstance(content[0], list) else [content[0]] * len(sounding)
                    for clip, clock in zip(sounding, units, strict=True):
                        require(_map_local_clip(clip, clock, seconds, ppq, to_seconds=True),
                                "unsupported", "LAYOUT_NOTE_GROUP", path)
                        clip.set("contentTimeUnit", clock)
                groups.append(child)
                start += size
            slots = local_markers[key].get("localCurves")
            if slots:
                # Reuse only curves generated from the bound session. Never
                # accept point values or parameter bindings from the snapshot.
                curves = lane.findall("Points")
                require(len(curves) == len(slots) and len(lane) == len(curves) + 1,
                        "unsupported", "LAYOUT_NOTE_CURVE", path)
                for curve, (index, unit, explicit) in zip(curves, slots):
                    require(curve.get("unit") == unit and curve.get("timeUnit") == "beats",
                            "unsupported", "LAYOUT_NOTE_CURVE", path)
                    if explicit == "seconds" or (lane_seconds and not explicit):
                        curve.set("timeUnit", "seconds")
                        for point in curve.findall("RealPoint"):
                            at = Fraction(point.get("time"))
                            time = seconds(at)
                            value = beat(time.numerator, time.denominator)
                            require(round(to_beat(Fraction(value)) * ppq) == round(at * ppq),
                                    "unsupported", "LAYOUT_NOTE_CURVE", path)
                            point.set("time", value)
                    if not explicit:
                        del curve.attrib["timeUnit"]
                    groups.insert(index, curve)
                lane[:] = groups
            else:
                index = list(lane).index(group)
                lane[index:index + 1] = groups
    for key, unit in clocks.items():
        if unit != "seconds":
            continue
        lane = lanes[strips[key][0]]
        group = lane.find("Clips")
        group.set("timeUnit", "seconds")
        # Empty end markers have no content clock. Keep them on a beat list.
        markers = [c for c in group if not len(c) and c not in trees]
        if markers:
            group[:] = [c for c in group if len(c) or c in trees]
            ET.SubElement(lane, "Clips", timeUnit="beats").extend(markers)
        for clip in group:
            if clip in trees or destinations.get(clip, {}).get("parents"):
                # The parent already carries its original seconds. The leaf stays in beats.
                continue
            at = Fraction(clip.get("time"))
            end = at + Fraction(clip.get("duration"))
            start = seconds(at)
            length = seconds(end)-start
            clip.attrib.update(time=beat(start.numerator, start.denominator),
                               duration=beat(length.numerator, length.denominator), contentTimeUnit="beats")
    for source, key in sources.items():
        source.find("Notes").set("id", key)
    for target, row in destinations.items():
        if target in trees:
            tree = trees[target]
            target.attrib = tree.attrib
            target[:] = list(tree)
            continue
        target[:] = []
        target.set("reference", row["id"])
        target.attrib.update(row["cursor"])
        if "parents" in row:
            leaf = deepcopy(target)
            leaf.set("time", row["offset"])
            if "leafDuration" in row:
                leaf.set("duration", row["leafDuration"])
            target.clear()
            current = target
            for index, frame in enumerate(row["parents"]):
                at, duration = frame[:2]
                if len(frame) == 3:
                    current.attrib.update(frame[2])
                current.attrib.update(time=at, duration=duration, contentTimeUnit="beats")
                group = ET.SubElement(current, "Clips", timeUnit="beats")
                if index+1 < len(row["parents"]):
                    current = ET.SubElement(group, "Clip")
            group.append(leaf)

    if lane_order:
        # Native readers visit routed and local clips in arrangement order.
        # Move only participating lanes, never tracks in Structure or mixer strips.
        arrangement = root.find("Arrangement/Lanes")
        indices = [i for i, lane in enumerate(arrangement) if lane.get("track") in lane_order]
        require(len(indices) == len(lane_order) == len(set(lane_order.values())),
                "invalid", "LAYOUT_NOTE_POSITION", path)
        for index, track in zip(indices, sorted(lane_order, key=lane_order.get)):
            arrangement[index] = lanes[track]
        for track, state in route_lanes.items():
            lane = lanes[track]
            if state == "clips":
                if route_groups[track] is not None:
                    _restore_destination_groups(lane, route_groups[track], ppq, require, path)
                continue
            if state == "curves":
                group = lane.find("Clips")
                require(group is not None and not len(group) and not group.attrib and len(lane) > 1
                        and all(n is group or n.tag == "Points" for n in lane),
                        "unsupported", "LAYOUT_NOTE_CONFLICT", path)
                lane.remove(group)
                continue
            # Never discard unrelated clips, end markers, automation or metadata.
            require(set(lane.attrib) == {"track"} and len(lane) == 1 and lane[0].tag == "Clips"
                    and not len(lane[0]) and not lane[0].attrib, "unsupported", "LAYOUT_NOTE_CONFLICT", path)
            if state == "absent":
                arrangement.remove(lane)
            else:
                lane.remove(lane[0])

    def verify(projected):
        # Use the actual normalized placement, including parent windows and tempo changes.
        probe = ET.Element("Project")
        probe.append(deepcopy(projected.find("Transport")))
        arrangement = ET.SubElement(probe, "Arrangement")
        selected = {}
        for lane in projected.findall("Arrangement/Lanes/Lanes"):
            key = lane.get("track")
            if key in expected:
                require(key not in selected, "unsupported", "LAYOUT_NOTE_REPLAY", path)
                selected[key] = deepcopy(lane)
                arrangement.append(selected[key])
        archive.resolve_notes({}, probe, require)
        for key, rows in expected.items():
            require(key in selected and [signature(c) for group in selected[key].iter("Clips") for c in group
                                         if c.find("Notes") is not None] == rows,
                    "unsupported", "LAYOUT_NOTE_REPLAY", path)
    positions = {(track, i): destinations[c] for track in expected
                 for i, c in enumerate(lanes[track].findall("Clips/Clip")) if c in trees}
    return verify, positions


def restore_layout(snapshot, data, root, model, targets, ppq, large, require, *, strips, duration, loop_snapshot=False, warp_snapshot=False):
    """Reproject the supplied grouping independently and compare every native and fitted window."""
    path = "/options/audioLayoutSnapshot"
    require(isinstance(snapshot, dict) and set(snapshot) - {"noteEnvelopes", "noteReferences", "noteMarkers"} == {"sourceSha256", "groups"}
            and isinstance(snapshot["groups"], dict)
            and ("noteEnvelopes" not in snapshot or
                 (isinstance(snapshot["noteEnvelopes"], dict) and snapshot["noteEnvelopes"]))
            and ("noteReferences" not in snapshot or
                 (isinstance(snapshot["noteReferences"], list) and snapshot["noteReferences"]))
            and ("noteMarkers" not in snapshot or
                 (isinstance(snapshot["noteMarkers"], dict) and snapshot["noteMarkers"]
                  and not set(snapshot["noteMarkers"]).intersection(snapshot.get("noteEnvelopes", {}))))
            and (snapshot["groups"] or snapshot.get("noteEnvelopes") or snapshot.get("noteReferences")
                 or snapshot.get("noteMarkers"))
            and len(json.dumps(snapshot, separators=(",", ":")).encode()) <= 16384,
            "invalid", "LAYOUT_SNAPSHOT", path)
    digest = snapshot["sourceSha256"]
    require(isinstance(digest, str) and len(digest) == 64 and all(c in "0123456789abcdef" for c in digest),
            "invalid", "LAYOUT_DIGEST", path)
    require(digest == sha256(data).hexdigest(), "stale", "LAYOUT_SOURCE", path+"/sourceSha256")

    def decode(item, depth=0):
        require(depth < 24 and isinstance(item, list) and len(item) == 3 and isinstance(item[0], str)
                and isinstance(item[1], dict) and all(isinstance(v, str) for v in item[1].values())
                and isinstance(item[2], list), "invalid", "LAYOUT_SNAPSHOT", path)
        node = ET.Element(item[0], item[1])
        node.extend(decode(x, depth+1) for x in item[2])
        return node

    def windows(project):
        clips = list(project.iter("Clip"))
        return {clips[w["clip"]]: w for w in archive.audio_windows(project, require)}

    def grid(value):
        require(abs(round(value)-value) <= Fraction(1, 10**6), "unsupported", "LAYOUT_GRID", path)
        return round(value)

    def signature(group, playback):
        rows = []
        for clip in group:
            warped = clip.find("Warps") is not None
            audio = clip.find("Warps/Audio" if warped else "Audio")
            require(audio is not None and clip.get("contentTimeUnit", "beats") == ("beats" if warped else "seconds")
                    and clip.get("fadeTimeUnit", "beats") == "beats" and group.get("timeUnit", "beats") == "beats",
                    "unsupported", "LAYOUT_CLIP", path)
            rate = int(audio.get("sampleRate"))
            start, length, fade_in, fade_out = (grid(Fraction(clip.get(k, "0")) * ppq)
                                                for k in ("time", "duration", "fadeInTime", "fadeOutTime"))
            window = playback[clip]
            if warped:
                # Compare each audible segment, including interior markers.
                check_warp(clip, require, path, False, split=True)
                parts = split_warp(clip, window, require, path)
                mode = audio.get("algorithm", "repitch")
            else:
                grid(Fraction(clip.get("playStart", "0")) * rate)
                parts = [window]
                mode = "native"
            edges = [start, *(grid(w["startBeat"] * ppq) for w in parts[1:]), start+length]
            for i, part in enumerate(parts):
                rows.append((audio.find("File").get("path"), rate, mode, clip.get("enable") != "false",
                             edges[i], edges[i+1]-edges[i], part["startFrame"], part["frameCount"],
                             fade_in if i == 0 else 0, fade_out if i == len(parts)-1 else 0))
        return rows

    def curves(lane):
        rows = []
        for curve in (c for group in outer_lanes(lane) for c in group.findall("Points")):
            points = []
            unit = curve.get("unit")
            for point in curve.findall("RealPoint"):
                value = float(point.get("value"))
                # Compare in session units, including the signed pan range.
                if unit == "normalized":
                    value = 2 * value - 1
                points.append((grid(Fraction(point.get("time")) * ppq), value,
                               point.get("interpolation", "linear")))
            rows.append((curve.find("Target").get("parameter"), unit, points))
        return sorted(rows)

    tracks = {t.get("id"): t for t in root.findall("Structure/Track")}
    checks, replaced = {}, set()
    arrangement = root.find("Arrangement/Lanes")
    expected_curves = curves(arrangement)
    generated = [(lane, c) for lane in arrangement.findall("Lanes") for c in lane.findall("Points")]

    def bind(original, lane, channel):
        outer = {t for group_node in outer_lanes(original) for t in group_node.findall("Points/Target")}
        for target in original.iter("Target"):
            role, sep, owner = target.get("parameter", "").partition("@")
            track = lane.get("track")
            if sep:
                require(target in outer and owner in strips and owner != channel,
                        "unsupported", "LAYOUT_TARGET", path)
                track = strips[owner][0]
            parameter = _lane_controls(tracks[track]).get(role)
            require(parameter is not None, "unsupported", "LAYOUT_TARGET", path)
            target.set("parameter", parameter)
            replaced.add(parameter)

    pending_groups = []
    envelopes = snapshot.get("noteEnvelopes", {})
    automation = bool(envelopes)
    by_track = {lane.get("track"): lane for lane in arrangement.findall("Lanes")}
    for channel, item in envelopes.items():
        require(channel in strips and channel not in targets and strips[channel][0] in by_track,
                "invalid", "LAYOUT_CHANNEL", path)
        original = decode(item)
        require(original.tag == "Lanes" and not original.attrib and _note_layout(original),
                "unsupported", "LAYOUT_ENVELOPE", path)
        lane = by_track[strips[channel][0]]
        bind(original, lane, channel)
        slots = original.findall(".//NoteGroup")
        if slots:
            pending_groups.append((lane, slots))
        lane.extend(list(original))
    playback = windows(root)
    for channel, item in snapshot["groups"].items():
        require(channel in targets, "invalid", "LAYOUT_CHANNEL", path)
        group = targets[channel]
        lane = next(l for l in root.findall("Arrangement/Lanes/Lanes") if group in l)
        original = decode(item)
        shared = _shared_lane(original)
        require(shared or _plain_group(original), "unsupported", "LAYOUT_CLIP", path)
        checks[lane.get("track")] = signature(group, playback)
        if shared:
            require(not loop_snapshot, "unsupported", "LAYOUT_LOOP_CONFLICT", path)
            require(not warp_snapshot or original.find(".//Warps") is None,
                    "unsupported", "LAYOUT_WARP_CONFLICT", path)
            retained = lane.findall("Points")
            require(len(lane) == 1 + len(retained), "unsupported", "LAYOUT_LANE", path)
            if original.find(".//Points") is not None or retained:
                automation = True
                bind(original, lane, channel)
            if "timeUnit" in original.attrib:
                lane.set("timeUnit", original.get("timeUnit"))
            lane[:] = list(original) + retained
        else:
            lane.insert(list(lane).index(group), original)
            lane.remove(group)
    # Remove only generated curves, after every source lane has been rebound.
    for lane, curve in generated:
        if curve.find("Target").get("parameter") in replaced:
            lane.remove(curve)
    verify_notes = None
    if "noteReferences" in snapshot or "noteMarkers" in snapshot:
        verify_notes, positions = _restore_note_references(
            snapshot.get("noteReferences", []), root, strips, targets, ppq, require, path, decode,
            duration, snapshot.get("noteMarkers", {}))
    # Restore the local hierarchy only after reference replay has taken
    # ownership of its visits in the flat, per-strip score.
    second_clock = None
    for lane, slots in pending_groups:
        groups = lane.findall("Clips")
        require(len(groups) == 1 and groups[0].find(".//Notes/Note") is not None,
                "unsupported", "LAYOUT_NOTE_GROUP", path)
        generated_group = groups[0]
        if "count" in slots[0].attrib:
            require(_partition_matches(slots, generated_group, ppq), "unsupported", "LAYOUT_NOTE_GROUP", path)
        offset = 0
        for slot in slots:
            count = int(slot.get("count", len(generated_group)))
            clips = generated_group[offset:offset+count]
            slot.tag = "Clips"
            if slot.get("inheritedSeconds") == "true":
                if second_clock is None:
                    second_clock = archive.step_clock(root)[1]
                require(_map_note_clock(clips, second_clock, ppq, to_seconds=True),
                        "unsupported", "LAYOUT_NOTE_GROUP", path)
                slot.attrib = {}
            else:
                slot.attrib = {} if slot.get("implicitBeats") == "true" else {"timeUnit": "beats"}
            slot.extend(clips)
            offset += count
        require(offset == len(generated_group), "unsupported", "LAYOUT_NOTE_GROUP", path)
        lane.remove(generated_group)
    # Validate the complete grammar, IDs, references and WAV bindings before interpreting options.
    _, projected = archive.pack(dict(model, project=archive.tree(root)), require, large)
    branch_leaves = []
    inline_leaves = []
    slots = {}
    note_windows = {}
    if verify_notes:
        # Locate only the restored trees, including direct clips. Unrelated plain clips
        # and shared branches can keep their own independent playback policy.
        to_beat, _ = archive.step_clock(projected)
        for lane in projected.findall("Arrangement/Lanes/Lanes"):
            track = lane.get("track")
            for i, clip in enumerate(lane.findall("Clips/Clip")):
                row = positions.pop((track, i), None)
                if row is None:
                    continue
                routes = [(strips[t][0], i, n) for t, i, n in row.get("routes", [])]
                tracks = {track, *(t for t, _, _ in routes)}
                leaves = _branch_leaves(clip, track=tracks, source="sourceId" in row or "sourceLeaves" in row)
                require(leaves, "unsupported", "LAYOUT_NOTE_BRANCH", path)
                branch_leaves.extend(leaves)
                if row.get("splitWindows"):
                    note_windows.update(branch_windows(leaves))
                slots[clip] = [
                    archive.tree(n) for n in decode(row["branch"]).iter("InlineNotes")
                ]
                inline = [n for n in leaves if not n.get("reference")]
                clock = to_beat if row["targetUnit"] == "seconds" else None
                require(all(_intact_inline_window(n, clock if n is clip else None,
                                                  split=row.get("splitWindows", False)) for n in inline),
                        "unsupported", "LAYOUT_NOTE_REPLAY", path)
                inline_leaves.append((row["target"][1] + row.get("gapOffset", 0), clip, inline, routes))
        require(not positions, "unsupported", "LAYOUT_NOTE_BRANCH", path)
        from ._score_daw import note_stops
        # Follow the import order: resolve note playStop before generic loop timing.
        note_stops(projected, require)
    # Snapshots predating arrangementOrder used local clips before all routes.
    modes = {r.get("arrangementOrder", False) for r in snapshot.get("noteReferences", []) if "routes" in r}
    require(len(modes) <= 1, "invalid", "LAYOUT_NOTE_POSITION", path)
    spans = {"arrangementOrder": True in modes} if branch_leaves else None
    inspect_timing(projected, archive.step_clock, require, resolve=True, lane_automation=bool(automation),
                   resolve_notes=bool(verify_notes) or second_clock is not None, note_spans=spans, branch_windows=note_windows,
                   marker_tracks={strips[k][0] for k in snapshot.get("noteMarkers", {})})
    require(all(leaf in spans for leaf in branch_leaves), "unsupported", "LAYOUT_NOTE_BRANCH", path)
    for position, clip, leaves, routes in inline_leaves:
        require(spans.get((clip, "routes"), []) == routes, "unsupported", "LAYOUT_NOTE_REPLAY", path)
        require(clip in spans, "unsupported", "LAYOUT_NOTE_REPLAY", path)
        start, count = spans[clip]
        require(start == (position if position >= 0 else -1 - position),
                "unsupported", "LAYOUT_NOTE_REPLAY", path)
        actual = [_inline_slot(n, spans, start, count) for n in leaves]
        require(None not in actual and slots.pop(clip, None) == [archive.tree(n) for n in actual],
                "unsupported", "LAYOUT_NOTE_REPLAY", path)
    require(not slots, "unsupported", "LAYOUT_NOTE_REPLAY", path)
    if verify_notes:
        verify_notes(projected)
    if automation:
        # Bound parameter IDs identify the actual owner regardless of display lane.
        require(curves(projected.find("Arrangement/Lanes")) == expected_curves,
                "unsupported", "LAYOUT_AUTOMATION", path)
    playback = windows(projected)
    for key, expected in checks.items():
        groups = [g for lane in projected.findall("Arrangement/Lanes/Lanes") if lane.get("track") == key
                  for g in lane.iter("Clips")]
        require(groups and [row for group in groups for row in signature(group, playback)] == expected,
                "unsupported", "LAYOUT_REPLAY", path)
    return len(checks)


def split_warp(clip, window, require, path):
    """Use the validated absolute marker positions, without float interpolation."""
    start = Fraction(clip.get("time"))
    points = clip.findall("Warps/Warp")
    frames = [round(Fraction(p.get("contentTime")) * window["sampleRate"]) for p in points]
    require(all(a < b for a, b in zip(frames, frames[1:])), "unsupported", "FRAME_GRID", path)
    return [dict(window, startBeat=start+Fraction(p.get("time")), startFrame=frames[i],
                 frameCount=frames[i+1]-frames[i]) for i, p in enumerate(points[:-1])]


def restore_warps(snapshot, data, root, regions, clips, ppq, require):
    """Rebuild a single map from each checked, contiguous group of fit regions."""
    path = "/options/warpSnapshot"
    require(isinstance(snapshot, dict) and set(snapshot) == {"sourceSha256", "groups"},
            "invalid", "WARP_SNAPSHOT", path)
    digest = snapshot["sourceSha256"]
    require(isinstance(digest, str) and len(digest) == 64 and all(c in "0123456789abcdef" for c in digest),
            "invalid", "WARP_DIGEST", path)
    require(digest == sha256(data).hexdigest(), "stale", "WARP_SOURCE", path+"/sourceSha256")
    groups = snapshot["groups"]
    require(isinstance(groups, list) and 1 <= len(groups) <= 128, "invalid", "WARP_SNAPSHOT", path)
    parents = {c: group for group in root.iter("Clips") for c in group}
    prior = 0
    for i, item in enumerate(groups):
        loc = f"{path}/groups/{i}"
        require(isinstance(item, dict) and set(item) == {"firstRegion", "count"}
                and all(type(v) is int for v in item.values()), "invalid", "WARP_SNAPSHOT", loc)
        first, count = item["firstRegion"], item["count"]
        stop = first + count
        require(first >= prior and 2 <= count <= 129 and stop <= len(regions), "invalid", "WARP_RANGE", loc)
        prior = stop
        row, head = regions[first], clips[first]
        parent = parents.get(head)
        tick, frame = row["startTick"], row["sourceStartFrame"]
        for j in range(first, stop):
            r = regions[j]
            require(parent is not None and parents.get(clips[j]) is parent and r["playbackMode"] == "fit"
                    and all(r[k] == row[k] for k in ("sourceAssetId", "channelId", "mute", "pitchPolicy"))
                    and r["startTick"] == tick and r["sourceStartFrame"] == frame
                    and (j == first or not r.get("fadeInTicks")) and (j == stop-1 or not r.get("fadeOutTicks")),
                    "unsupported", "WARP_REGION", loc)
            tick += r["durationTicks"]
            frame += r["sourceFrameCount"]
            if j != first:
                point = clips[j].findall("Warps/Warp")[-1]
                point.set("time", beat(tick-row["startTick"], ppq))
                head.find("Warps").append(point)
                parent.remove(clips[j])
        head.set("duration", beat(tick-row["startTick"], ppq))
        if regions[stop-1].get("fadeOutTicks"):
            head.set("fadeTimeUnit", "beats")
            head.set("fadeOutTime", beat(regions[stop-1]["fadeOutTicks"], ppq))
        check_warp(head, require, loc, False, split=True)
        merged = warp_window(head, require, loc)
        replay = split_warp(head, merged, require, loc)
        require(len(replay) == count and all(
            abs(w["startBeat"]*ppq-r["startTick"]) <= Fraction(1, 10**6)
            and (w["startFrame"], w["frameCount"]) == (r["sourceStartFrame"], r["sourceFrameCount"])
            for w, r in zip(replay, regions[first:stop])), "unsupported", "WARP_REPLAY", loc)
    return len(groups)


def render(root, model, large, require, warnings, edits=None, *, silence_muted=False, print_volume=False, print_loops=False):
    """Use existing clip budgets and PCM checks. Resolve source indices before mutation."""
    plan, paths, digests = [], [], {}
    volume_indices, loop_indices = set(), set()
    if print_volume:
        from ._volume_render import volume_plan
        require(root.find(".//Send[@type='pre']") is None, "unsupported", "PRE_FADER", "/project")
        # Discover affected clips without consuming the original envelope. The renderer
        # validates full track coverage again and resets only the printed faders.
        probe = deepcopy(root)
        all_clips = [dict(clip=i) for i, _ in enumerate(probe.iter("Clip"))]
        volume_indices = set(volume_plan(probe, all_clips, require))
        loop_indices = {i for i, clip in enumerate(root.iter("Clip"))
                        if i in volume_indices and "loopStart" in clip.attrib}
        if loop_indices:
            require(print_loops, "unsupported", "VOLUME_CLIP", "/options/resolveAudioLoops")
            # Keep the same exact frame grid and 256-window bound as editable expansion.
            archive.audio_windows(root, require, loops=True)
    for index, clip in enumerate(root.iter("Clip")):
        warped = clip.find("Warps") is not None
        if edits is None:
            if not warped and index not in volume_indices:
                continue
            path = f"project.xml//Clip[{index+1}]"
            if warped:
                check_warp(clip, require, path, True)
            else:
                require(clip.get("contentTimeUnit") == "seconds" and "playStop" not in clip.attrib
                        and "track" not in clip.find("Audio").attrib and clip.get("fadeTimeUnit", "beats") == "beats",
                        "unsupported", "VOLUME_CLIP", path)
            item = {}
        else:
            if clip not in edits:
                continue
            path, item = edits[clip]
        file = clip.find("Warps/Audio/File" if warped else "Audio/File")
        require(len(plan) < 64, "limit", "RENDER_REGIONS", path)
        key = file.get("path")
        if key not in digests:
            source = model["assets"][key]
            raw = source if large else b64decode(source, validate=True)
            digests[key] = sha256(raw).hexdigest()
        plan.append(dict(item, clip=index, sourceSha256=digests[key]))
        paths.append(path)
    if not plan:
        return []
    issues = []
    reports = render_clips(root, model, plan, archive.step_clock(root, playback=True), large, require, issues,
                           silence_muted=silence_muted, print_volume=print_volume)
    if print_volume:
        warnings.append(dict(code="PRINTED_VOLUME", path="/options/renderVolumeAutomation"))
    for report, path in zip(reports, paths, strict=True):
        report["path"] = path
        if report["clip"] in loop_indices:
            report["printedLoop"] = True
            warnings.append(dict(code="AUDIO_LOOP_PRINTED", path=path))
        if report.get("silenced"):
            warnings.append(dict(code="MUTED_REGION_SILENCED", path=path))
        if report["clippedSamples"]:
            warnings.append(dict(code="PCM_CLIPPED", path=path))
    warnings.append(dict(code="REGIONS_PRINTED", path="/options/renderRegions"))
    return reports


def describe(report, rendered, fits):
    report["editableFitRegions"] = fits
    if rendered:
        report["renderedRegions"] = rendered
        if any(r.get("printedLoop") for r in rendered):
            report["notPreserved"].append("editable audio loops on printed volume tracks")
        if any(r.get("silenced") for r in rendered):
            report["notPreserved"].append("audio under mute in silenced region prints")
        report["notPreserved"].extend(["printed source handles", "editable gain, fades and timing of printed regions"])
