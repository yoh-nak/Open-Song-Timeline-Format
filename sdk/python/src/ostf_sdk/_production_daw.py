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
               "zeroGainAtMinus100Db"}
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
    source = "ostf@5.2.0" if legacy else score_daw.CORE
    meta, notes = score_daw.convert(source, archive.DAW, score, None,
                                    dict(profile=score_daw.PROFILE, missingVelocity=opts.get("missingVelocity", 92)),
                                    require, has_audio=bool(regions))
    model = archive.unpack(notes, require)
    _, root = archive.pack(model, require)
    structure = root.find("Structure")
    lanes = root.find("Arrangement/Lanes")
    core = json.loads(score)
    ppq = core["ppq"]
    tracks = {t["id"]: el for t, el in zip(core["tracks"], structure, strict=True)}
    groups = {lane.get("track"): lane.find("Clips") for lane in lanes}
    audio = {r["channelId"] for r in regions}
    targets = {}
    channels = session["channels"]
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
        ET.SubElement(strip, "Mute", value=str(ch["mute"]).lower())
        if not master:
            ET.SubElement(strip, "Pan", unit="normalized", value=str((1+ch["pan"])/2))
        routing.write_sends(strip, ch.get("sends", []), outputs)
        if zero_floor and ch["gainDb"] == -100:
            mapped.append(cp+"/gainDb")
            gain = "0"
        else:
            gain = str(10**(ch["gainDb"]/20))
        ET.SubElement(strip, "Volume", unit="linear", value=gain)
    require(seen == set(tracks), "unsupported", "UNROUTED_TRACK", doc)
    require(len(groups) <= 64, "limit", "TRACKS", doc)
    lane_map = {lane.get("track"): lane for lane in lanes}
    automated, ids = set(), set()
    for i, row in enumerate(session.get("automation", [])):
        cp = f"{doc}#/automation/{i}"
        target = row["target"]
        key = target.get("channelId")
        require(target.get("kind") == "channel" and target.get("parameter") == "pan" and key in strips
                and row["valueType"] == "number" and row["interpolation"] in ("step", "linear"),
                "unsupported", "AUTOMATION", cp)
        require(key not in automated and row["id"] and row["id"] not in ids,
                "invalid", "DUPLICATE", cp)
        ids.add(row["id"])
        automated.add(key)
        track, strip = strips[key]
        parameter = "pan-"+track
        strip.find("Pan").set("id", parameter)
        curve = ET.SubElement(lane_map[track], "Points", unit="normalized", timeUnit="beats")
        ET.SubElement(curve, "Target", parameter=parameter)
        mode = "hold" if row["interpolation"] == "step" else "linear"
        previous = -1
        require(row["points"], "invalid", "EMPTY", cp)
        for j, point in enumerate(row["points"]):
            at, value = point["atTick"], point["value"]
            require(type(at) is int and previous < at <= core["timeline"]["duration"]
                    and type(value) in (int, float) and -1 <= value <= 1,
                    "invalid", "PAN_POINT", cp+f"/points/{j}")
            previous = at
            ET.SubElement(curve, "RealPoint", time=beat(at, ppq), value=str((value+1)/2), interpolation=mode)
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
    expected = []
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
    model["project"] = archive.tree(root)
    output, _ = archive.pack(model, require, large)
    require(len(output) <= budget, "limit", "OUTPUT", "/")
    require(archive.unpack(output, require, large=large) == model, "failed", "READBACK", "/project")
    indices = {c: i for i, c in enumerate(root.iter("Clip"))}
    actual = {w["clip"]: w for w in archive.audio_windows(root, require)}
    for clip, start, count, rp in expected:
        window = actual[indices[clip]]
        require((window["startFrame"], window["frameCount"]) == (start, count),
                "unsupported", "SOURCE_WINDOW", rp)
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
    report["notPreserved"] = [k for k in report["notPreserved"] if k != "mixer and routing"]
    report["notPreserved"].extend(["other documents", "unused assets", "session and channel metadata"])
    report_zero_gain(report, meta["warnings"], mapped)
    timing.describe(report, rendered, fits)
    return meta, output
