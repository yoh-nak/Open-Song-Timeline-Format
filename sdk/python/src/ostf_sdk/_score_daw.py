# SPDX-License-Identifier: MIT
"""Opt-in multi-clip score projection over the checked DAWproject archive codec."""
from fractions import Fraction
from hashlib import sha256
import json
from xml.etree import ElementTree as ET

from . import ByteSequence, SDK_VERSION
from . import _arrangement_archive as archive
from ._dawproject import beat
from ._note_exchange import LIMIT, export_timeline, score_comps, comp_tail_limits
from ._validation import _inspect_edition_core

PROFILE = "score-daw-v1"
CORE = "ostf@6.0.0"
DAW = "dawproject@1.0"


def routes():
    common = dict(scoreProfile=PROFILE, scorePpq=[1, 960000], scoreMaxTracks=64,
                  scoreMaxNotes=60000, scoreClock="step", scoreClips=True)
    return [dict(common, source=CORE, target=DAW, options=["trackIds", "missingVelocity", "profile", "includeEventEnds", "compSelections"]),
            dict(common, source=DAW, target=CORE, options=["profile", "ppq", "drumChannels", "drumMapping"])]


def drum_channels(opts, require):
    values = opts.get("drumChannels", [])
    require(isinstance(values, list) and len(values) <= 16
            and all(type(ch) is int and 1 <= ch <= 16 for ch in values)
            and len(values) == len(set(values)), "invalid", "OPTION", "/options/drumChannels")
    mapping = opts.get("drumMapping", "custom")
    require(mapping in ("gm1", "custom") and (values or "drumMapping" not in opts),
            "invalid", "OPTION", "/options/drumMapping")
    return set(values), mapping


def map_drums(score, channels, mapping, warn):
    """Only a whole single-channel track can use a single drum interpretation."""
    if not channels:
        return
    slots = {}
    for i, track in enumerate(score["tracks"]):
        hits = [note for clip in track["clips"] for note in clip["notes"]]
        used = {n["channel"] for n in hits}
        if not used.intersection(channels):
            continue
        if len(used) != 1:
            warn("MIXED_DRUM_CHANNELS", f"/tracks/{i}")
            continue
        warn("DRUM_MAPPING", f"/tracks/{i}")
        track.update(trackType="drum", midi=dict(mode="singleChannel", channel=hits[0]["channel"]))
        for note in hits:
            key = note.pop("pitch")
            gm = mapping == "gm1"
            note["soundSlotId"] = f"gm-{key}" if gm else f"drum{key}"
            slots[key] = dict(id=note["soundSlotId"], name=f"GM {key}" if gm else f"MIDI {key}",
                              midiMapping=dict(standard=mapping, note=key))
    score["soundSlots"] = list(slots.values())


def project(score, ids, velocity, require, warn, *, has_audio=False, tail_stats=None, loop_periods=None):
    def integer(value, low, high, path):
        require(type(value) is int and low <= value <= high, "invalid", "RANGE", path)
        return value

    ppq = integer(score["ppq"], 1, 960000, "/ppq")
    clock = score["timeline"]
    end = integer(clock["duration"], 1, 2**31-1, "/timeline/duration")
    require(clock.get("barOrigin", 0) == 0, "unsupported", "PICKUP", "/timeline/barOrigin")
    root = ET.Element("Project", version="1.0")
    ET.SubElement(root, "Application", name="OSTF SDK", version=SDK_VERSION)
    transport = ET.SubElement(root, "Transport")
    structure = ET.SubElement(root, "Structure")
    arrange = ET.SubElement(root, "Arrangement")
    lanes = ET.SubElement(arrange, "Lanes", timeUnit="beats")
    sections = clock.get("sections", [])
    if sections:
        markers = ET.SubElement(arrange, "Markers", timeUnit="beats")
        previous = -1
        for i, section in enumerate(sections):
            path = f"/timeline/sections/{i}"
            at = integer(section["start"], 0, end-1, path)
            require(at > previous and section.get("name"), "unsupported", "SECTION", path)
            integer(section["duration"], 1, end-at, path+"/duration")
            previous = at
            ET.SubElement(markers, "Marker", time=beat(at, ppq), name=section["name"])
        warn("SECTION_BOUNDS", "/timeline/sections")
    for field, tag, ident in (("tempoChanges", "Tempo", "tempo"), ("meterChanges", "TimeSignature", "meter")):
        changes = clock[field]
        require(changes and changes[0]["at"] == 0, "unsupported", "CLOCK_ORIGIN", "/timeline/"+field)
        previous = -1
        if len(changes) > 1:
            curve = ET.SubElement(arrange, tag+"Automation", timeUnit="beats")
            if tag == "Tempo":
                curve.set("unit", "bpm")
            ET.SubElement(curve, "Target", parameter=ident)
        for i, item in enumerate(changes):
            path = f"/timeline/{field}/{i}"
            at = integer(item["at"], previous+1, end-1, path)
            previous = at
            if tag == "Tempo":
                bpm = item["bpm"]
                require(type(bpm) in (int, float) and 0 < bpm <= 1000, "invalid", "BPM", path)
                require(item.get("interpolation", "step") == "step", "unsupported", "RAMP", path)
                if not i:
                    ET.SubElement(transport, tag, id=ident, unit="bpm", value=str(float(bpm)))
                if len(changes) > 1:
                    ET.SubElement(curve, "RealPoint", time=beat(at, ppq), value=str(float(bpm)), interpolation="hold")
            else:
                num = integer(item["numerator"], 1, 128, path)
                den = integer(item["denominator"], 1, 128, path)
                require(not den & (den-1), "unsupported", "METER", path)
                attrs = dict(numerator=str(num), denominator=str(den))
                if not i:
                    ET.SubElement(transport, tag, id=ident, **attrs)
                if len(changes) > 1:
                    ET.SubElement(curve, "TimeSignaturePoint", time=beat(at, ppq), **attrs)

    keys = {track["id"] for track in score["tracks"]}
    require(len(keys) == len(score["tracks"]), "invalid", "DUPLICATE_ID", "/tracks")
    if ids is not None:
        require(isinstance(ids, list) and ids and all(isinstance(x, str) for x in ids)
                and len(set(ids)) == len(ids) and set(ids) <= keys,
                "invalid", "TRACK_SELECTION", "/trackIds")
    slots = {}
    for i, slot in enumerate(score.get("soundSlots", [])):
        mapping = slot.get("midiMapping", {})
        if mapping.get("standard") in ("custom", "gm1"):
            require(slot["id"] not in slots, "invalid", "DUPLICATE_ID", f"/soundSlots/{i}")
            slots[slot["id"]] = mapping.get("note")
    first, latest, count = None, 0, 0
    tail_limits = comp_tail_limits(score) if tail_stats is not None else {}
    for i, track in enumerate(score["tracks"]):
        path = f"/tracks/{i}"
        if ids is not None and track["id"] not in ids:
            warn("EXCLUDED_TRACK", path)
            continue
        require(len(structure) < 64, "limit", "TRACKS", path)
        require(track["trackType"] in ("melodic", "drum") and track.get("enabled", True) is True,
                "unsupported", "TRACK_TYPE", path)
        key = f"track{len(structure)+1}"
        t = ET.SubElement(structure, "Track", id=key, name=track["name"], contentType="notes")
        ET.SubElement(t, "Channel", role="regular", audioChannels="2")
        group = ET.SubElement(ET.SubElement(lanes, "Lanes", track=key), "Clips")
        if first is None:
            first = group
        for k in ("automation", "mixer", "extensions", "soundSlotId"):
            if track.get(k):
                warn("NOT_TRANSFERRED", path+"/"+k)
        drum = track["trackType"] == "drum"
        default = track.get("midi", {}).get("channel")
        if drum:
            warn("DRUM_SLOT_TO_MIDI", path)
        for j, clip in enumerate(track["clips"]):
            cp = f"{path}/clips/{j}"
            require(not any(clip.get(k) for k in ("loop", "loopStart", "loopEnd", "playStart", "loopLength")),
                    "unsupported", "CLIP", cp)
            require(type(clip.get("enabled", True)) is bool, "invalid", "ENABLED", cp+"/enabled")
            start = integer(clip["start"], 0, end-1, cp)
            size = integer(clip["duration"], 1, end-start, cp)
            # Preserve absolute note gates when a host treats a clip as a window.
            if tail_stats is not None:
                stop = max((n["start"] + n["duration"] for n in clip["notes"]), default=0)
                if stop > size:
                    # Changing a loop window could introduce another repeat.
                    require(not isinstance(loop_periods, dict) or clip["id"] not in loop_periods,
                            "unsupported", "LOOP_CLIP_TAIL", cp+"/duration")
                    require(start + stop <= tail_limits.get((track["id"], clip["id"]), end),
                            "unsupported", "CLIP_TAIL", cp)
                    warn("CLIP_EXTENDED", cp+"/duration")
                    tail_stats["extendedClips"] += 1
                    size = stop
            latest = max(latest, start+size)
            earliest = 0
            for n, note in enumerate(clip["notes"]):
                local = integer(note["start"], -start, size-1, f"{cp}/notes/{n}")
                earliest = min(earliest, local)
            if earliest < 0:
                warn("CLIP_PREROLL", cp+"/start")
            c = ET.SubElement(group, "Clip", time=beat(start+earliest, ppq), duration=beat(size-earliest, ppq),
                              enable="true" if clip.get("enabled", True) else "false")
            if clip.get("name"):
                c.set("name", clip["name"])
            for k in ("midiEvents", "vocalPerformances", "automation"):
                if clip.get(k):
                    warn("NOT_TRANSFERRED", cp+"/"+k)
            notes = ET.SubElement(c, "Notes")
            for n, note in enumerate(clip["notes"]):
                np = f"{cp}/notes/{n}"
                require(note.get("enabled", True) is True, "unsupported", "DISABLED_NOTE", np)
                require(not any(k in note for k in ("probability", "velocityDeviation")),
                        "unsupported", "VARIABLE_NOTE", np)
                offset = note["start"] - earliest
                length = integer(note["duration"], 1, size-earliest-offset, np)
                if drum:
                    key = slots.get(note.get("soundSlotId"))
                    require("pitch" not in note and type(key) is int and 0 <= key <= 127,
                            "unsupported", "DRUM_MAPPING", np+"/soundSlotId")
                else:
                    key = note["pitch"]
                pitch = integer(key, 0, 127, np)
                require(track.get("midi", {}).get("mode") != "multiChannel" or "channel" in note,
                        "unsupported", "CHANNEL", np+"/channel")
                channel = integer(note.get("channel", default if default is not None else (10 if drum else 1)), 1, 16, np)
                vel = integer(note.get("velocity", velocity), 1, 127, np)
                if "velocity" not in note:
                    warn("DEFAULT_VELOCITY", np+"/velocity")
                if default is None and "channel" not in note:
                    warn("DEFAULT_CHANNEL", np+"/channel")
                el = ET.SubElement(notes, "Note", key=str(pitch), channel=str(channel-1),
                                   time=beat(offset, ppq), duration=beat(length, ppq), vel=str(vel/127))
                if "releaseVelocity" in note:
                    el.set("rel", str(integer(note["releaseVelocity"], 0, 127, np)/127))
                count += 1
                require(count <= 60000, "limit", "NOTES", np)
    require(count or (has_audio and first is not None), "unsupported", "NO_NOTES", "/tracks")
    if latest < end:
        ET.SubElement(first, "Clip", time=beat(latest, ppq), duration=beat(end-latest, ppq))
    for k in ("lyrics", "harmony", "resources", "automation", "mixer", "notation", "extensions", "soundSlots"):
        if score.get(k) and (k not in ("lyrics", "harmony") or any(score[k].values())):
            warn("NOT_TRANSFERRED", "/"+k)
    return dict(version=1, title=score["song"]["title"], project=archive.tree(root), assets={})

def recover(model, root, ppq, require, warn, *, has_audio=False, clip_ids=None, minimum_duration=0):
    def tick(text, path):
        exact = Fraction(text) * ppq
        value = round(exact)
        require(abs(exact-value) <= Fraction(1, 10**6), "unsupported", "OFF_GRID", path)
        require(0 <= value < 2**31, "limit", "TICKS", path)
        return value

    require(not model["assets"], "unsupported", "AUDIO", "/assets")
    tracks = {}
    for item in root.findall("Structure/Track"):
        channel = item.find("Channel")
        if channel.get("role") == "master":
            warn("MIXER_LOSS", "/project/Structure")
            continue
        require(item.get("id") and item.get("contentType", "notes") == "notes"
                and item.get("loaded", "true") == "true" and channel.get("role", "regular") == "regular",
                "unsupported", "TRACK_TYPE", "/project/Structure")
        key = item.get("id")
        if len(channel) or channel.get("destination") or "solo" in channel.attrib:
            warn("MIXER_LOSS", "/project/Structure")
        tracks[key] = dict(id=f"t{len(tracks)+1}", name=item.get("name") or key,
                           trackType="melodic", clips=[], midi=dict(mode="multiChannel"))
    require(1 <= len(tracks) <= 64, "unsupported", "TRACKS", "/project/Structure")
    length = count = 0
    arrangement = root.find("Arrangement")

    def visit(lane, track=None):
        nonlocal length, count
        track = lane.get("track", track)
        for child in lane:
            if child.tag == "Lanes":
                visit(child, track)
                continue
            if child.tag == "Points":
                warn("AUTOMATION_LOSS", "/project/Arrangement/Lanes/Points")
                continue
            require(child.tag == "Clips" and track in tracks, "unsupported", "TRACK_ID", "/project/Arrangement")
            target = tracks[track]
            for c in child:
                path = f"/project/Arrangement/{track}/Clip[{len(target['clips'])+1}]"
                start, duration = tick(c.get("time"), path), tick(c.get("duration"), path)
                require(duration > 0, "unsupported", "OFF_GRID", path)
                length = max(length, start+duration)
                if not len(c):
                    warn("EMPTY_INTERVAL", path)
                    continue
                require(c.get("contentTimeUnit", "beats") == "beats", "unsupported", "TIME_UNIT", path)
                require(c[0].tag == "Notes", "unsupported", "CLIP", path)
                clip = dict(id=f"c{target['id']}.{len(target['clips'])+1}", start=start,
                            duration=duration, notes=[], enabled=c.get("enable", "true") == "true")
                if c.get("name"):
                    clip["name"] = c.get("name")
                for n in c[0]:
                    count += 1
                    np = path + f"/Note[{len(clip['notes'])+1}]"
                    require(count <= 60000, "limit", "NOTES", np)
                    offset, size = tick(n.get("time"), np), tick(n.get("duration"), np)
                    require(size > 0 and offset+size <= duration, "unsupported", "GATE", np)
                    require("channel" in n.attrib, "unsupported", "CHANNEL", np)
                    note = dict(id=f"n{count}", start=offset, duration=size,
                                pitch=int(n.get("key")), channel=int(n.get("channel"))+1)
                    for attr, field in (("vel", "velocity"), ("rel", "releaseVelocity")):
                        if attr not in n.attrib:
                            continue
                        raw = Fraction(n.get(attr))*127
                        value = int(raw+Fraction(1, 2))
                        require(attr == "rel" or value > 0, "unsupported", "VELOCITY", np)
                        if abs(value-raw) > Fraction(1, 10**8):
                            warn("ROUND_VELOCITY", np)
                        note[field] = value
                    if "velocity" not in note:
                        note["velocity"] = 127
                        warn("DEFAULT_VELOCITY", np)
                    clip["notes"].append(note)
                target["clips"].append(clip)
                if clip_ids is not None:
                    clip_ids[c] = clip["id"]
    visit(arrangement.find("Lanes"))
    # Export groups lanes by Structure track. Keep generated IDs stable on readback
    # even when different lanes of one track straddle another track in the XML.
    ordered = (n for t in tracks.values() for c in t["clips"] for n in c["notes"])
    for index, note in enumerate(ordered, 1):
        note["id"] = f"n{index}"
    require(count or (has_audio and length > 0), "unsupported", "NO_NOTES", "/project/Arrangement")
    if minimum_duration > length:
        length = minimum_duration
        warn("AUTOMATION_TAIL_EXTENDED", "/project/Arrangement")
    clock = dict(duration=length, sections=[], barOrigin=0)
    for tag, field in (("Tempo", "tempoChanges"), ("TimeSignature", "meterChanges")):
        path = "/project/Transport/"+tag
        initial = root.find("Transport/"+tag)
        changes = arrangement.findall(tag+"Automation")
        require(len(changes) <= 1, "unsupported", "CLOCK", path)
        if changes:
            require(initial.get("id") and changes[0].find("Target").get("parameter") == initial.get("id"),
                    "invalid", "CLOCK_TARGET", path)
        rows = {}
        for point in [initial] + (list(changes[0])[1:] if changes else []):
            at = tick(point.get("time", "0"), path)
            require(at < length, "unsupported", "CLOCK_END", path)
            entry = (dict(at=at, bpm=float(point.attrib["value"])) if tag == "Tempo" else
                     dict(at=at, numerator=int(point.attrib["numerator"]), denominator=int(point.attrib["denominator"])))
            require(at not in rows or rows[at] == entry, "unsupported", "CLOCK_CONFLICT", path)
            rows[at] = entry
        clock[field] = list(rows.values())
    markers = arrangement.findall("Markers/Marker")
    for i, marker in enumerate(markers):
        path = "/project/Arrangement/Markers"
        at = tick(marker.get("time"), path)
        stop = tick(markers[i+1].get("time"), path) if i+1 < len(markers) else length
        require(at < stop <= length and marker.get("name"), "unsupported", "SECTION", path)
        clock["sections"].append(dict(id=f"s{i+1}", name=marker.get("name"), start=at, duration=stop-at))
        warn("SECTION_BOUNDS", path)
    return dict(format="OSTF", version="6.0.0", ppq=ppq, song=dict(title=model["title"] or "DAWproject"),
                timeline=clock, tracks=list(tracks.values()), resources=[], soundSlots=[],
                harmony=dict(chords=[], scales=[]), lyrics=dict(documents=[], units=[], phrases=[], alignments=[], voices=[]))


def _detach_stopped_notes(root, require, issues):
    """Copy placements before trimming any shared source, including forward references."""
    from copy import deepcopy
    sources = {n.get("id"): n for n in root.iter("Notes") if "id" in n.attrib}
    affected = set()
    for clip in root.iter("Clip"):
        if "playStop" in clip.attrib and clip.get("contentTimeUnit") != "seconds":
            events = clip.find("Notes")
            affected.add(clip.get("reference") if events is None else events.get("id"))
    affected.intersection_update(sources)
    if not affected:
        return 0
    count = 0
    remaining = 32768
    budget = LIMIT
    sizes = {}
    for i, clip in enumerate(root.iter("Clip")):
        ref = clip.get("reference")
        if ref not in affected:
            continue
        events = sources[ref]
        path = f"project.xml//Clip[{i+1}]/@reference"
        if ref not in sizes:
            sizes[ref] = len(ET.tostring(events, encoding="utf-8"))
        budget -= sizes[ref]
        remaining -= 1 + len(events)
        require(remaining >= 0 and budget >= 0, "limit", "EXPANSION", path)
        copy = deepcopy(events)
        del copy.attrib["id"]
        del clip.attrib["reference"]
        clip.append(copy)
        issues.setdefault("NOTE_REFERENCES_RESOLVED", path)
        count += 1
    return count


def note_stops(root, require, *, notes=True, loops=True):
    """Resolve beat note windows before timing normalization discards silent tails."""
    from ._clip_tree import trim_notes
    from ._daw_timing import decimal
    counts = dict(bounded=0, looped=0, shortened=0, omitted=0, derivedDuration=0)
    issues = {}
    copies = _detach_stopped_notes(root, require, issues) if notes else 0
    if copies:
        counts["references"] = copies
    shared = {c.get("reference") for c in root.iter("Clip") if "reference" in c.attrib}
    beat_at = None
    direct = set(root.findall("Arrangement/Lanes/Lanes/Clips"))
    for i, group in enumerate(root.iter("Clips")):
        if group not in direct and not notes:
            continue
        seconds = group.get("timeUnit") == "seconds"
        if seconds and (group not in direct or not notes):
            continue
        for j, clip in enumerate(group.findall("Clip")):
            events = clip.find("Notes")
            if ("playStop" not in clip.attrib or events is None or events.get("id") in shared
                    or events.get("timeUnit", "beats") != "beats" or "track" in events.attrib
                    or clip.get("contentTimeUnit", "beats") != "beats"):
                continue
            loop = "loopStart" in clip.attrib
            if not (loops if loop else notes):
                continue
            path = f"project.xml//Clips[{i+1}]/Clip[{j+1}]"
            left = Fraction(clip.get("playStart", "0"))
            stop = Fraction(clip.get("playStop"))
            require(stop > left, "invalid", "PLAY_STOP", path)
            if seconds:
                require(clip.get("contentTimeUnit") == "beats", "unsupported", "AMBIGUOUS_CLOCK", path)
                if beat_at is None:
                    beat_at, time_at = archive.step_clock(root)
                at_seconds = Fraction(clip.get("time"))
                at_beat = beat_at(at_seconds)
                counts["secondsPlacements"] = counts.get("secondsPlacements", 0) + 1
                issues.setdefault("NOTE_SECONDS_PLACEMENT", path)
            if "duration" not in clip.attrib:
                span = stop-left
                duration = time_at(at_beat+span)-at_seconds if seconds else span
                clip.set("duration", decimal(duration))
                counts["derivedDuration"] += 1
            else:
                duration = Fraction(clip.get("duration"))
                # The endpoints can lie on opposite sides of a tempo change.
                span = beat_at(at_seconds+duration)-at_beat if seconds else duration
            del clip.attrib["playStop"]
            if loop:
                # A loop runs to the clip end, not the first pass's playStop.
                counts["looped"] += 1
                issues.setdefault("LOOP_STOP_RESOLVED", path)
                continue
            counts["bounded"] += 1
            issues.setdefault("NOTE_STOP_RESOLVED", path)
            # Keep the outer duration for layout. resolve_notes handles playStart.
            right = min(stop, left + span)
            trim_notes(events, left, right, counts)
    return counts, issues


def report_note_stops(report, stops, warn):
    counts, issues = stops
    if issues:
        report["notePlayStops"] = counts
        if counts.get("secondsPlacements"):
            report["notPreserved"].append("seconds-based note placement")
        if counts.get("references"):
            report["notPreserved"].append("shared note references")
        if counts["bounded"] or counts["looped"]:
            report["notPreserved"].append("note playStop attributes and notes outside playback")
        for code, path in issues.items():
            warn(code, path)


def loop_candidates(root, ppq):
    """Record only direct beat periods before timing resolution can change clip identity."""
    clips = list(root.iter("Clip"))
    if (len(clips) != len(root.findall("Arrangement/Lanes/Lanes/Clips/Clip"))
            or root.find(".//Lanes/Notes") is not None
            or any("reference" in clip.attrib or "playStop" in clip.attrib for clip in clips)
            or any("track" in node.attrib for node in root.iter("Clips"))
            or any("track" in node.attrib or node.get("timeUnit", "beats") != "beats"
                   for node in root.iter("Notes"))):
        return {}
    seconds = {c for g in root.iter("Clips") if g.get("timeUnit") == "seconds" for c in g}
    if seconds:
        beat_at, _ = archive.step_clock(root)
    candidates = {}
    for i, clip in enumerate(clips):
        if "loopEnd" not in clip.attrib or clip.find("Notes") is None:
            continue
        if clip.get("contentTimeUnit", "beats") != "beats":
            continue
        left, right = (Fraction(clip.get(k)) * ppq for k in ("loopStart", "loopEnd"))
        cursor = Fraction(clip.get("playStart", "0")) * ppq
        play = round(cursor)
        if not 0 <= play < 2**31 or abs(cursor-play) > Fraction(1, 10**6):
            continue
        start, stop = round(left), round(right)
        if 0 <= start < stop and max(abs(left-start), abs(right-stop)) <= Fraction(1, 10**6):
            window = dict(startTick=start, periodTicks=stop-start) if start else stop
            if play:
                window = dict(startTick=start, periodTicks=stop-start, playTick=play)
            at, length = clip.get("time"), clip.get("duration")
            if clip in seconds:
                pos = Fraction(at)
                at = beat_at(pos)
                length = beat_at(pos + Fraction(length)) - at
            candidates[i] = (window, at, length)
    return candidates


def describe_loops(report, candidates, tree, clip_ids, score, model, warn):
    """Offer a complete replay map or leave the existing flattened import intact."""
    class NotReplayable(Exception):
        pass

    def check(ok, *_):
        if not ok:
            raise NotReplayable

    try:
        check(len(candidates) == report["expandedNoteLoops"])
        periods = {}
        for i, clip in enumerate(tree.iter("Clip")):
            if i not in candidates:
                continue
            period, start, duration = candidates[i]
            check(clip in clip_ids and start is not None and duration is not None)
            for value, key in ((start, "time"), (duration, "duration")):
                check(abs(Fraction(value) - Fraction(clip.get(key))) * score["ppq"] <= Fraction(1, 10**6))
            periods[clip_ids[clip]] = period
        check(len(periods) == len(candidates))
        snapshot = dict(sourceSha256=report["outputSha256"], noteLoopTicks=periods)
        check(len(json.dumps(snapshot, separators=(",", ":"))) <= 16384)
        _, projected = archive.pack(model, check)
        _write_note_loops(score, None, periods, projected, check)
        # Keep the original integer-only report safe for existing hosts.
        key = "noteLoopWindowSnapshot" if any(isinstance(v, dict) for v in periods.values()) else "noteLoopSnapshot"
        if any(isinstance(v, dict) and "playTick" in v for v in periods.values()):
            key = "noteLoopCursorSnapshot"
        report[key] = snapshot
    except NotReplayable:
        warn("NOTE_LOOP_SNAPSHOT_UNAVAILABLE", "/project/Arrangement/Lanes")


def _restore_cursor(node, start, period, play, duration, ppq, path, require):
    """Use one complete audible pass. Never guess the missing part of a held note."""
    stop = start + period
    offset = play if play < stop else start + (play-start) % period
    # If playback begins inside the cycle, its first pass is only a suffix.
    first = start-offset if offset <= start else stop-offset
    require(first + period <= duration, "unsupported", "LOOP_INCOMPLETE", path)
    notes = node.find("Notes")
    kept = []
    for note in notes:
        at = round(Fraction(note.get("time")) * ppq)
        if at < start-offset:
            local = at + offset  # One-shot introduction.
        elif first <= at < first + period:
            local = start + at - first
        else:
            continue
        note.set("time", beat(local, ppq))
        kept.append(note)
    require(kept, "unsupported", "EMPTY_LOOP", path)
    notes[:] = kept
    node.set("playStart", beat(play, ppq))


def _write_note_loops(source, ids, periods, root, require):
    """Only add loop metadata when it reproduces the entire projected performance."""
    from copy import deepcopy
    from collections import Counter
    location = "/options/noteLoopTicks"
    require(isinstance(periods, dict) and periods and all(isinstance(k, str) and k for k in periods),
            "invalid", "LOOP_MAP", location)
    clips = [clip for track in source["tracks"] if ids is None or track["id"] in ids
             for clip in track["clips"]]
    nodes = root.findall("Arrangement/Lanes/Lanes/Clips/Clip[Notes]")
    require(len(nodes) == len(clips), "failed", "CLIP_BINDING", location)
    def events(clip):
        return Counter((round(Fraction(n.get("time"))*source["ppq"]),
                        round(Fraction(n.get("duration"))*source["ppq"]),
                        n.get("key"), n.get("channel"), n.get("vel"), n.get("rel")) for n in clip.find("Notes"))

    expected = {}
    selected = {}
    for clip, node in zip(clips, nodes):
        key = clip.get("id")
        if key not in periods:
            continue
        path = location+"/"+key.replace("~", "~0").replace("/", "~1")
        require(key not in selected, "invalid", "DUPLICATE_ID", path)
        size = periods[key]
        start = play = 0
        if isinstance(size, dict):
            require(set(size) in ({"startTick", "periodTicks"}, {"startTick", "periodTicks", "playTick"}),
                    "invalid", "LOOP_WINDOW", path)
            play = size.get("playTick", 0)
            require(type(play) is int and 0 <= play < 2**31, "invalid", "LOOP_CURSOR", path)
            start, size = size["startTick"], size["periodTicks"]
            require(type(start) is int and 0 <= start < clip["duration"], "invalid", "LOOP_WINDOW", path)
        require(type(size) is int and 0 < size <= clip["duration"]-start, "invalid", "LOOP_PERIOD", path)
        require(len(node.find("Notes")), "unsupported", "EMPTY_LOOP", path)
        # project() expands only the leading edge. Loop offsets are relative
        # to the source clip, not to the newly exposed pickup.
        earliest = min(0, min(n["start"] for n in clip["notes"]))
        start -= earliest
        if play:
            require(not earliest, "unsupported", "LOOP_CURSOR", path)
            expected[key] = events(node)
            _restore_cursor(node, start, size, play, clip["duration"], source["ppq"], path, require)
        node.set("loopStart", beat(start, source["ppq"]) if start else "0")
        node.set("loopEnd", beat(start+size, source["ppq"]))
        selected[key] = path
    require(selected.keys() == periods.keys(), "invalid", "LOOP_TARGET", location)

    replay = deepcopy(root)
    archive.resolve_notes({}, replay, require, loop_notes_only=True)
    restored = replay.findall("Arrangement/Lanes/Lanes/Clips/Clip[Notes]")
    for clip, original, expanded in zip(clips, nodes, restored, strict=True):
        if clip.get("id") in selected:
            key = clip["id"]
            before = expected[key] if key in expected else events(original)
            require(before == events(expanded), "unsupported", "LOOP_MISMATCH", selected[key])


def convert(src, dst, data, ids, opts, require, *, has_audio=False, midi=None):
    exporting = src in (CORE, "ostf@5.2.0")
    allowed = {"profile", "missingVelocity", "noteLoopTicks", "includeEventEnds", "compSelections"} if exporting else {"profile", "ppq", "drumChannels", "drumMapping"}
    require(set(opts) <= allowed and (exporting or ids is None), "unsupported", "OPTION", "/options")
    warnings = {}

    def warn(code, path):
        warnings.setdefault(code, dict(code=code, path=path))

    nested_windows = second_notes = None
    warn("SCORE_PROJECTION", "/")
    if exporting:
        original = ByteSequence.capture(data, LIMIT)
        if src == "ostf@5.2.0":
            from ._json import parse_json
            from ._validation import _inspect_core_value
            _inspect_core_value(original, parse_json(data), "5.2.0")
        else:
            _inspect_edition_core(original)
        source = json.loads(data)
        require(source["format"] == "OSTF" and source["version"] == src.split("@")[1],
                "invalid", "BINDING", "/version")
        velocity = opts.get("missingVelocity", 92)
        require(type(velocity) is int and 1 <= velocity <= 127, "invalid", "VELOCITY", "/options/missingVelocity")
        if midi:
            for track in source["tracks"]:
                if track["id"] in midi:
                    track["midi"] = dict(track.get("midi", {}), channel=midi[track["id"]])
        ppq = source["ppq"]
        timeline, extent = export_timeline(source, opts, require, warn)
        comp_rows = score_comps(source, data, ids, opts, require, warn, audit=extent is not None)
        source = dict(source, timeline=timeline)
        tail_stats = None
        if extent is not None and not has_audio:
            tail_stats = dict(extendedClips=0)
        model = project(source, ids, velocity, require, warn, has_audio=has_audio,
                        tail_stats=tail_stats, loop_periods=opts.get("noteLoopTicks"))
        output, _ = archive.pack(model, require)
        require(archive.unpack(output, require) == model, "failed", "READBACK", "/project")
    else:
        drums, mapping = drum_channels(opts, require)
        ppq = opts.get("ppq", 480)
        require(type(ppq) is int and 1 <= ppq <= 960000, "invalid", "PPQ", "/options/ppq")
        if "ppq" not in opts:
            warn("DEFAULT_PPQ", "/options/ppq")
        raw = archive.unpack(data, require)
        require(not raw["assets"], "unsupported", "AUDIO", "/assets")
        _, tree = archive.pack(raw, require)
        lane_count, split_refs = archive.timing.lane_clocks(tree, require)
        stops = note_stops(tree, require)
        if stops[1] or lane_count:
            raw["project"] = archive.tree(tree)
            data_for_resolution, _ = archive.pack(raw, require)
        else:
            data_for_resolution = data
        loops = sum("loopStart" in c.attrib and c.find("Notes") is not None for c in tree.iter("Clip"))
        candidates = loop_candidates(tree, ppq) if loops else {}
        if (tree.find(".//Clip/Clips") is not None or tree.find(".//Clip/Lanes") is not None or
                tree.find(".//Lanes/Notes") is not None or
                any(c.get("contentTimeUnit") == "seconds" or set(c.attrib) &
                    {"playStart", "playStop", "reference", "loopStart"} for c in tree.iter("Clip"))
                or any("track" in el.attrib or el.get("timeUnit") == "seconds"
                       for tag in ("Notes", "Clips") for el in tree.iter(tag))):
            meta, resolved = archive.convert(src, archive.MODEL, data_for_resolution, require,
                                             dict(resolveClipTiming=True, resolveNotes=True))
            for issue in meta["warnings"]:
                warn(issue["code"], issue["path"])
            nested_windows = meta["report"].get("clipTiming", {}).get("nestedSecondsNotes")
            second_notes = meta["report"].get("clipTiming", {}).get("secondNotes")
            raw = json.loads(resolved)
            _, tree = archive.pack(raw, require)
        clip_ids = {} if candidates else None
        score = recover(raw, tree, ppq, require, warn, clip_ids=clip_ids)
        map_drums(score, drums, mapping, warn)
        output = json.dumps(score, ensure_ascii=False, separators=(",", ":")).encode()
        model = project(score, None, 92, require, warn)
    require(len(output) <= LIMIT, "limit", "OUTPUT", "/")
    _, root = archive.pack(model, require)
    reopened = recover(model, root, ppq, require, warn, has_audio=has_audio)
    if exporting:
        require(project(reopened, None, velocity, require, warn, has_audio=has_audio) == model, "failed", "READBACK", "/project")
    else:
        _inspect_edition_core(ByteSequence.capture(output, LIMIT))
        map_drums(reopened, drums, mapping, warn)
        require(score == reopened, "failed", "READBACK", "/tracks")
    report = dict(profile=PROFILE, sourceSha256=sha256(data).hexdigest(), outputSha256=sha256(output).hexdigest(),
                  ppq=ppq, tracks=len(reopened["tracks"]), projectionChecked=True,
                  notes=len(root.findall(".//Note")), tempoChanges=len(reopened["timeline"]["tempoChanges"]),
                  meterChanges=len(reopened["timeline"]["meterChanges"]),
                  notPreserved=["IDs", "mixer and routing", "instruments", "lyrics and expression",
                                "non-note MIDI", "notation", "section ends", "extensions and history"])
    if exporting and comp_rows:
        report["compSelections"] = comp_rows
        report["notPreserved"].append("take selection history")
        warn("INACTIVE_CLIPS_RETAINED", "/takeGroups")
    if exporting and extent is not None:
        report["scoreExtentTick"] = extent
        if tail_stats:
            report.update(tail_stats)
            if tail_stats["extendedClips"]:
                report["notPreserved"].append("original clip ends before note releases")
    if not exporting:
        if split_refs:
            report["splitLaneReferences"] = split_refs
            report["notPreserved"].append("shared editing across inherited lane clocks")
            warn("LANE_REFERENCES_SPLIT", "/project/Arrangement/Lanes")
        if lane_count:
            report["secondsLanes"] = lane_count
            report["notPreserved"].append("inherited seconds lane clocks")
            warn("LANE_SECONDS_RESOLVED", "/project/Arrangement/Lanes")
        report_note_stops(report, stops, warn)
        if second_notes:
            report["secondNotes"] = second_notes
            report["notPreserved"].append("seconds note clock and source playback boundaries")
        if nested_windows:
            report["nestedSecondsNotes"] = nested_windows
            report["notPreserved"].append("nested seconds placement and shared editing")
    if not exporting and loops:
        report["expandedNoteLoops"] = loops
        report["notPreserved"].append("editable note loop boundaries")
        warn("NOTE_LOOPS_EXPANDED", "/project/Arrangement/Lanes")
        describe_loops(report, candidates, tree, clip_ids, score, model, warn)
    if exporting and "noteLoopTicks" in opts:
        _write_note_loops(source, ids, opts["noteLoopTicks"], root, require)
        model["project"] = archive.tree(root)
        output, _ = archive.pack(model, require)
        require(len(output) <= LIMIT, "limit", "OUTPUT", "/")
        require(archive.unpack(output, require) == model, "failed", "READBACK", "/project")
        report.update(noteLoops=len(opts["noteLoopTicks"]), outputSha256=sha256(output).hexdigest())
    if exporting and "CLIP_PREROLL" in warnings:
        report["notPreserved"].append("original clip starts before preroll expansion")
    if exporting and "DRUM_SLOT_TO_MIDI" in warnings:
        report["notPreserved"].append("drum slot identities and kit assignments")
    if not exporting and drums:
        report.update(drumChannels=sorted(drums), drumMapping=mapping, drumTracks=sum(t["trackType"] == "drum" for t in score["tracks"]))
    return dict(source=src, target=dst, trackIds=ids, options=opts, report=report,
                warnings=list(warnings.values())), output
