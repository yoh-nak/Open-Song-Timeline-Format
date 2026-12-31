"""Score-level import/export for PPQ MIDI files using the worker's event codec."""
from collections import deque
from . import ByteSequence
from ._validation import _inspect_edition_core
from hashlib import sha256
import json
from fractions import Fraction

from . import _midi_events as smf
from . import _midi_chords as harmony
from ._json import parse_json
from ._vocal_arrangement import SOURCES

CORE = "ostf@6.0.0"
PAIRS = [(s, t) for s in SOURCES for t in smf.FILES] + [(s, CORE) for s in smf.FILES]


def _options(target):
    if target not in smf.FILES:
        return ["overlap", "drumChannels", "chordMarkerTrack", "multiChannelChords", "omitChannelMode",
                "maxParts", "maxNotes", "maxControls"]
    result = ["channels", "missingVelocity", "defaultChannel", "meterBytes", "allowEmptyPerformance", "endTick", "includeEventEnds", "runningStatus"]
    if target == "smf@1":
        result.extend(["trackOnly", "keepEmptyTracks", "chordMarkerTrack", "multiChannelChords", "chordPartIds"])
    return result


def routes():
    return [dict(source=s, target=t, options=_options(t),
                 trackSelection=t in smf.FILES, profile="score-midi-v1", ppq=[1, 32767],
                 maxTracks=64, maxEvents=smf.MAX_EVENTS, constantTempo=False,
                 **(dict(overlapPolicies=["reject", "fifo", "retrigger"]) if s in smf.FILES else {}))
            for s, t in PAIRS]


def control(status, data):
    code = status >> 4
    if code == 10:
        return dict(type="polyPressure", pitch=data[0], value=data[1])
    if code == 11:
        return dict(type="controlChange" if data[0] < 120 else "channelMode",
                    controller=data[0], value=data[1])
    if code == 12:
        return dict(type="programChange", program=data[0])
    if code == 13:
        return dict(type="channelPressure", value=data[0])
    return dict(type="pitchBend", value14=data[0] + (data[1] << 7))


def _ordered_events(events, track, warn):
    # Pair releases before new attacks at the same tick and key. Retain source
    # indices for diagnostics and keep unrelated events in their original slots.
    from itertools import groupby
    for _, group in groupby(enumerate(events), key=lambda item: item[1]["tick"]):
        batch = list(group)
        attacks = {}
        for slot, (index, event) in enumerate(batch):
            status = event["status"]
            if status >> 4 not in (8, 9):
                continue
            pitch, velocity = bytes.fromhex(event["data"])
            key = (status & 15, pitch)
            if status >> 4 == 9 and velocity:
                attacks.setdefault(key, deque()).append(slot)
            elif attacks.get(key):
                first = attacks[key].popleft()
                batch[first], batch[slot] = batch[slot], batch[first]
                attacks[key].append(slot)
                warn("REORDERED_OFF", f"/tracks/{track}/{index}")
        yield from batch


def import_score(model, require, warn, overlap, drums, marker=None, options=None, stats=None, *, allow_empty=False):
    options = options or {}
    stats = stats if stats is not None else {}
    limits = {"maxParts": 64, "maxNotes": smf.MAX_EVENTS, "maxControls": smf.MAX_EVENTS}
    for key, ceiling in limits.items():
        value = options.get(key, ceiling)
        require(type(value) is int and 1 <= value <= ceiling, "invalid", "OPTION", "/options/" + key)
        limits[key] = value
    omit_mode = options.get("omitChannelMode", False)
    require(type(omit_mode) is bool, "invalid", "OPTION", "/options/omitChannelMode")
    stats.update(controls=0, retriggers=0, extraReleases=0, omittedChannelModes=0)
    chord_track = harmony.marker_track(model, marker, require) if marker is not None else None
    chords = []
    slots = {}
    tracks, tempos, meters = [], {}, {}
    title, duration, count = "", 1, 0
    for i, events in enumerate(model["tracks"]):
        parts, active, name = {}, {}, ""
        pending = {}
        stream = (_ordered_events(events, i, warn)
                  if overlap == "retrigger" else enumerate(events))
        for j, event in stream:
            path = f"/tracks/{i}/{j}"
            status, tick = event["status"], event["tick"]
            duration = max(duration, tick)
            data = bytes.fromhex(event["data"])
            if status == 255:
                meta = event["meta"]
                if meta == 3:
                    require(len(data) <= 4096, "limit", "TRACK_NAME", path)
                    name = data.decode("utf-8")
                    if not i:
                        title = name
                elif meta in (81, 88):
                    if meta == 81:
                        value = int.from_bytes(data, "big")
                        require(value >= 60000, "unsupported", "TEMPO", path)
                        table = tempos
                    else:
                        require(data[0] <= 64 and data[1] <= 6, "unsupported", "METER", path)
                        table, value = meters, (data[0], 1 << data[1])
                        if data[2:] != bytes([24, 8]):
                            warn("METRONOME_LOSS", path)
                    require(table.setdefault(tick, value) == value, "unsupported", "CLOCK_CONFLICT", path)
                    duration = max(duration, tick+1)
                elif meta != 47 and not (meta == 6 and i == chord_track):
                    warn("LYRIC_LOSS" if meta == 5 else "META_LOSS", path)
                continue
            if status >= 240:
                warn("SYSEX_LOSS", path)
                continue
            channel = (status & 15) + 1
            if omit_mode and status >> 4 == 11 and data[0] >= 120:
                stats["omittedChannelModes"] += 1
                warn("CHANNEL_MODE_LOSS", path)
                continue
            notes, controls = parts.setdefault(channel, ([], []))
            kind = status >> 4
            key = (channel, data[0])
            if kind == 9 and data[1]:
                if key in active and overlap == "retrigger":
                    previous = active.pop(key)[0]
                    require(tick > previous["start"], "invalid", "ZERO_GATE", path)
                    previous["duration"] = tick - previous["start"]
                    pending[key] = pending.get(key, 0) + 1
                    stats["retriggers"] += 1
                    warn("RETRIGGERED_NOTE", path)
                elif key in active:
                    require(overlap == "fifo", "unsupported", "OVERLAPPING_PITCH", path)
                    warn("AMBIGUOUS_GATE", path)
                count += 1
                require(count <= limits["maxNotes"], "limit", "NOTES", path)
                note = dict(id=f"n{count}", pitch=data[0], start=tick, velocity=data[1], channel=channel)
                notes.append(note)
                active.setdefault(key, deque()).append(note)
                if channel in drums:
                    pitch = note.pop("pitch")
                    note["soundSlotId"] = f"drum{pitch}"
                    slots[pitch] = dict(id=note["soundSlotId"], name=f"MIDI {pitch}",
                                        midiMapping=dict(standard="custom", note=pitch))
            elif kind in (8, 9):
                if key not in active and pending.get(key):
                    pending[key] -= 1
                    stats["extraReleases"] += 1
                    warn("EXTRA_RELEASE", path)
                    continue
                require(key in active, "invalid", "ORPHAN_OFF", path)
                note = active[key].popleft()
                if not active[key]:
                    del active[key]
                require(tick > note["start"], "invalid", "ZERO_GATE", path)
                note["duration"] = tick - note["start"]
                if kind == 8:
                    note["releaseVelocity"] = data[1]
            else:
                stats["controls"] += 1
                require(stats["controls"] <= limits["maxControls"], "limit", "CONTROLS", path)
                controls.append(dict(id=f"e{i}.{j}", start=tick, channel=channel, order=1,
                                     **control(status, data)))
                duration = max(duration, tick+1)
        require(not active, "invalid", "MISSING_OFF", f"/tracks/{i}")
        if i == chord_track:
            if len(parts) > 1:
                require(options.get("multiChannelChords"), "unsupported", "CHORD_CHANNELS", f"/tracks/{i}")
                warn("CHORD_TRACK_SPLIT", f"/tracks/{i}")
                stats["chordTrackChannels"] = sorted(parts)
            chords = harmony.recover(events, (n for notes, _ in parts.values() for n in notes), require, i)
        for channel, (notes, controls) in sorted(parts.items()):
            ident = f"{i}.{channel}"
            if i == chord_track and len(parts) > 1:
                stats.setdefault("chordPartIds", []).append("t"+ident)
            label = (name or f"MIDI {i+1}") + (f" / Ch {channel}" if not name or len(parts) > 1 else "")
            tracks.append(dict(id="t"+ident, name=label, trackType="drum" if channel in drums else "melodic",
                               midi=dict(mode="singleChannel", channel=channel),
                               clips=[dict(id="c"+ident, start=0, notes=notes, midiEvents=controls)]))
    require(tracks or allow_empty, "unsupported", "NO_PERFORMANCE", "/tracks")
    if not tracks:
        warn("EMPTY_PERFORMANCE", "/tracks")
    require(len(tracks) <= limits["maxParts"], "limit", "TRACKS", "/tracks")
    for track in tracks:
        track["clips"][0]["duration"] = duration
    if 0 not in tempos or 0 not in meters:
        warn("DEFAULT_CLOCK", "/tracks")
    tempos.setdefault(0, 500000)
    meters.setdefault(0, (4, 4))
    timeline = dict(duration=duration, sections=[],
                    tempoChanges=[dict(at=t, bpm=60000000/us) for t, us in sorted(tempos.items())],
                    meterChanges=[dict(at=t, numerator=n, denominator=d) for t, (n, d) in sorted(meters.items())])
    return dict(format="OSTF", version="6.0.0", ppq=model["ppq"], tracks=tracks, timeline=timeline,
                song=dict(title=title or "MIDI"), soundSlots=list(slots.values()), resources=[], harmony=dict(chords=chords, scales=[]),
                lyrics=dict(documents=[], units=[], phrases=[], alignments=[], voices=[]))


def _score_extent(score, require):
    """Absolute EOT across the entire score, including silent placements."""
    limit = 0xfffffff
    timeline = score["timeline"]
    end = timeline.get("duration", 0)
    require(type(end) is int and 0 <= end <= limit, "invalid", "RANGE", "/timeline/duration")

    def include(rows, path, field="start", origin=0, point=False):
        nonlocal end
        require(isinstance(rows, list), "invalid", "VALUE", path)
        for i, row in enumerate(rows):
            loc = f"{path}/{i}"
            require(isinstance(row, dict), "invalid", "VALUE", loc)
            start = row.get(field)
            length = row.get("duration", 1 if point else None)
            require(type(start) is int and 0 <= origin + start <= limit, "invalid", "RANGE", loc+"/"+field)
            require(type(length) is int and 0 < length <= limit - origin - start,
                    "invalid", "RANGE", loc+"/duration" if "duration" in row or not point else loc+"/"+field)
            end = max(end, origin + start + length)

    include(timeline.get("sections", []), "/timeline/sections")
    for field in ("meterChanges", "tempoChanges", "keyChanges"):
        include(timeline.get(field, []), "/timeline/"+field, "at", point=True)
    for field in ("chords", "scales"):
        include(score.get("harmony", {}).get(field, []), "/harmony/"+field, point=True)
    for i, track in enumerate(score["tracks"]):
        path = f"/tracks/{i}/clips"
        clips = track["clips"]
        include(clips, path)
        for j, clip in enumerate(clips):
            include(clip.get("notes", []), f"{path}/{j}/notes", origin=clip["start"])
            include(clip.get("midiEvents", []), f"{path}/{j}/midiEvents", origin=clip["start"], point=True)
    require(end > 0, "unsupported", "NO_EXTENT", "/timeline")
    return end


def export_score(score, fmt, ids, opts, require, warn):
    def integer(value, minimum, maximum, path):
        require(type(value) is int and minimum <= value <= maximum, "invalid", "RANGE", path)
        return value

    timeline = score["timeline"]
    ppq = integer(score["ppq"], 1, 32767, "/ppq")
    end = integer(timeline["duration"], 1, 0xfffffff, "/timeline/duration")
    # A host may have added material beyond the score. Extend EOT only.
    export_end = opts.get("endTick", end)
    require(type(export_end) is int and 1 <= export_end <= 0xfffffff,
            "invalid", "END_TICK", "/options/endTick")
    require(export_end >= end, "unsupported", "TRUNCATION", "/options/endTick")
    if export_end > end:
        warn("EXTENDED_END", "/options/endTick")
    tracks = score["tracks"]
    require(isinstance(tracks, list) and len(tracks) <= 64, "limit", "TRACKS", "/tracks")
    keys = {t["id"] for t in tracks}
    require(len(keys) == len(tracks), "invalid", "DUPLICATE_ID", "/tracks")
    if ids is not None:
        require(isinstance(ids, list) and ids and len(set(ids)) == len(ids) and set(ids) <= keys,
                "invalid", "TRACK_SELECTION", "/trackIds")
    allow_empty = opts.get("allowEmptyPerformance", False)
    require(type(allow_empty) is bool, "invalid", "OPTION", "/options/allowEmptyPerformance")
    single = opts.get("trackOnly", False)
    keep_empty = opts.get("keepEmptyTracks", False)
    merge = opts.get("chordPartIds", [])
    merge_path = "/options/chordPartIds"
    if "chordPartIds" in opts:
        require(opts.get("multiChannelChords") is True and isinstance(merge, list)
                and 2 <= len(merge) <= 16 and all(isinstance(k, str) and k for k in merge)
                and len(set(merge)) == len(merge) and set(merge) <= (set(ids) if ids else keys),
                "invalid", "CHORD_PARTS", merge_path)
    selection = set(merge) if merge else None
    require(type(single) is bool and (not single or ids is not None and
            (set(ids) == selection if merge else len(ids) == 1)),
            "invalid", "TRACK_ONLY", "/options/trackOnly")
    require(type(keep_empty) is bool and not (single and keep_empty),
            "invalid", "OPTION", "/options/keepEmptyTracks")
    if "defaultChannel" in opts:
        integer(opts["defaultChannel"], 1, 16, "/options/defaultChannel")
    meter_bytes = opts.get("meterBytes", [24, 8])
    require(isinstance(meter_bytes, list) and len(meter_bytes) == 2 and
            all(type(x) is int and 1 <= x <= 255 for x in meter_bytes) and
            not (single and "meterBytes" in opts), "invalid", "METER_BYTES", "/options/meterBytes")
    channels = opts.get("channels", {})
    require(isinstance(channels, dict) and set(channels) <= (set(ids) if ids else keys),
            "invalid", "CHANNEL_MAP", "/options/channels")
    for ch in channels.values():
        integer(ch, 1, 16, "/options/channels")
    default = integer(opts.get("missingVelocity", 92), 1, 127, "/options/missingVelocity")
    slots = {s["id"]: s["midiMapping"]["note"] for s in score["soundSlots"]
             if s.get("midiMapping", {}).get("standard") in ("gm1", "custom")}

    def meta(tick, kind, data):
        return (-2**54, dict(tick=tick, status=255, meta=kind, data=data.hex()))

    conductor = [meta(0, 3, score["song"]["title"].encode())]
    for field in ("meterChanges", "tempoChanges"):
        previous = -1
        require(timeline[field], "invalid", "CLOCK", "/timeline/"+field)
        for i, change in enumerate(timeline[field]):
            path = f"/timeline/{field}/{i}"
            tick = integer(change["at"], previous+1, end-1, path)
            require(i or tick == 0, "unsupported", "CLOCK_ORIGIN", path)
            previous = tick
            if field == "meterChanges":
                num = integer(change["numerator"], 1, 64, path)
                den = integer(change["denominator"], 1, 64, path)
                require(not den & (den-1), "unsupported", "METER", path)
                conductor.append(meta(tick, 88, bytes([num, den.bit_length()-1, *meter_bytes])))
            else:
                bpm = change["bpm"]
                require(type(bpm) in (float, int) and 0 < bpm <= 1000, "invalid", "BPM", path)
                require(change.get("interpolation", "step") == "step", "unsupported", "RAMP", path)
                exact = Fraction(60000000) / Fraction(str(bpm))
                us = int(exact + Fraction(1, 2))
                require(us <= 0xffffff, "unsupported", "TEMPO", path)
                if us != exact:
                    warn("ROUND_TEMPO", path)
                conductor.append(meta(tick, 81, us.to_bytes(3, "big")))
    streams = [] if single else [conductor]
    merged = []
    merged_channels = set()
    if single:
        warn("CONDUCTOR_OMITTED", "/options/trackOnly")
    for i, track in enumerate(tracks):
        tid, path = track["id"], f"/tracks/{i}"
        if ids is not None and tid not in ids:
            warn("EXCLUDED_TRACK", path)
            continue
        if track.get("enabled", True) is False:
            require(tid not in merge, "unsupported", "CHORD_PART_DISABLED", path)
            warn("DISABLED", path)
            continue
        fallback = channels.get(tid, track.get("midi", {}).get("channel"))
        part = []
        for j, clip in enumerate(track["clips"]):
            cp = f"{path}/clips/{j}"
            if clip.get("enabled", True) is False:
                warn("DISABLED", cp)
                continue
            require(not any(clip.get(k) for k in ("loop", "playStart", "loopEnd", "loopStart")),
                    "unsupported", "CLIP", cp)
            offset = integer(clip["start"], 0, end, cp)
            for field in ("midiEvents", "notes"):
                for k, event in enumerate(clip.get(field, [])):
                    ep = f"{cp}/{field}/{k}"
                    if event.get("enabled", True) is False:
                        warn("DISABLED", ep)
                        continue
                    start = offset + integer(event["start"], -offset, end-offset, ep)
                    ch = event.get("channel", fallback)
                    if ch is None:
                        warn("DEFAULT_CHANNEL", ep)
                        ch = (10 if track.get("trackType") == "drum"
                              else opts.get("defaultChannel", 1 if single else i+1))
                    channel = integer(ch, 1, 16, ep+"/channel") - 1

                    def add(at, order, status, *values):
                        data = bytes(integer(v, 0, 127, ep) for v in values)
                        part.append((order, dict(tick=at, status=status+channel, data=data.hex())))

                    if field == "notes":
                        pitch = event.get("pitch", slots.get(event.get("soundSlotId")))
                        require(pitch is not None, "unsupported", "PITCH_MAPPING", ep)
                        length = integer(event["duration"], 1, end-start, ep)
                        if "velocity" not in event:
                            warn("DEFAULT_VELOCITY", ep)
                        vel = integer(event.get("velocity", default), 1, 127, ep)
                        add(start, 2, 144, pitch, vel)
                        add(start+length, 0, 128, pitch, event.get("releaseVelocity", 0))
                        continue
                    code = event["type"]
                    order = integer(event.get("order", 1), -(2**53-1), 2**53-1, ep)
                    if code == "programChange":
                        add(start, order, 192, event["program"])
                    elif code == "pitchBend":
                        value = integer(event["value14"], 0, 16383, ep)
                        add(start, order, 224, value & 127, value >> 7)
                    elif code in ("controlChange", "channelMode"):
                        lo, hi = (0, 119) if code == "controlChange" else (120, 127)
                        add(start, order, 176, integer(event["controller"], lo, hi, ep), event["value"])
                    elif code == "polyPressure":
                        add(start, order, 160, event["pitch"], event["value"])
                    elif code == "channelPressure":
                        add(start, order, 208, event["value"])
                    else:
                        require(False, "unsupported", "MIDI_EVENT", ep)
        if tid in merge:
            # Keep original event priorities until all channels are assembled.
            used = {(event["status"] & 15) + 1 for _, event in part}
            require(len(used) == 1 and used.isdisjoint(merged_channels),
                    "unsupported", "CHORD_PART_CHANNEL", path)
            merged_channels.update(used)
            if not merged:
                merged.append(meta(0, 3, opts["chordMarkerTrack"].encode()))
                streams.append(merged)
            merged.extend(part)
            continue
        if not part and not (keep_empty or (single and allow_empty)):
            warn("EMPTY_TRACK", path)
            continue
        if fmt:
            streams.append([meta(0, 3, track["name"].encode()), *part])
        else:
            conductor.extend(part)
    if merge:
        warn("CHORD_PARTS_MERGED", merge_path)
    result = []
    require(streams, "unsupported", "NO_PERFORMANCE", "/tracks")
    for stream in streams:
        stream.sort(key=lambda pair: (pair[1]["tick"], pair[0]))
        result.append([event for _, event in stream] + [meta(export_end, 47, b"")[1]])
    return dict(version=1, format=fmt, ppq=ppq, tracks=result)


def convert(src, dst, data, ids, opts, require, budget=smf.LIMIT):
    importing = src in smf.FILES
    require(isinstance(opts, dict) and set(opts) <= set(_options(dst))
            and (not importing or ids is None), "unsupported", "OPTION", "/options")
    warnings = {}

    def warn(code, path):
        warnings.setdefault(code, dict(code=code, path=path))

    marker = opts.get("chordMarkerTrack")
    stats = {}
    multi = opts.get("multiChannelChords", False)
    require(type(multi) is bool and (not multi or marker is not None),
            "invalid", "CHORD_OPTION", "/options/multiChannelChords")
    require("chordMarkerTrack" not in opts or isinstance(marker, str),
            "invalid", "CHORD_TRACK", "/options/chordMarkerTrack")
    if importing:
        model = smf.decode(data, smf.FILES.index(src), require)
        smf.encode(model, model["format"], require)
        overlap = opts.get("overlap", "reject")
        drums = opts.get("drumChannels", [])
        require(overlap in ("fifo", "reject", "retrigger") and isinstance(drums, list)
                and all(type(c) is int and 1 <= c <= 16 for c in drums) and len(set(drums)) == len(drums), "invalid", "OPTION", "/options")
        score = import_score(model, require, warn, overlap, drums, marker, opts, stats)
        output = json.dumps(score, ensure_ascii=False, separators=(",", ":")).encode()
        require(len(output) <= budget, "limit", "OUTPUT", "/")
        _inspect_edition_core(ByteSequence.capture(output, budget))
        require(json.loads(output) == score, "failed", "READBACK", "/")
        losses = ["non-performance metadata", "SysEx", "source IDs", "event order within a tick", "track grouping"]
    else:
        if src in (CORE, "ostf@5.4.0"):
            _inspect_edition_core(ByteSequence.capture(data, smf.LIMIT))
        else:
            parse_json(data)
        score = json.loads(data)
        require(score["format"] == "OSTF" and score["version"] == src.split("@")[1], "invalid", "BINDING", "/version")
        include_ends = opts.get("includeEventEnds", False)
        require(type(include_ends) is bool, "invalid", "OPTION", "/options/includeEventEnds")
        extent = None
        if include_ends or "duration" not in score["timeline"]:
            extent = _score_extent(score, require)
            if "duration" not in score["timeline"]:
                warn("DERIVED_DURATION", "/timeline/duration")
            elif extent > score["timeline"]["duration"]:
                warn("EXTENDED_DURATION", "/timeline/duration")
            score = dict(score, timeline=dict(score["timeline"], duration=extent))
        model = export_score(score, smf.FILES.index(dst), ids, opts, require, warn)
        original_chords = score.get("harmony", {}).get("chords", [])
        if marker is not None:
            harmony.insert(model, marker, original_chords, require)
        elif original_chords:
            warn("CHORD_LOSS", "/harmony/chords")
        compact = opts.get("runningStatus", False)
        require(type(compact) is bool, "invalid", "OPTION", "/options/runningStatus")
        output = smf.encode(model, model["format"], require, running_status=compact)
        reopened = smf.decode(output, model["format"], require)
        require(reopened == model, "failed", "READBACK", "/")
        # Readback checks all channel attacks, but the SMF itself retains the original track.
        def replay_warning(code, path):
            if code != "CHORD_TRACK_SPLIT":
                warn(code, path)

        score = import_score(reopened, require, replay_warning, "fifo", [], marker,
                             dict(multiChannelChords=multi), stats,
                             allow_empty=opts.get("allowEmptyPerformance", False))
        if marker is not None:
            restored = score["harmony"]["chords"]
            require(all(a["duration"] == b["duration"] for a, b in
                        zip(sorted(original_chords, key=lambda c: c["start"]), restored, strict=True)),
                    "unsupported", "CHORD_DURATION", "/harmony/chords")
        losses = ["lyrics", "audio", "mixer", "clip layout", "source IDs", "take history", "articulation", "routing"]
    warn("PERFORMANCE_ONLY", "/tracks")
    report = dict(profile="score-midi-v1", sourceSha256=sha256(data).hexdigest(),
                  outputSha256=sha256(output).hexdigest(), ppq=model["ppq"], projectionChecked=True,
                  tracks=len(score["tracks"]), notes=sum(len(t["clips"][0]["notes"]) for t in score["tracks"]),
                  notPreserved=losses)
    if importing:
        report.update(stats, overlap=overlap)
    if marker is not None:
        report["chordMarkers"] = len(score["harmony"]["chords"])
        if "chordTrackChannels" in stats:
            report["chordTrackChannels"] = stats["chordTrackChannels"]
    if not importing:
        report.update(smfTracks=len(model["tracks"]), conductorOmitted=opts.get("trackOnly", False))
        if "chordPartIds" in opts:
            report["chordPartIds"] = opts["chordPartIds"]
            losses.extend(["individual part names", "track grouping"])
        if compact:
            report["runningStatus"] = True
        if extent is not None:
            report["scoreExtentTick"] = extent
            report["endTick"] = opts.get("endTick", extent)
        elif "endTick" in opts:
            report["endTick"] = opts["endTick"]
        if not score["tracks"]:
            report["emptyPerformance"] = True
        if report["conductorOmitted"]:
            losses.extend(["song title", "tempo map", "meter map"])
    return dict(source=src, target=dst, trackIds=ids, options=opts, report=report,
                warnings=list(warnings.values())), output
