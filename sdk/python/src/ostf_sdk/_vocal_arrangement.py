"""Vocal arrangement projection. No host types, plug-ins or file I/O."""
from base64 import b64encode
from hashlib import sha256
from heapq import heappop, heappush
import json
import uuid
from xml.etree import ElementTree as ET

from ._json import parse_json
from ._note_exchange import LIMIT, export_timeline

SOURCES = ("ostf@5.1.0", "ostf@5.2.0", "ostf@5.4.0", "ostf@6.0.0")
TARGETS = ("svp@113", "vsqx@4", "ustx@0.6")
BLICK = 705600000
NS = "http://www.yamaha.co.jp/vocaloid/schema/vsq4/"


# Keep a single bounded projection budget on both directions. VSQX 4 has
# a smaller track space than the other two supported singing projects.
LANE_LIMITS = {"svp@113": 8192, "ustx@0.6": 8192, "vsqx@4": 16}
TRACK_LIMITS = {fmt: max(64, limit) for fmt, limit in LANE_LIMITS.items()}


def _lane_runs(rows, tracks, voices):
    """Group adjacent tracks only when their source indices advance in lockstep."""
    track_index = {key: i for i, key in enumerate(tracks)}
    voice_index = {key: i for i, key in enumerate(voices)}
    runs = []
    for row in rows:
        if row["line"] != 1:
            runs[-1]["lines"] += 1
            continue
        runs.append(dict(trackIndex=track_index[row["trackId"]],
                         voiceIndex=voice_index.get(row["voiceId"]),
                         part=row["part"], groups=1, lines=1))
    result = []
    for run in runs:
        if result:
            prev = result[-1]
            step = prev["groups"]
            voice = prev["voiceIndex"]
            if (run["part"] == prev["part"] and run["lines"] == prev["lines"]
                    and run["trackIndex"] == prev["trackIndex"] + step
                    and run["voiceIndex"] == (None if voice is None else voice + step)):
                prev["groups"] += 1
                continue
        result.append(run)
    return result


def _lane_refs(rows, tracks, voices):
    """One 24-bit reference per output line, even for an arbitrary permutation."""
    track_index = {key: i for i, key in enumerate(tracks)}
    voice_index = {key: i for i, key in enumerate(voices)}
    packed = bytearray()
    for row in rows:
        # A voice already binds its track. An unassigned line references the track itself.
        voice = row["voiceId"]
        index = track_index[row["trackId"]] if voice is None else voice_index[voice]
        ref = (index << 2) | (2 if voice is None else 0) | (row["part"] == "lead")
        packed.extend(ref.to_bytes(3, "big"))
    return b64encode(packed).decode("ascii")


UNASSIGNED_POLICIES = ("include", "exclude", "reject")


def routes():
    return [dict(source=s, target=t, profile="voices-v1", options=["profile", "voiceIds", "fallbackLyric", "parts", "primaryTrackId", "activeLyrics", "disabledClipLyrics", "fixedTriggerLyrics", "includeEventEnds", "compSelections", "performancePlanId", "vocalTrackSnapshot"],
                 vocalUnassignedPolicies=list(UNASSIGNED_POLICIES),
                 laneReports=["lanes", "laneRuns-v1", "laneRefs-v1"] if t != "vsqx@4" else ["lanes", "laneRefs-v1"],
                 parts=["all", "lead", "chorus"], maxPartNotes=8192, maxTracks=TRACK_LIMITS[t], maxLanes=LANE_LIMITS[t], constantTempo=False, meter="bar-boundary",
                 ppq=BLICK if t == TARGETS[0] else 480, codec="builtin")
            for s in SOURCES for t in TARGETS]


def _take_outputs(parsed, tracks, selected, opts, require, warn):
    """Check the saved state first. Only select existing materialized outputs."""
    from ._validation import _audit_core_take_groups

    choices = opts.get("compSelections", {})
    require(isinstance(choices, dict) and ("compSelections" not in opts or
            ("parts" in opts and choices)), "invalid", "COMP_SELECTION", "/options/compSelections")
    if "takeGroups" not in parsed and not choices:
        return {}, []
    issues = _audit_core_take_groups(parsed, 100000)
    if issues:
        require(False, "invalid", "TAKE_" + issues[0].code.upper().replace("-", "_"), issues[0].pointer)
    groups = parsed.get("takeGroups", [])
    require(len(groups) <= 256, "limit", "TAKE_GROUPS", "/takeGroups")
    require(set(choices) <= {g["id"] for g in groups}, "invalid", "COMP_SELECTION", "/options/compSelections")
    flags, report = {}, []
    for i, group in enumerate(groups):
        gid, tid = group["id"], group["trackId"]
        path = f"/takeGroups/{i}"
        saved = group["activeCompId"]
        choice = choices.get(gid, saved)
        if gid in choices:
            require(tid in selected and tracks[tid].get("trackType") != "drum" and
                    (choice is None or isinstance(choice, str) and
                     any(comp["id"] == choice for comp in group["comps"])),
                    "invalid", "COMP_SELECTION", "/options/compSelections")
            require(not parsed.get("clipChoices"), "unsupported", "CLIP_CHOICES", "/clipChoices")
        if tid not in selected:
            continue
        if choice != saved:
            warn("COMP_OVERRIDE", path + "/activeCompId")
        if "performancePlanId" in opts:
            if group.get("liveSelection"):
                warn("LIVE_SELECTION_OMITTED", path + "/liveSelection")
            continue
        if group.get("visitSelections") or group.get("liveSelection"):
            warn("STATIC_COMP", path)
        for comp in group["comps"]:
            for key in comp["outputClipIds"]:
                flags[tid, key] = comp["id"] == choice
        report.append(dict(groupId=gid, trackId=tid, savedCompId=saved, selectedCompId=choice))
    return flags, report


def project(data, source, target, ids, opts, require, *, output_limit=LIMIT):
    parsed = parse_json(data)
    score = json.loads(data)
    require(score["format"] == "OSTF" and score["version"] == source.split("@")[1],
            "invalid", "BINDING", "/version")
    require(set(opts) <= {"profile", "voiceIds", "fallbackLyric", "parts", "primaryTrackId", "activeLyrics", "disabledClipLyrics", "fixedTriggerLyrics", "includeEventEnds", "compSelections", "performancePlanId", "vocalTrackSnapshot"} and
            opts.get("profile", "voices-v1") == "voices-v1", "unsupported", "OPTION", "/options")
    warnings = [dict(code="NOTES_ONLY", path="/tracks")]
    seen = set()

    def warn(code, path):
        if code not in seen:
            warnings.append(dict(code=code, path=path))
            seen.add(code)

    def check(ok, path):
        require(ok, "invalid", "VALUE", path)

    def number(n, path, low=0, high=2**31-1):
        check(type(n) is int and low <= n <= high, path)
        return n

    def label(value, path):
        check(isinstance(value, str) and value.strip() and len(value) <= 512 and
              all(ord(c) >= 32 and c not in "\ufffe\uffff" for c in value), path)
        return value

    def index(items, path):
        check(isinstance(items, list), path)
        result = {label(x["id"], path): x for x in items}
        require(len(result) == len(items), "invalid", "DUPLICATE_ID", path)
        return result

    def select(values, pool, path):
        if values is None:
            return set(pool)
        check(isinstance(values, list) and values and len(set(values)) == len(values)
              and set(values) <= set(pool), path)
        return set(values)

    ppq = number(score["ppq"], "/ppq", 1, 1000000)
    scale = BLICK if target == TARGETS[0] else 480
    timeline, extent = export_timeline(score, opts, require, warn)
    tail_notes = 0
    duration = number(timeline["duration"], "/timeline/duration", 1)

    def tick(n, path):
        if n * scale % ppq:
            warn("ROUND_TICK", path)
        result = (2 * n * scale + ppq) // (2 * ppq)
        require(result <= (2**53-1 if scale == BLICK else 2**31-1-65536), "limit", "TIME", path)
        return result

    def clock(timeline):
        duration = timeline["duration"]
        tempos, meters = [], []
        for key in ("tempoChanges", "meterChanges"):
            events = timeline[key]
            check(isinstance(events, list) and events, "/timeline/" + key)
            prev = -1
            for i, e in enumerate(events):
                path = f"/timeline/{key}/{i}"
                at = number(e["at"], path, 0, duration)
                check(at > prev and (i or at == 0), path)
                require(e.get("interpolation", "step") == "step", "unsupported", "RAMP", path)
                if key == "tempoChanges":
                    bpm = e["bpm"]
                    check(type(bpm) in (int, float) and 0 < bpm <= 1000, path)
                    if target == "vsqx@4":
                        require(20 <= bpm <= 300, "unsupported", "BPM", path)
                        if round(bpm, 2) != bpm:
                            warn("ROUND_TEMPO", path)
                        bpm = round(bpm, 2)
                    pos = tick(at, path)
                    require(not tempos or pos > tempos[-1][0], "unsupported", "CLOCK_COLLISION", path)
                    tempos.append((pos, bpm))
                else:
                    bar = 0
                    if meters:
                        bar, num, den = meters[-1]
                        count, rem = divmod((at - prev) * den, ppq * 4 * num)
                        require(not rem, "unsupported", "MID_BAR", path)
                        bar += count
                    num = number(e["numerator"], path, 1, 32)
                    den = number(e["denominator"], path, 1, 32)
                    check(den & (den - 1) == 0, path)
                    meters.append((bar, num, den))
                prev = at

        return tempos, meters

    tempos, meters = clock(timeline)
    occurrences = None
    if "performancePlanId" in opts:
        require("parts" in opts and "compSelections" not in opts,
                "invalid", "PLAN_OPTIONS", "/options/performancePlanId")
    tracks = index(score["tracks"], "/tracks")
    require(len(tracks) <= TRACK_LIMITS[target], "limit", "TRACK_LIMIT", "/tracks")
    selected = select(ids, tracks, "/trackIds")
    live_tracks = {}
    if "vocalTrackSnapshot" in opts:
        path = "/options/vocalTrackSnapshot"
        snapshot = opts["vocalTrackSnapshot"]
        require("parts" in opts and isinstance(snapshot, dict) and set(snapshot) == {"sourceSha256", "tracks"},
                "invalid", "VOCAL_SNAPSHOT", path)
        digest = snapshot["sourceSha256"]
        require(isinstance(digest, str) and len(digest) == 64 and all(c in "0123456789abcdef" for c in digest),
                "invalid", "VOCAL_DIGEST", path+"/sourceSha256")
        require(digest == sha256(data).hexdigest(), "stale", "VOCAL_SOURCE", path+"/sourceSha256")
        live_tracks = snapshot["tracks"]
        require(isinstance(live_tracks, dict) and live_tracks and set(live_tracks) <= selected,
                "invalid", "VOCAL_TRACKS", path+"/tracks")
        for tid, row in live_tracks.items():
            loc = path+"/tracks/"+tid.replace("~", "~0").replace("/", "~1")
            require(tracks[tid].get("trackType") == "melodic", "unsupported", "VOCAL_TRACK", loc)
            require(isinstance(row, dict) and row and set(row) <= {"vocal", "name", "unassignedNotes"}
                    and row.get("vocal", True) is True, "invalid", "VOCAL_FIELDS", loc)
            if "unassignedNotes" in row:
                require(row["unassignedNotes"] in UNASSIGNED_POLICIES,
                        "invalid", "VOCAL_POLICY", loc+"/unassignedNotes")
            if "name" in row:
                label(row["name"], loc+"/name")
        warn("VOCAL_TRACK_SNAPSHOT", path)
    comp_flags, comp_report = _take_outputs(parsed, tracks, selected, opts, require, warn)
    lyrics = score.get("lyrics", {})
    if "performancePlanId" in opts:
        from ._vocal_visits import project as project_visits
        occurrences, played, expanded, plan_report = project_visits(
            parsed, timeline, opts["performancePlanId"], require, warn)
        tempos, meters = clock(expanded)
    if target == "vsqx@4" and len(meters) > 1:
        warn("METER_READER_RISK", "/timeline/meterChanges/1")
    voices = index(lyrics.get("voices", []), "/lyrics/voices")
    units = index(lyrics.get("units", []), "/lyrics/units")
    phrases = index(lyrics.get("phrases", []), "/lyrics/phrases") if "parts" in opts else {}
    chosen = select(opts.get("voiceIds"), voices, "/options/voiceIds")
    if ids is not None:
        check(len(ids) <= TRACK_LIMITS[target], "/trackIds")
    if "voiceIds" in opts:
        check(opts["voiceIds"] and all(voices[v]["trackId"] in selected for v in chosen), "/options/voiceIds")
    fallback = label(opts.get("fallbackLyric", "la"), "/options/fallbackLyric")
    part = opts.get("parts")
    explicit = "parts" in opts
    active = opts.get("activeLyrics", False)
    check(type(active) is bool and (not active or explicit), "/options/activeLyrics")
    disabled_clips = opts.get("disabledClipLyrics", False)
    check(type(disabled_clips) is bool and (not disabled_clips or active), "/options/disabledClipLyrics")
    hidden = {}
    hidden_count = 0
    trigger_lyrics = opts.get("fixedTriggerLyrics", False)
    check(type(trigger_lyrics) is bool and (not trigger_lyrics or active), "/options/fixedTriggerLyrics")
    triggers = set()
    sounding_triggers = set()
    trigger_count = 0
    inactive = {}
    filtered = 0
    if explicit:
        check(part in ("all", "lead", "chorus"), "/options/parts")
    primary = None
    by_track = {}
    for key, voice in voices.items():
        check(voice["trackId"] in tracks, "/lyrics/voices")
        by_track.setdefault(voice["trackId"], []).append(key)
    if explicit:
        primary = opts.get("primaryTrackId", score.get("song", {}).get("primaryMelodyTrackId"))
        if primary is None and "primaryTrackId" not in opts:
            primary = next((tid for tid, t in tracks.items()
                            if t.get("role", "").lower() in ("lead", "melody")), None)
        else:
            check(isinstance(primary, str) and primary in tracks, "/options/primaryTrackId")
        require(primary is None or tracks[primary].get("trackType") != "drum", "unsupported",
                "PRIMARY_DRUM", "/options/primaryTrackId")
    else:
        require("primaryTrackId" not in opts, "unsupported", "OPTION", "/options/primaryTrackId")
    def part_for(tid, owner):
        role = voices.get(owner, {}).get("role", "").lower()
        candidates = by_track.get(tid, [])
        if tid == primary:
            if len(candidates) <= 1 or owner is None or (not role and owner == candidates[0]):
                return "lead"
        if (primary is None or tid == primary) and role in ("lead", "melody"):
            return "lead"
        return "chorus"

    notes, owners, words = {}, {}, {}
    excluded = set()

    def bind(key, voice, path):
        check(key in notes and voice in voices and voices[voice]["trackId"] == notes[key][0], path)
        assigned = owners.setdefault(key, set())
        if assigned and voice not in assigned:
            require(explicit, "unsupported", "MULTIPLE_VOICES", path)
            warn("SHARED_NOTE", path)
        assigned.add(voice)
        require(len(assigned) <= 8192, "limit", "NOTES", path)

    for i, (tid, track) in enumerate(tracks.items()):
        path = f"/tracks/{i}"
        if tid not in selected:
            warn("EXCLUDED_TRACK", path)
            if explicit:
                excluded.update(n["id"] for c in track.get("clips", []) for n in c.get("notes", []))
            continue
        if explicit and track.get("trackType") == "drum":
            warn("EXCLUDED_DRUM", path)
            excluded.update(n["id"] for c in track.get("clips", []) for n in c.get("notes", []))
            continue
        for j, clip in enumerate(track["clips"]):
            cp = f"{path}/clips/{j}"
            check(type(clip.get("enabled", True)) is bool, cp)
            enabled = comp_flags.get((tid, clip.get("id")), clip.get("enabled", True))
            if occurrences is not None:
                enabled = (tid, clip.get("id")) in played
            if not enabled:
                warn("DISABLED" if occurrences is None else "OUTSIDE_PERFORMANCE", cp)
                if explicit:
                    # Comp alternatives and skipped visits are not ordinary muted clips.
                    eligible = (disabled_clips and occurrences is None and not clip.get("enabled", True)
                                and not parsed.get("takeGroups"))
                    for n in clip["notes"]:
                        key = n["id"]
                        if eligible and (trigger_lyrics or n.get("pitchRole") != "fixedTrigger"):
                            if n.get("pitchRole") == "fixedTrigger":
                                triggers.add(key)
                            check(key not in excluded, cp)
                            hidden[key] = tid
                        excluded.add(key)
                continue
            require(not any(clip.get(k) for k in ("loop", "loopStart", "loopEnd", "loopLength", "playStart")),
                    "unsupported", "CLIP", cp)
            offset = number(clip["start"], cp)
            size = number(clip["duration"], cp, 1)
            for k, n in enumerate(clip["notes"]):
                np = f"{cp}/notes/{k}"
                key = label(n["id"], np)
                check(key not in notes, np)
                start = number(n["start"], np, -offset)
                end = start + number(n["duration"], np, 1)
                check(offset + end <= duration, np)
                if end > size:
                    check(extent is not None, np)
                    require(occurrences is None and not parsed.get("takeGroups"),
                            "unsupported", "CLIP_TAIL", np)
                    warn("NOTE_BEYOND_CLIP", np)
                    tail_notes += 1
                if explicit and (n.get("enabled") is False or n.get("pitchRole") == "fixedTrigger"):
                    trigger = n.get("pitchRole") == "fixedTrigger"
                    if trigger and trigger_lyrics:
                        check(type(n.get("enabled", True)) is bool, np)
                        triggers.add(key)
                        if n.get("enabled", True):
                            sounding_triggers.add(key)
                    if active and (not trigger or trigger_lyrics):
                        check(key not in excluded, np)
                        inactive[key] = (tid, offset + start)
                    excluded.add(key)
                    warn("EXCLUDED_NOTE", np)
                    continue
                require(n.get("enabled", True) is True, "unsupported", "DISABLED_NOTE", np)
                notes[key] = (tid, offset + start, offset + end, n, np, j)
            for perf in clip.get("vocalPerformances", []):
                check(perf["voiceId"] in voices and voices[perf["voiceId"]]["trackId"] == tid, cp)
                performed = perf.get("noteIds", []) if explicit else perf["noteIds"]
                check(isinstance(performed, list) and len(performed) == len(set(performed)), cp)
                for key in performed:
                    if key in excluded:
                        continue
                    bind(key, perf["voiceId"], cp)
                    check(notes[key][-1] == j, cp)
    check(not excluded.intersection(notes), "/tracks")
    unscoped = set()
    for i, link in enumerate(lyrics.get("alignments", [])):
        path = f"/lyrics/alignments/{i}"
        voice = link.get("voiceId")
        if voice is None:
            require(explicit and "voiceId" not in link, "unsupported", "UNSCOPED_LYRICS", path)
        elif voices[voice]["trackId"] not in selected:
            continue
        keys = link["noteIds"]
        parts = [units[u] for u in link["unitIds"]]
        check(keys and parts and isinstance(keys, list) and len(set(keys)) == len(keys), path)
        for key in keys:
            if key in excluded:
                continue
            check(key in notes, path)
            if voice is None:
                unscoped.add(notes[key][0])
            else:
                bind(key, voice, path)
        if explicit and voice is not None:
            for unit in parts:
                phrase = phrases.get(unit.get("phraseId"))
                require(phrase and phrase.get("documentId") == voices[voice].get("documentId"),
                        "invalid", "LYRIC_DOCUMENT", path)
        if not any(key in notes for key in keys):
            continue
        missing = excluded.intersection(keys)
        paired = len(keys) == len(parts)
        muted = missing.intersection(hidden)
        if missing:
            require(active and all(k in inactive or k in hidden for k in missing),
                    "unsupported", "PARTIAL_ALIGNMENT", path)
            tids = {notes[k][0] if k in notes else hidden[k] if k in hidden else inactive[k][0]
                    for k in keys}
            require(len(tids) == 1, "unsupported", "PARTIAL_ALIGNMENT", path)
            trigger_links = missing.intersection(triggers)
            if trigger_links:
                require(voice is None, "unsupported", "PARTIAL_ALIGNMENT", path)
                trigger_count += len(trigger_links)
                warn("FIXED_TRIGGER_LYRICS", path)
            filtered += len(missing)
            if missing - sounding_triggers:
                warn("INACTIVE_LYRIC_NOTES", path)
            if muted:
                hidden_count += len(muted)
                warn("LYRIC_LINK_ORDER", path)
        # Without all onsets, keep the complete link in declared order before filtering.
        if not muted:
            keys = sorted(keys, key=lambda k: notes[k][1] if k in notes else inactive[k][1])
        if all("start" in unit for unit in parts):
            parts.sort(key=lambda unit: unit["start"])
        text = [u.get("text", "").strip() or u.get("pronunciation", "").strip() for u in parts]
        if any(u.get("pronunciation") or u.get("phonetics") for u in parts):
            warn("PRONUNCIATION_LOSS", path)
        if missing:
            if paired:
                text = [word for key, word in zip(keys, text, strict=True) if key not in missing]
            # Enabled triggers consume a slot in a held lyric, never a sung pitch.
            keys = [key for key in keys if key not in missing or (not paired and key in sounding_triggers)]
        if not paired:
            warn("GROUPED_LYRICS", path)
            text = ["".join(text)] + ["-"] * (len(keys) - 1)
        for key, word in zip(keys, text, strict=True):
            if key in triggers:
                continue
            pair = (voice, key)
            if pair in words:
                require(explicit, "unsupported", "MULTIPLE_LYRICS", path)
                warn("JOINED_LYRICS", path)
            words[pair] = words.get(pair, "") + word
            check(len(words[pair]) <= 512, path)

    groups = {}
    roles = {}
    unassigned = dict(included=0, excluded=0)
    event_count = 0
    for key, (tid, start, end, n, path, _) in notes.items():
        if occurrences is not None and key not in occurrences:
            continue
        candidates = by_track.get(tid, [])
        assigned = owners.get(key)
        if assigned:
            targets = sorted(assigned)
        elif len(candidates) == 1:
            targets = candidates
        elif explicit:
            vocal = (candidates or tid == primary or tid in unscoped or ids is not None or
                     live_tracks.get(tid, {}).get("vocal") or
                     tracks[tid].get("role", "").lower() in ("vocal", "vocals", "chorus", "backing", "backing vocal"))
            if not vocal:
                warn("EXCLUDED_TRACK", path)
                continue
            if candidates:
                warn("UNASSIGNED_VOICE", path)
            targets = [None]
        else:
            require(not candidates, "unsupported", "VOICE_MAPPING", path)
            targets = [None]
        for owner in targets:
            if owner not in chosen and ("voiceIds" in opts or (voices and not explicit)):
                warn("EXCLUDED_VOICE", path)
                continue
            voice = voices.get(owner, {})
            if explicit:
                roles[tid, owner] = part_for(tid, owner)
                if part != "all" and part != roles[tid, owner]:
                    warn("EXCLUDED_PART", path)
                    continue
            elif owner is None:
                require(ids is not None, "unsupported", "SELECT_TRACK", "/trackIds")
            if owner is None and len(candidates) > 1:
                policy = live_tracks.get(tid, {}).get("unassignedNotes")
                if policy is not None:
                    require(policy != "reject", "unsupported", "UNASSIGNED_VOICE", path)
                    if policy == "exclude":
                        unassigned["excluded"] += 1
                        warn("EXCLUDED_UNASSIGNED", path)
                        continue
                    unassigned["included"] += 1
            word = words.get((owner, key), words.get((None, key)))
            if not word:
                warn("DEFAULT_LYRIC", path)
                word = "m" if voice.get("vocalProfile", {}).get("deliveryMode") == "hum" else fallback
            pitch = number(n["pitch"], path, 0, 127)
            velocity = number(n.get("velocity", 64), path, 0, 127)
            gates = occurrences[key] if occurrences is not None else [(start, end)]
            for attack, release in gates:
                begin, stop = tick(attack, path), tick(release, path)
                require(stop > begin, "unsupported", "COLLAPSED_NOTE", path)
                event_count += 1
                require(not explicit or event_count <= 8192, "limit", "NOTES", path)
                event = (begin, stop - begin, pitch, label(word, path), velocity)
                groups.setdefault((tid, owner), []).append((attack, release, event, path))

    lane_map = []
    if explicit:
        order = [(tid, owner) for tid in tracks for owner in [*by_track.get(tid, []), None]]
        groups = {pair: groups[pair] for pair in order if pair in groups}
    lanes = []
    for (tid, owner), events in groups.items():
        name = label(voices.get(owner, {}).get("name") or live_tracks.get(tid, {}).get("name")
                     or tracks[tid].get("name") or tid, "/tracks")
        lines = []
        # Keep first-fit lane numbering even when several notes end out of order.
        busy = []
        free = []
        # Allocate in source time. Rounding to a coarser target grid can
        # disguise an overlap or make two distinct attacks appear simultaneous.
        for attack, release, event, path in sorted(events, key=lambda e: e[0]):
            while busy and busy[0][0] <= attack:
                _, index_free, _ = heappop(busy)
                heappush(free, index_free)
            if busy and busy[0][2] == event[0]:
                warn("ROUNDED_OVERLAP", path)
            if free:
                lane_index = heappop(free)
                line = lines[lane_index]
            else:
                lane_index = len(lines)
                require(len(lanes) < LANE_LIMITS[target], "limit", "LANES", "/tracks")
                line = []
                lines.append(line)
                if len(lines) > 1:
                    warn("SPLIT_POLYPHONY", "/tracks")
                if explicit:
                    lane_map.append(dict(trackId=tid, voiceId=owner, part=roles[tid, owner], line=len(lines)))
                lanes.append((name if len(lines) == 1 else f"{name} {len(lines)}", line))
            line.append(event)
            heappush(busy, (release, lane_index, event[0] + event[1]))
    require(lanes, "unsupported", "NO_NOTES", "/tracks")
    if "voiceIds" in opts:
        require(chosen == {v for _, v in groups}, "unsupported", "EMPTY_VOICE", "/options/voiceIds")
    title = label(score.get("song", {}).get("title") or "Untitled", "/song/title")
    require(sum(len(e[3].encode()) + 100 for _, line in lanes for e in line) <= output_limit,
            "limit", "OUTPUT", "/tracks")
    output = encode(target, title, tempos, meters, lanes)
    require(len(output) <= output_limit, "limit", "OUTPUT", "/tracks")
    expected = [(name, [e if target == "vsqx@4" else e[:4] for e in line]) for name, line in lanes]
    require(decode(target, output) == (tempos, meters, expected), "failed", "READBACK", "/target")
    exported_tracks = {tid for tid, _ in groups}
    for i, tid in enumerate(tracks):
        if tid in selected and tid not in exported_tracks:
            warn("NO_EXPORTED_NOTES", f"/tracks/{i}")
    report = dict(profile="voices-v1", maxLanes=LANE_LIMITS[target], projectionChecked=True, sourceSha256=sha256(data).hexdigest(),
                  outputSha256=sha256(output).hexdigest(), tracks=len(lanes), notes=sum(len(x) for _, x in lanes),
                  notPreserved=["audio", "mixer", "expression", "phonemes", "takes", "voice banks",
                                "source IDs", "clip boundaries"] + ([] if target == "vsqx@4" else ["velocity"]))
    if extent is not None:
        report.update(scoreExtentTick=extent, notesBeyondClip=tail_notes)
    if occurrences is not None:
        report["performancePlan"] = plan_report
        report["notPreserved"].append("performance plan structure and live choices")
    if comp_report:
        report["compSelections"] = comp_report
        require(len(json.dumps(comp_report).encode()) <= 24576, "limit", "COMP_REPORT", "/takeGroups")
    if active:
        report["filteredLyricLinks"] = filtered
        if disabled_clips:
            report["disabledClipLyricLinks"] = hidden_count
        if trigger_lyrics:
            report["fixedTriggerLyricLinks"] = trigger_count
        if trigger_count:
            report["notPreserved"].append("fixed trigger links and any lyrics assigned to them")
        if filtered > trigger_count:
            report["notPreserved"].append("inactive note links within partial lyric alignments")
    if live_tracks:
        if any("unassignedNotes" in row for row in live_tracks.values()):
            report["unassignedNotes"] = unassigned
            if unassigned["excluded"]:
                report["notPreserved"].append("unassigned notes on shared vocal tracks")
        report["vocalSnapshotTracks"] = len(live_tracks)
        report["vocalSnapshotExported"] = len(set(live_tracks) & exported_tracks)
    if explicit:
        report["primaryTrackId"] = primary
        if len(lane_map) <= 512:
            report["lanes"] = lane_map
        else:
            report.update(laneReport="laneRuns-v1", laneRuns=_lane_runs(lane_map, tracks, voices))
        # Retain existing reports when they fit. Account for ASCII escapes in send().
        if (len(json.dumps(report, ensure_ascii=False).encode()) > 49152 or
                len(json.dumps(report, separators=(",", ":"))) > 49152):
            report.pop("lanes", None)
            report.pop("laneRuns", None)
            report.update(laneReport="laneRefs-v1", laneRefs=_lane_refs(lane_map, tracks, voices))
        require(len(json.dumps(report, ensure_ascii=False).encode()) <= 49152,
                "limit", "LANE_REPORT", "/lyrics/voices")
    return dict(source=source, target=target, trackIds=ids, options=opts, warnings=warnings, report=report), output


def encode(target, title, tempos, meters, lanes):
    def dump(value):
        return json.dumps(value, ensure_ascii=False, separators=(",", ":"))

    if target == "svp@113":
        time = dict(tempo=[dict(position=t, bpm=b) for t, b in tempos],
                    meter=[dict(index=i, numerator=n, denominator=d) for i, n, d in meters])
        tracks = []
        for i, (name, line) in enumerate(lanes):
            uid = str(uuid.uuid5(uuid.NAMESPACE_URL, dump([title, i, name, line])))
            notes = [dict(onset=t, duration=d, pitch=p, lyrics=y, phonemes="", attributes={})
                     for t, d, p, y, _ in line]
            tracks.append(dict(name=name, dispOrder=i, dispColor="ff4488ff", renderEnabled=True,
                               mixer=dict(gainDecibel=0, pan=0, mute=False, solo=False, display=True),
                               mainGroup=dict(uuid=uid, name=name, notes=notes), groups=[],
                               mainRef=dict(groupID=uid, blickOffset=0, pitchOffset=0, isInstrumental=False,
                                            database=dict(name="", language="", phoneset=""), dictionary="", voice={})))
        return dump(dict(version=113, time=time, tracks=tracks, library=[],
                         renderConfig=dict(destination="./", filename="export", numChannels=1, bitDepth=16,
                                           sampleRate=44100, aspirationFormat="noAspiration",
                                           exportMixDown=True))).encode() + b"\0"
    if target == "ustx@0.6":
        obj = dict(ustx_version="0.6", name=title, resolution=480,
                   time_signatures=[dict(bar_position=i, beat_per_bar=n, beat_unit=d) for i, n, d in meters],
                   tempos=[dict(position=t, bpm=b) for t, b in tempos],
                   tracks=[], voice_parts=[], wave_parts=[])
        for i, (name, line) in enumerate(lanes):
            obj["tracks"].append(dict(track_name=name, track_color="Blue", singer="", phonemizer=""))
            notes = [dict(position=t, duration=d, tone=p, lyric=y) for t, d, p, y, _ in line]
            obj["voice_parts"].append(dict(name=name, track_no=i, position=0, duration=sum(line[-1][:2]),
                                           notes=notes, curves=[]))
        # Embedded hosts can replace the process-wide JSON encoder. Keep the
        # standalone USTX byte layout even after other codecs are loaded.
        return "".join(f"{key}: " + json.dumps(value, separators=(", ", ": ")) + "\n"
                       for key, value in obj.items()).encode()

    def add(parent, tag, **fields):
        child = ET.SubElement(parent, tag)
        for key, value in fields.items():
            ET.SubElement(child, key).text = str(value)
        return child

    def style(parent, tag):
        node = add(parent, tag)
        for key, value in dict(accent=50, bendDep=8, bendLen=0, decay=50, fallPort=0, opening=127, risePort=0).items():
            ET.SubElement(node, "v", id=key).text = str(value)

    root = ET.Element("vsq4", xmlns=NS)
    add(root, "vender").text = "OSTF SDK"
    add(root, "version").text = "4.0.0.3"
    voice = add(add(root, "vVoiceTable"), "vVoice", bs=0, pc=0, id="0"*16, name="Select a voice")
    add(voice, "vPrm", bre=0, bri=0, cle=0, gen=0, ope=0)
    mixer = add(root, "mixer")
    add(mixer, "masterUnit", oDev=0, rLvl=0, vol=0)
    mix = dict(iGin=0, sLvl=0, sEnable=0, m=0, s=0, pan=64, vol=0)
    for i in range(len(lanes)):
        add(mixer, "vsUnit", tNo=i, **mix)
    add(mixer, "monoUnit", **mix)
    add(mixer, "stUnit", iGin=0, m=0, s=0, vol=0)
    master = add(root, "masterTrack", seqName=title, comment="", resolution=480, preMeasure=1)
    lead = 1920 * meters[0][1] // meters[0][2]
    for i, n, d in meters:
        add(master, "timeSig", m=i + int(i > 0), nu=n, de=d)
    for t, b in tempos:
        add(master, "tempo", t=t + (lead if t else 0), v=round(b*100))
    for i, (name, line) in enumerate(lanes):
        track = add(root, "vsTrack", tNo=i, name=name, comment="")
        part = add(track, "vsPart", t=lead, playTime=sum(line[-1][:2]), name=name, comment="")
        add(part, "sPlug", id="ACA9C502-A04B-42b5-B2EB-5CEA36D16FCE", name="VOCALOID2 Compatible Style",
            version="3.0.0.1")
        style(part, "pStyle")
        add(part, "singer", t=0, bs=0, pc=0)
        for t, d, p, y, velocity in line:
            style(add(part, "note", t=t, dur=d, n=p, v=velocity, y=y, p="a"), "nStyle")
    add(root, "monoTrack")
    add(root, "stTrack")
    return ET.tostring(root, encoding="utf-8", xml_declaration=True)


def decode(target, data):
    """Read the emitted subset only. Not a general external file reader."""
    if target == "svp@113":
        obj = json.loads(data.rstrip(b"\0"))
        time = obj["time"]
        return ([(t["position"], t["bpm"]) for t in time["tempo"]],
                [(m["index"], m["numerator"], m["denominator"]) for m in time["meter"]],
                [(t["name"], [(n["onset"], n["duration"], n["pitch"], n["lyrics"])
                              for n in t["mainGroup"]["notes"]]) for t in obj["tracks"]])
    if target == "ustx@0.6":
        obj = {k: json.loads(v) for k, v in (line.split(":", 1) for line in data.decode().split("\n") if line)}
        return ([(t["position"], t["bpm"]) for t in obj["tempos"]],
                [(m["bar_position"], m["beat_per_bar"], m["beat_unit"]) for m in obj.get("time_signatures", obj.get("time_signature"))],
                [(obj["tracks"][p["track_no"]]["track_name"],
                  [(n["position"] + p["position"], n["duration"], n["tone"], n["lyric"]) for n in p["notes"]])
                 for p in obj["voice_parts"]])
    root = ET.fromstring(data)
    for node in root.iter():
        node.tag = node.tag.removeprefix("{" + NS + "}")

    def num(node, key):
        return int(node.findtext(key))

    master = root.find("masterTrack")
    meters = [(max(0, num(m, "m") - 1), num(m, "nu"), num(m, "de")) for m in master.findall("timeSig")]
    lead = 1920 * meters[0][1] // meters[0][2]
    return ([(max(0, num(t, "t") - lead), num(t, "v") / 100) for t in master.findall("tempo")], meters,
            [(t.findtext("name"), [(num(n, "t") + num(part, "t") - lead, num(n, "dur"), num(n, "n"),
                                    n.findtext("y"), num(n, "v"))
                                   for part in t.findall("vsPart") for n in part.findall("note")])
             for t in root.findall("vsTrack")])
