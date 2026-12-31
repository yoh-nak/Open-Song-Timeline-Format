# SPDX-License-Identifier: MIT
"""OSTFP native region and melodic track projection. No filesystem resolution."""
from base64 import b64encode
from fractions import Fraction
from hashlib import sha256
import json
from xml.etree import ElementTree as ET

from . import _arrangement_archive as archive
from . import _score_daw as score_daw
from . import _daw_routing as routing
from . import _production_timing as timing
from ._dawproject import beat
from ._media_limits import ASSET_BYTES, MEDIA_BYTES
from ._note_exchange import LIMIT
from ._package import open_project
from ._zip import OstfpLimits

PROFILE = "production-daw-v1"


def _restore_audio_loops(snapshot, data, root, regions, clips, ppq, require):
    """Coalesce only consecutive native regions whose replay matches every source window."""
    path = "/options/audioLoopSnapshot"
    require(isinstance(snapshot, dict) and set(snapshot) == {"sourceSha256", "loops"},
            "invalid", "LOOP_SNAPSHOT", path)
    digest = snapshot["sourceSha256"]
    require(isinstance(digest, str) and len(digest) == 64 and all(c in "0123456789abcdef" for c in digest),
            "invalid", "LOOP_DIGEST", path+"/sourceSha256")
    require(digest == sha256(data).hexdigest(), "stale", "LOOP_SOURCE", path+"/sourceSha256")
    loops = snapshot["loops"]
    require(isinstance(loops, list) and 1 <= len(loops) <= 256 and
            len(json.dumps(snapshot, separators=(",", ":"))) <= 16384, "invalid", "LOOP_SNAPSHOT", path)
    parents = {c: group for group in root.iter("Clips") for c in group}
    prior = 0
    checks = {}
    for i, item in enumerate(loops):
        loc = f"{path}/loops/{i}"
        require(isinstance(item, dict) and set(item) == {"firstRegion", "count", "playFrame", "startFrame", "endFrame"}
                and all(type(n) is int and 0 <= n <= 2**53-1 for n in item.values()),
                "invalid", "LOOP_SNAPSHOT", loc)
        first = item["firstRegion"]
        stop = first + item["count"]
        require(prior <= first < stop <= len(regions) and item["startFrame"] < item["endFrame"],
                "invalid", "LOOP_RANGE", loc)
        prior = stop
        group = regions[first:stop]
        head = clips[first]
        require(head in parents, "unsupported", "LOOP_REGION", loc)
        parent = parents[head]
        at = group[0]["startTick"]
        for j, r in enumerate(group, first):
            require(parents.get(clips[j]) is parent and r["startTick"] == at and r["playbackMode"] == "native"
                    and all(r[k] == group[0][k] for k in ("sourceAssetId", "mute", "channelId"))
                    and (j == first or not r.get("fadeInTicks")) and (j == stop-1 or not r.get("fadeOutTicks")),
                    "unsupported", "LOOP_REGION", loc)
            at += r["durationTicks"]
        rate = int(head.find("Audio").get("sampleRate"))
        for attr, key in (("playStart", "playFrame"), ("loopStart", "startFrame"), ("loopEnd", "endFrame")):
            value = beat(item[key], rate)
            require(Fraction(value)*rate == item[key], "unsupported", "LOOP_GRID", loc)
            head.set(attr, value)
        head.set("duration", beat(at-group[0]["startTick"], ppq))
        if group[-1].get("fadeOutTicks"):
            head.set("fadeTimeUnit", "beats")
            head.set("fadeOutTime", beat(group[-1]["fadeOutTicks"], ppq))
        for child in clips[first+1:stop]:
            parent.remove(child)
        checks[head] = (loc, group)
    by_clip = {}
    for w in archive.audio_windows(root, require, loops=True):
        by_clip.setdefault(w["clip"], []).append(w)
    for index, clip in enumerate(root.iter("Clip")):
        if clip in checks:
            loc, group = checks[clip]
            windows = by_clip[index]
            require(len(windows) == len(group) and all(
                (w["startFrame"], w["frameCount"]) == (r["sourceStartFrame"], r["sourceFrameCount"])
                and abs(Fraction(w["startBeat"])*ppq-r["startTick"]) <= Fraction(1, 10**6)
                for w, r in zip(windows, group)), "unsupported", "LOOP_REPLAY", loc)
    return len(checks)



def zero_gain_policy(opts, require):
    enabled = opts.get("zeroGainAtMinus100Db", False)
    require(type(enabled) is bool, "invalid", "OPTION", "/options/zeroGainAtMinus100Db")
    return enabled


def report_zero_gain(report, warnings, paths):
    if paths:
        report["zeroGainAtMinus100Db"] = True
        report["zeroGainChannels"] = len(paths)
        report["notPreserved"].append("distinction between linear zero and the -100 dB fader floor")
        warnings.extend(dict(code="ZERO_GAIN_FLOOR", path=path) for path in paths)


def apply_snapshot(snapshot, data, channels, require):
    """Merge static controls into private channel copies. Never patch a bound document."""
    path = "/options/mixSnapshot"
    require(isinstance(snapshot, dict) and set(snapshot) <= {"sourceSha256", "tracks", "master", "audioTracks"},
            "invalid", "MIX_SNAPSHOT", path)
    digest = snapshot.get("sourceSha256")
    require(isinstance(digest, str) and len(digest) == 64 and all(c in "0123456789abcdef" for c in digest),
            "invalid", "MIX_DIGEST", path+"/sourceSha256")
    require(digest == sha256(data).hexdigest(), "stale", "MIX_SOURCE", path+"/sourceSha256")
    targets = {}
    for channel in channels:
        kind = channel["kind"]
        if kind == "bus":
            continue
        if kind == "master":
            key = ("master", None)
        elif kind == "audioTrack":
            key = ("audioTracks", channel["id"])
        else:
            key = ("tracks", channel["trackId"])
        require(key not in targets, "unsupported", "MIX_AMBIGUOUS", path)
        targets[key] = channel
    changes = []
    for name in ("tracks", "audioTracks"):
        items = snapshot.get(name, {})
        require(isinstance(items, dict), "invalid", "MIX_SNAPSHOT", path+"/"+name)
        for ident, values in items.items():
            pointer = ident.replace("~", "~0").replace("/", "~1")
            changes.append(((name, ident), values, path+"/"+name+"/"+pointer))
    if "master" in snapshot:
        changes.append((("master", None), snapshot["master"], path+"/master"))
    require(changes, "invalid", "MIX_EMPTY", path)
    midi = {}
    for key, values, location in changes:
        require(key in targets, "invalid", "MIX_TARGET", location)
        require(isinstance(values, dict) and values, "invalid", "MIX_VALUES", location)
        allowed = {"gainDb", "mute"}
        if key[0] != "master":
            allowed.update(("pan", "solo", "panAutomation"))
        if key[0] == "tracks":
            allowed.add("midiChannel")
        require(set(values) <= allowed, "unsupported", "MIX_FIELD", location)
        for field, value in values.items():
            where = location+"/"+field
            if field == "panAutomation":
                require(value is None or (isinstance(value, dict) and set(value) == {"interpolation", "points"}
                        and value["interpolation"] in ("step", "linear")
                        and isinstance(value["points"], list) and value["points"]),
                        "invalid", "MIX_PAN", where)
                if value is not None:
                    for i, point in enumerate(value["points"]):
                        require(isinstance(point, dict) and set(point) == {"atTick", "value"},
                                "invalid", "PAN_POINT", where+f"/points/{i}")
                targets[key]["_snapshotPan"] = (value, where)
                continue
            if field == "midiChannel":
                require(type(value) is int and 1 <= value <= 16, "invalid", "MIX_VALUE", where)
                midi[key[1]] = value
                continue
            if field in ("mute", "solo"):
                valid = type(value) is bool
            else:
                low, high = (-1, 1) if field == "pan" else (-100, 24)
                valid = type(value) in (int, float) and low <= value <= high
            require(valid, "invalid", "MIX_VALUE", where)
            targets[key][field] = value
            if field == "gainDb":
                targets[key]["_snapshotGainPath"] = where
    return midi, len(changes)


def describe_snapshot(meta, count):
    meta["report"]["mixSnapshotChannels"] = count
    meta["warnings"].append(dict(code="MIX_SNAPSHOT", path="/options/mixSnapshot"))


def write_controls(strip, ch, zero_floor, mapped, cp, outputs):
    master = ch["kind"] == "master"
    ET.SubElement(strip, "Mute", value=str(ch["mute"]).lower())
    if not master:
        ET.SubElement(strip, "Pan", unit="normalized", value=str((1+ch["pan"])/2))
    routing.write_sends(strip, ch.get("sends", []), outputs)
    if zero_floor and ch["gainDb"] == -100:
        mapped.append(ch.get("_snapshotGainPath", cp+"/gainDb"))
        gain = "0"
    else:
        gain = str(10**(ch["gainDb"]/20))
    ET.SubElement(strip, "Volume", unit="linear", value=gain)


def write_curve(lane, track, strip, row, cp, ppq, end, require, *, gain_db=None):
    gain = gain_db is not None
    parameter = ("gain-" if gain else "pan-")+track
    control = strip.find("Volume" if gain else "Pan")
    if gain:
        require(float(control.get("value")) > 0, "unsupported", "GAIN_SILENCE", cp)
        control.set("value", str(gain_db))
        control.set("unit", "decibel")
    control.set("id", parameter)
    curve = ET.SubElement(lane, "Points", unit=control.get("unit"), timeUnit="beats")
    ET.SubElement(curve, "Target", parameter=parameter)
    mode = "hold" if row["interpolation"] == "step" else "linear"
    previous = -1
    require(row["points"], "invalid", "EMPTY", cp)
    for j, point in enumerate(row["points"]):
        at, value = point["atTick"], point["value"]
        require(type(at) is int and previous < at <= end
                and type(value) in (int, float) and (-120 <= value <= 24 if gain else -1 <= value <= 1),
                "invalid", "GAIN_POINT" if gain else "PAN_POINT", cp+f"/points/{j}")
        previous = at
        ET.SubElement(curve, "RealPoint", time=beat(at, ppq), value=str(value if gain else (value+1)/2), interpolation=mode)


def snapshot_pan(ch, lane, track, strip, ppq, end, warnings, require):
    row, path = ch["_snapshotPan"]
    pan = strip.find("Pan")
    old = pan.attrib.pop("id", None)
    if old is not None:
        for curve in lane.findall("Points"):
            if curve.find("Target").get("parameter") == old:
                lane.remove(curve)
                warnings.append(dict(code="PAN_AUTOMATION_REPLACED", path=path))
    if row is not None:
        write_curve(lane, track, strip, row, path, ppq, end, require)
    return row is not None


def score_snapshot(req, data, require):
    """Add a host-provided static mix to the checked note-only projection."""
    opts = dict(req["options"])
    snapshot = opts.pop("mixSnapshot")
    zero = zero_gain_policy(opts, require)
    opts.pop("zeroGainAtMinus100Db", None)
    ids = req.get("trackIds")
    require(ids is None or isinstance(ids, list) and all(isinstance(k, str) for k in ids),
            "invalid", "TRACK_SELECTION", "/trackIds")
    from ._json import parse_json
    parse_json(data)
    score = json.loads(data)
    selected = set(ids) if ids is not None else None
    defaults = dict(gainDb=0, pan=0, mute=False, solo=False)
    channels = [dict(defaults, kind="track", trackId=t["id"]) for t in score["tracks"]
                if selected is None or t["id"] in selected]
    channels.append(dict(defaults, kind="master"))
    midi, count = apply_snapshot(snapshot, data, channels, require)
    meta, notes = score_daw.convert(req["source"], req["target"], data, ids, opts, require, midi=midi)
    model = archive.unpack(notes, require)
    _, root = archive.pack(model, require)
    structure = root.find("Structure")
    master = ET.SubElement(structure, "Track", name="Master")
    ET.SubElement(master, "Channel", role="master", id="master")
    mapped = []
    lane_map = {lane.get("track"): lane for lane in root.findall("Arrangement/Lanes/Lanes")}
    curves = 0
    for track, ch in zip(structure, channels, strict=True):
        strip = track.find("Channel")
        cp = "/options/mixSnapshot/master"
        if ch["kind"] == "track":
            cp = "/options/mixSnapshot/tracks/"+ch["trackId"].replace("~", "~0").replace("/", "~1")
            strip.set("destination", "master")
            strip.set("solo", str(ch["solo"]).lower())
        write_controls(strip, ch, zero, mapped, cp, {})
        if "_snapshotPan" in ch:
            key = track.get("id")
            curves += snapshot_pan(ch, lane_map[key], key, strip, score["ppq"],
                                   meta["report"].get("scoreExtentTick") or score["timeline"]["duration"],
                                   meta["warnings"], require)
    model["project"] = archive.tree(root)
    output, _ = archive.pack(model, require)
    require(len(output) <= LIMIT, "limit", "OUTPUT", "/")
    require(archive.unpack(output, require) == model, "failed", "READBACK", "/project")
    meta["options"] = req["options"]
    report = meta["report"]
    report.update(outputSha256=sha256(output).hexdigest(), staticMixChecked=True, panCurves=curves)
    report["notPreserved"].remove("mixer and routing")
    report["notPreserved"].append("mixer and routing outside the supplied static mix")
    describe_snapshot(meta, count)
    report_zero_gain(report, meta["warnings"], mapped)
    return meta, output


def convert(req, data, score, path, budget, require):
    opts = req["options"]
    legacy = req["source"] == "ostfp@1.2.0"
    printing = opts.get("renderRegions", False)
    require(type(printing) is bool, "invalid", "OPTION", "/options/renderRegions")
    silence = opts.get("silenceMutedPrints", False)
    require(type(silence) is bool and (not silence or printing),
            "invalid", "OPTION", "/options/silenceMutedPrints")
    allow_notes = opts.get("allowNoteOnly", False)
    require(type(allow_notes) is bool, "invalid", "OPTION", "/options/allowNoteOnly")
    zero_floor = zero_gain_policy(opts, require)
    mapped = []
    allowed = {"profile", "missingVelocity", "renderRegions", "silenceMutedPrints", "allowNoteOnly",
               "zeroGainAtMinus100Db", "mixSnapshot", "noteLoopTicks", "audioLoopSnapshot", "warpSnapshot", "audioLayoutSnapshot", "gainAutomation"}
    if legacy:
        allowed.add("omitHostExtensions")
    require(set(opts) <= allowed and "trackIds" not in req,
            "unsupported", "OPTION", "/options")
    large = budget > LIMIT
    limits = OstfpLimits(budget, 256, budget)
    if legacy:
        from ._legacy_production import read
        doc, session, placements, bindings = read(data, limits, score, require, allow_notes=allow_notes)
        require(type(opts.get("omitHostExtensions", False)) is bool, "invalid", "OPTION", "/options/omitHostExtensions")
        require(not session.get("hostExtensions") or opts.get("omitHostExtensions"),
                "unsupported", "SESSION_STATE", doc+"#/hostExtensions")
    else:
        project = open_project(data, limits)
        manifest = json.loads(project.read_member("manifest.json").copy_bytes())
        docs = [d for d in manifest["documents"] if d["role"] == "productionSession"]
        require(len(docs) == 1 and docs[0]["version"] == "0.8.0", "unsupported", "SESSION", "/documents")
        doc = docs[0]["path"]
        session = json.loads(project.read_member(doc).copy_bytes())
        require(project.production_routing is not None and not project.production_routing.issues,
                "invalid", "ROUTING", doc)
    for field in ("devices", "audioTakeGroups", "sidechainConnections"):
        require(not session.get(field), "unsupported", "SESSION_STATE", doc+"#/"+field)
    regions = session.get("audioRegions", [])
    require(isinstance(regions, list), "invalid", "ARRAY", doc+"#/audioRegions")
    require(regions or allow_notes, "unsupported", "NO_AUDIO", doc)
    require(regions or not session.get("assets"), "unsupported", "UNUSED_AUDIO", doc+"#/assets")
    require(len(regions) <= 256, "limit", "AUDIO_WINDOWS", doc)
    for i, region in enumerate(regions):
        rp = f"{doc}#/audioRegions/{i}"
        mode = region.get("playbackMode")
        require(mode == "native" or (mode == "fit" and region.get("pitchPolicy") in ("followRate", "preserve")),
                "unsupported", "REGION_EDIT", rp)
        require(printing or region["gainDb"] == 0, "unsupported", "REGION_EDIT", rp)
        require(type(region["gainDb"]) in (int, float) and -100 <= region["gainDb"] <= 24,
                "unsupported", "GAIN", rp+"/gainDb")
        require(type(region["mute"]) is bool, "invalid", "MUTE", rp)
    descriptors = {a["id"]: a for a in session["assets"]}
    if not legacy:
        placements = timing.placements(project, regions, descriptors, require)
    channels = [dict(ch) for ch in session["channels"]]
    midi = {}
    if "mixSnapshot" in opts:
        midi, snapshot_count = apply_snapshot(opts["mixSnapshot"], data, channels, require)
        require(not any(ch.get("trackId") in midi and any(
            r["channelId"] == ch["id"] for r in regions) for ch in channels),
            "unsupported", "MIX_AUDIO_MIDI", "/options/mixSnapshot/tracks")
    source = "ostf@5.2.0" if legacy else score_daw.CORE
    score_opts = dict(profile=score_daw.PROFILE, missingVelocity=opts.get("missingVelocity", 92))
    if "noteLoopTicks" in opts:
        score_opts["noteLoopTicks"] = opts["noteLoopTicks"]
    meta, notes = score_daw.convert(source, archive.DAW, score, None, score_opts,
                                    require, has_audio=bool(regions), midi=midi)
    model = archive.unpack(notes, require)
    _, root = archive.pack(model, require)
    structure = root.find("Structure")
    lanes = root.find("Arrangement/Lanes")
    core = json.loads(score)
    if "scoreExtentTick" in meta["report"]:
        core["timeline"]["duration"] = meta["report"]["scoreExtentTick"]
    ppq = core["ppq"]
    tracks = {t["id"]: el for t, el in zip(core["tracks"], structure, strict=True)}
    groups = {lane.get("track"): lane.find("Clips") for lane in lanes}
    audio = {r["channelId"] for r in regions}
    targets = {}
    masters = [c for c in channels if c["kind"] == "master"]
    require(len(masters) == 1, "unsupported", "MASTER", doc)
    outputs, returns = routing.destinations(channels, masters[0]["id"], require)
    strips = {}
    seen = set()
    for i, ch in enumerate(channels):
        cp = f"{doc}#/channels/{i}"
        require(not ch.get("deviceIds") and not ch.get("soloSafe"),
                "unsupported", "CHANNEL_STATE", cp)
        require(type(ch["mute"]) is bool and type(ch["solo"]) is bool, "invalid", "CHANNEL_STATE", cp)
        master = ch["kind"] == "master"
        if master:
            require(not ch["solo"] and ch["pan"] == 0, "unsupported", "MASTER", cp)
            strip = ET.SubElement(ET.SubElement(structure, "Track", name="Master"), "Channel",
                                  role="master", id="master")
        elif ch["kind"] == "bus":
            role = "effect" if ch["id"] in returns else "submix"
            bus = ET.SubElement(structure, "Track", name=ch.get("name") or ch["id"])
            strip = ET.SubElement(bus, "Channel", role=role, id=outputs[ch["id"]],
                                  audioChannels="2", destination="master")
        else:
            if ch["kind"] == "audioTrack":
                key = f"audio{i+1}"
                track = ET.SubElement(structure, "Track", id=key, name=ch.get("name") or ch["id"])
                strip = ET.SubElement(track, "Channel", role="regular", audioChannels="2")
                groups[key] = ET.SubElement(ET.SubElement(lanes, "Lanes", track=key), "Clips")
            else:
                require(ch["kind"] == "track" and ch["trackId"] in tracks and ch["trackId"] not in seen,
                        "unsupported", "TRACK", cp)
                seen.add(ch["trackId"])
                track = tracks[ch["trackId"]]
                strip = track.find("Channel")
            group = groups[track.get("id")]
            if ch["id"] in audio or ch["kind"] == "audioTrack":
                require(not group.findall("Clip/Notes"), "unsupported", "HYBRID_TRACK", cp)
                track.set("contentType", "audio")
                targets[ch["id"]] = group
            strips[ch["id"]] = (track.get("id"), strip)
            strip.set("destination", outputs[ch["outputChannelId"]])
            strip.set("solo", str(ch["solo"]).lower())
        require(-100 <= ch["gainDb"] <= 24 and -1 <= ch["pan"] <= 1, "unsupported", "LEVEL", cp)
        write_controls(strip, ch, zero_floor, mapped, cp, outputs)
    require(seen == set(tracks), "unsupported", "UNROUTED_TRACK", doc)
    require(len(groups) <= 64, "limit", "TRACKS", doc)
    lane_map = {lane.get("track"): lane for lane in lanes}
    gain_curves = opts.get("gainAutomation", False)
    require(type(gain_curves) is bool, "invalid", "OPTION", "/options/gainAutomation")
    levels = {ch["id"]: ch["gainDb"] for ch in channels}
    automated, gains, ids = set(), set(), set()
    for i, row in enumerate(session.get("automation", [])):
        cp = f"{doc}#/automation/{i}"
        target = row["target"]
        key = target.get("channelId")
        gain = gain_curves and target.get("parameter") == "gainDb"
        require(target.get("kind") == "channel" and (gain or target.get("parameter") == "pan") and key in strips
                and row["valueType"] == "number" and row["interpolation"] in ("step", "linear"),
                "unsupported", "AUTOMATION", cp)
        active_targets = gains if gain else automated
        require(key not in active_targets and row["id"] and row["id"] not in ids,
                "invalid", "DUPLICATE", cp)
        ids.add(row["id"])
        active_targets.add(key)
        track, strip = strips[key]
        write_curve(lane_map[track], track, strip, row, cp, ppq, core["timeline"]["duration"], require,
                    gain_db=levels[key] if gain else None)
    for ch in channels:
        if "_snapshotPan" in ch:
            key = ch["id"]
            track, strip = strips[key]
            active = snapshot_pan(ch, lane_map[track], track, strip, ppq, core["timeline"]["duration"],
                                  meta["warnings"], require)
            if active:
                automated.add(key)
            else:
                automated.discard(key)
    # The score projection pads its timeline with one empty clip. Keep only
    # the tail beyond the recording so the padding cannot cover real audio.
    if not meta["report"]["notes"]:
        last = max(r["startTick"] + r["durationTicks"] for r in regions)
        end = core["timeline"]["duration"]
        for group in groups.values():
            for padding in list(group):
                if padding.tag != "Clip" or len(padding):
                    continue
                if last >= end:
                    group.remove(padding)
                elif Fraction(padding.get("time")) < Fraction(last, ppq):
                    padding.set("time", beat(last, ppq))
                    padding.set("duration", beat(end-last, ppq))
    cache = {}
    edits = {}
    fits = 0
    seconds = archive.step_clock(root)[1]
    total = 0
    expected, clips = [], []
    require(len(descriptors) <= 64, "limit", "ASSETS", doc)
    for i, (r, pos) in enumerate(zip(regions, placements, strict=True)):
        rp = f"{doc}#/audioRegions/{i}"
        require(pos.channel_id in targets, "unsupported", "CHANNEL", rp)
        aid = pos.source_asset_id
        a = descriptors[aid]
        require(a["mediaType"] == "audio/wav" and a["audioChannels"] in (1, 2), "unsupported", "WAVE", rp)
        if aid not in cache:
            member = bindings[aid] if legacy else project.resolve_resource(doc, "productionAsset", aid)
            raw = member.copy_bytes()
            digest = sha256(raw).hexdigest()
            require(digest == a["sha256"], "invalid", "DIGEST", rp)
            key = "audio/"+digest+".wav"
            if key not in model["assets"]:
                total += len(raw)
                require(len(raw) <= ASSET_BYTES and total <= (MEDIA_BYTES if large else LIMIT),
                        "limit", "MEDIA", rp)
                model["assets"][key] = raw if large else b64encode(raw).decode()
            cache[aid] = key
        rate = pos.sample_rate_hz
        clip = ET.SubElement(targets[pos.channel_id], "Clip", name=r["id"], contentTimeUnit="seconds",
                             time=beat(r["startTick"], ppq), duration=beat(r["durationTicks"], ppq),
                             enable=str(not r["mute"]).lower(), playStart=beat(pos.source_start_frame, rate))
        for field in ("fadeIn", "fadeOut"):
            ticks = r.get(field+"Ticks", 0)
            require(type(ticks) is int and 0 <= ticks <= r["durationTicks"], "invalid", "FADE", rp)
            if ticks:
                clip.set("fadeTimeUnit", "beats")
                clip.set(field+"Time", beat(ticks, ppq))
        clips.append(clip)
        sound = ET.SubElement(clip, "Audio", sampleRate=str(rate), channels=str(a["audioChannels"]),
                              duration=beat(a["frameCount"], rate))
        ET.SubElement(sound, "File", path=cache[aid])
        fitted = r["playbackMode"] == "fit"
        if fitted:
            timing.fit_clip(clip, r, pos)
        if printing and (fitted or r["gainDb"] != 0 or
                         pos.source_frame_count != timing.frame_count(clip, rate, seconds)):
            item = dict(gainDb=r["gainDb"])
            if not fitted:
                item["sourceFrames"] = pos.source_frame_count
            edits[clip] = rp, item
        else:
            fits += int(fitted)
            expected.append((clip, pos.source_start_frame, pos.source_frame_count, rp))
    rendered = []
    if edits:
        model["project"] = archive.tree(root)
        archive.pack(model, require, large)
        rendered = timing.render(root, model, large, require, meta["warnings"], edits, silence_muted=silence)
    indices = {c: i for i, c in enumerate(root.iter("Clip"))}
    actual = {w["clip"]: w for w in archive.audio_windows(root, require)}
    for clip, start, count, rp in expected:
        window = actual[indices[clip]]
        require((window["startFrame"], window["frameCount"]) == (start, count),
                "unsupported", "SOURCE_WINDOW", rp)
    if "audioLayoutSnapshot" in opts:
        require(not edits, "unsupported", "LAYOUT_RENDER", "/options/audioLayoutSnapshot")
        meta["report"]["restoredAudioLayouts"] = timing.restore_layout(
            opts["audioLayoutSnapshot"], data, root, model, targets, ppq, large, require,
            strips=strips, duration=core["timeline"]["duration"], loop_snapshot="audioLoopSnapshot" in opts, warp_snapshot="warpSnapshot" in opts)
        if "noteMarkers" in opts["audioLayoutSnapshot"]:
            local = opts["audioLayoutSnapshot"]["noteMarkers"].values()
            meta["report"]["restoredEmptyClips"] = sum(
                len(row["tailMarkers"]) if "tailMarkers" in row else int("tailIndex" in row) for row in local)
            local_count = sum(len(row.get("localGroups", [])) for row in local)
            if local_count:
                meta["report"]["restoredLocalNoteGroups"] = local_count
            curve_count = sum(len(row.get("localCurves", [])) for row in local)
            if curve_count:
                meta["report"]["restoredLocalNoteCurves"] = curve_count
        if "noteReferences" in opts["audioLayoutSnapshot"]:
            ids = {notes.get("id") for notes in root.iter("Notes") if notes.get("id")}
            meta["report"]["restoredNoteReferences"] = sum(c.get("reference") in ids for c in root.iter("Clip"))
        if "noteEnvelopes" in opts["audioLayoutSnapshot"]:
            meta["report"]["restoredNoteEnvelopes"] = len(opts["audioLayoutSnapshot"]["noteEnvelopes"])
    if "warpSnapshot" in opts:
        require(not edits, "unsupported", "WARP_RENDER", "/options/warpSnapshot")
        meta["report"]["restoredWarps"] = timing.restore_warps(
            opts["warpSnapshot"], data, root, regions, clips, ppq, require)
    if "audioLoopSnapshot" in opts:
        require(not edits, "unsupported", "LOOP_RENDER", "/options/audioLoopSnapshot")
        meta["report"]["restoredAudioLoops"] = _restore_audio_loops(
            opts["audioLoopSnapshot"], data, root, regions, clips, ppq, require)
    model["project"] = archive.tree(root)
    output, _ = archive.pack(model, require, large)
    require(len(output) <= budget, "limit", "OUTPUT", "/")
    require(archive.unpack(output, require, large=large) == model, "failed", "READBACK", "/project")
    meta["warnings"].append(dict(code="PRODUCTION_PROJECTION", path=doc))
    if len(outputs) > 1:
        meta["warnings"].append(dict(code="ROUTING_REQUIRES_HOST_SUPPORT", path=doc+"#/channels"))
    if legacy:
        meta["warnings"].append(dict(code="LEGACY_PROJECTION", path=doc))
    if session.get("hostExtensions"):
        meta["warnings"].append(dict(code="HOST_EXTENSIONS_OMITTED", path=doc+"#/hostExtensions"))
        meta["report"]["notPreserved"].append("host extensions and dependent playback settings")
    meta.update(source=req["source"], options=opts)
    report = meta["report"]
    report.update(profile=PROFILE, sourceSha256=sha256(data).hexdigest(), scorePath=path,
                  scoreSha256=sha256(score).hexdigest(), outputSha256=sha256(output).hexdigest(),
                  assets=len(model["assets"]), audioRegions=len(regions), tracks=len(groups), routing=routing.summary(root),
                  staticMixChecked=True, panCurves=len(automated))
    if gain_curves:
        report["gainCurves"] = len(gains)
    report["notPreserved"] = [k for k in report["notPreserved"] if k != "mixer and routing"]
    report["notPreserved"].extend(["other documents", "unused assets", "session and channel metadata"])
    if "mixSnapshot" in opts:
        describe_snapshot(meta, snapshot_count)
    report_zero_gain(report, meta["warnings"], mapped)
    timing.describe(report, rendered, fits)
    return meta, output
