# SPDX-License-Identifier: MIT
"""Build and reopen an OSTFP Production Session from separate note and WAV tracks."""
from base64 import b64decode
from fractions import Fraction
from hashlib import sha256
import json
from math import log10

from . import ByteSequence
from . import _arrangement_archive as archive
from . import _score_daw as score_daw
from . import _daw_routing as routing
from . import _daw_timing as clip_timing
from . import _production_timing as timing
from ._note_exchange import LIMIT
from ._package import open_project, package_score
from ._production_daw import PROFILE, report_zero_gain, zero_gain_policy
from ._zip import OstfpLimits, _write_stored_ostfp


def _write_legacy(score, project_id, channels, automation, regions, descriptors, assets, bindings, files, limits, require):
    """Emit the bounded 5.2 score and 0.5 session directly from the DAW clip projection."""
    from ._zip import read_zip

    def member(obj):
        return ByteSequence.capture(json.dumps(obj, ensure_ascii=False, separators=(",", ":")).encode(), LIMIT)

    clock = score["timeline"]
    require(all(p["numerator"] <= 64 and p["denominator"] <= 64 for p in clock["meterChanges"]),
            "unsupported", "LEGACY_METER", "/timeline/meterChanges")
    tracks = []
    for t in score["tracks"]:
        tracks.append(dict(id=t["id"], name=t["name"], trackType=t["trackType"], midi=t["midi"],
                           clips=t["clips"]))
    core = member(dict(format="OSTF", version="5.2.0", ppq=score["ppq"], song=dict(title=score["song"]["title"]),
                       timeline=clock, tracks=tracks, resources=[], soundSlots=score["soundSlots"], harmony=dict(chords=[], scales=[]),
                       lyrics=dict(documents=[], units=[], phrases=[], alignments=[], voices=[])))
    score_hash = core.identify().sha256
    session = member(dict(profile="OSTF-Production-Session", profileVersion="0.5.0",
                          score=dict(formatVersion="5.2.0", sha256=score_hash), channels=channels, devices=[],
                          assets=list(descriptors.values()), audioRegions=regions,
                          **({"automation": automation} if automation else {})))
    manifest = member(dict(packageFormat="OSTFP", packageVersion="1.2.0", projectId=project_id,
                           title=score["song"]["title"], assets=assets, bindings=bindings,
                           score=dict(path="score.ostf", format="OSTF", version="5.2.0", sha256=score_hash),
                           documents=[dict(id="session", role="productionSession", path="session.json",
                                           family="OSTF-Production-Session", version="0.5.0",
                                           sha256=session.identify().sha256, required=True)]))
    mime = ByteSequence.capture(b"application/vnd.ostf-project+zip", LIMIT)
    package = _write_stored_ostfp("score.ostf", mime, manifest, core, [("session.json", session), *files], limits)
    actual = read_zip(package, limits)
    expected = {"mimetype": mime, "manifest.json": manifest, "score.ostf": core, "session.json": session, **dict(files)}
    require(actual.keys() == expected.keys() and all(actual[k].identify() == v.identify() for k, v in expected.items()),
            "failed", "READBACK", "/manifest.json")
    return package.copy_bytes()


def _route_envelopes(root, require, info, issues):
    """Resolve outer lanes by parameter identity, preserving the order of each track's clips."""
    from xml.etree import ElementTree as ET
    path = "/project/Arrangement/Lanes"
    top = root.find("Arrangement/Lanes")
    owners = {param.get("id"): track.get("id") for track in root.findall("Structure/Track")
              for param in track.findall("Channel/*") if param.tag in ("Pan", "Volume") and param.get("id")
              and track.find("Channel").get("role", "regular") == "regular"}
    groups, seen = {}, set()
    moved = nested = 0

    def visit(lane, inherited, depth):
        nonlocal moved, nested
        current = lane.get("track", inherited)
        for child in lane:
            if child.tag == "Lanes":
                nested += int(depth > 0)
                visit(child, current, depth+1)
                continue
            if child.tag == "Points":
                target = child.find("Target").get("parameter")
                owner = owners.get(target)
                require(owner, "unsupported", "AUTOMATION_TARGET", path+"/Points")
                require(target not in seen, "unsupported", "AUTOMATION_CONFLICT", path+"/Points")
                seen.add(target)
                moved += int(owner != current)
            else:
                require(child.tag == "Clips" and current and "track" not in child.attrib,
                        "unsupported", "LANE", path)
                owner = current
            groups.setdefault(owner, []).append(child)

    visit(top, None, 0)
    if moved or nested or top.findall("Points"):
        top[:] = []
        for track, children in groups.items():
            ET.SubElement(top, "Lanes", track=track).extend(children)
        info.update(routedEnvelopes=moved, groupedLanes=nested)
        issues.append(dict(code="AUTOMATION_ROUTED", path=path))


def convert(req, data, budget, require):
    opts = req.get("options", {})
    require(isinstance(opts, dict) and set(opts) <= {"profile", "ppq", "projectId", "renderRegions", "allowNoteOnly", "drumChannels", "drumMapping", "zeroGainAtMinus100Db", "resolveNoteLoops", "resolveAudioLoops", "resolveClipTiming", "resolveLaneAutomation", "resolveNotes", "splitBranchNoteWindows", "splitInlineNoteWindows", "preserveEmptyClips", "gainAutomation", "renderVolumeAutomation", "splitWarpMarkers", "linearizeMixedPan", "linearizeLocalPan", "extendAutomationTail"}
            and opts.get("profile", PROFILE) == PROFILE and "trackIds" not in req,
            "unsupported", "OPTION", "/options")
    zero_floor = zero_gain_policy(opts, require)
    mapped = []
    drums, mapping = score_daw.drum_channels(opts, require)
    ppq = opts.get("ppq", 480)
    require(type(ppq) is int and 1 <= ppq <= 960000, "invalid", "PPQ", "/options/ppq")
    project_id = opts.get("projectId", "project-"+sha256(data).hexdigest()[:24])
    require(isinstance(project_id, str) and project_id, "invalid", "PROJECT_ID", "/options/projectId")
    large = budget > LIMIT
    model = archive.unpack(data, require, large=large)
    _, root = archive.pack(model, require, large)
    allow_notes = opts.get("allowNoteOnly", False)
    require(type(allow_notes) is bool, "invalid", "OPTION", "/options/allowNoteOnly")
    require(model["assets"] or allow_notes, "unsupported", "NO_AUDIO", "/assets")
    printing = opts.get("renderRegions", False)
    require(type(printing) is bool, "invalid", "OPTION", "/options/renderRegions")
    print_volume = opts.get("renderVolumeAutomation", False)
    require(type(print_volume) is bool and not (print_volume and opts.get("gainAutomation")),
            "invalid", "OPTION", "/options/renderVolumeAutomation")
    require(not print_volume or printing, "unsupported", "RENDER_REGIONS", "/options/renderRegions")
    split = opts.get("splitWarpMarkers", False)
    require(type(split) is bool and not (printing and split), "invalid", "OPTION", "/options/splitWarpMarkers")
    warp_groups = []
    issues = []
    flatten = opts.get("resolveClipTiming", False)
    require(type(flatten) is bool, "invalid", "OPTION", "/options/resolveClipTiming")
    local_curves = opts.get("resolveLaneAutomation", False)
    require(type(local_curves) is bool, "invalid", "OPTION", "/options/resolveLaneAutomation")
    require(not local_curves or flatten, "unsupported", "RESOLVE_CLIP_TIMING", "/options/resolveClipTiming")
    linearize = opts.get("linearizeMixedPan", False)
    local_pan = opts.get("linearizeLocalPan", False)
    require(type(linearize) is bool, "invalid", "OPTION", "/options/linearizeMixedPan")
    require(type(local_pan) is bool, "invalid", "OPTION", "/options/linearizeLocalPan")
    require(not local_pan or local_curves, "unsupported", "RESOLVE_LANE_AUTOMATION", "/options/resolveLaneAutomation")
    local_changes = {} if local_pan else None
    shared_layouts = (timing.capture_shared_lanes(root, ppq, note_envelopes=local_curves and not linearize, issues=issues)
                      if flatten and not printing else {})
    preserve_empty = opts.get("preserveEmptyClips", False)
    require(type(preserve_empty) is bool, "invalid", "OPTION", "/options/preserveEmptyClips")
    require(not (preserve_empty and printing), "unsupported", "OPTION", "/options/preserveEmptyClips")
    local_markers = timing.capture_local_markers(root, ppq, issues) if preserve_empty else {}
    lane_count, split_refs = clip_timing.lane_clocks(root, require)
    require(flatten or (not lane_count and root.find(".//Points[@timeUnit='seconds']") is None), "unsupported", "RESOLVE_CLIP_TIMING", "/options/resolveClipTiming")
    split_options = {True: "splitBranchNoteWindows", False: "splitInlineNoteWindows"}
    capture = flatten and not printing and opts.get("resolveNotes") is True
    selected = {}
    for shared, name in split_options.items():
        enabled = opts.get(name, False)
        require(type(enabled) is bool, "invalid", "OPTION", "/options/" + name)
        if enabled:
            require(capture, "unsupported", "OPTION", "/options/" + name)
            selected[shared] = name
    references = (timing.capture_note_references(root, ppq=ppq, standalone=False in selected, split_shared=True in selected)
                  if capture else [])
    note_windows = {}
    split_counts = {}
    for shared, name in selected.items():
        leaves_count = trees_count = 0
        for bindings, _, key, leaves, extra in references:
            if key is None and bool(bindings) == shared:
                require(extra["branch"] is not None and all(bindings.values()),
                        "unsupported", "LAYOUT_NOTE_BRANCH", "/options/" + name)
                extra["splitWindows"] = True
                note_windows.update(timing.branch_windows(leaf for leaf, _ in leaves))
                leaves_count += len(leaves)
                trees_count += 1
        # Shared branches already count their own inline sources. Avoid double counting
        # when the caller asks for both policies and all owners are inside such branches.
        if not trees_count:
            covered = not shared and True in selected and any(
                bindings and "sourceLeaves" in extra for bindings, _, _, _, extra in references)
            require(covered, "unsupported", "LAYOUT_NOTE_BRANCH", "/options/" + name)
        split_counts[shared] = (trees_count, leaves_count)
    stops = score_daw.note_stops(root, require, notes=opts.get("resolveNotes") is True,
                                 loops=opts.get("resolveNotes") is True or opts.get("resolveNoteLoops") is True)
    if stops[1] or lane_count:
        model["project"] = archive.tree(root)
    layouts = timing.capture_layout(root) if flatten else {}
    layouts.update(shared_layouts)
    expand_audio = opts.get("resolveAudioLoops", False)
    require(type(expand_audio) is bool, "invalid", "OPTION", "/options/resolveAudioLoops")
    timing_info = {}
    note_spans = {"arrangementOrder": bool(selected)} if references else None
    if flatten:
        timing_info = clip_timing.inspect(root, archive.step_clock, require, resolve=True,
                                          lane_automation=local_curves, resolve_notes=opts.get("resolveNotes") is True,
                                          linearize_pan=linearize, local_changes=local_changes,
                                          keep_audio_loops=expand_audio and not printing, note_spans=note_spans,
                                          branch_windows=note_windows, marker_tracks=local_markers)
        for key, code in (("panTargets", "MATERIALIZED_PAN"), ("volumeTargets", "MATERIALIZED_VOLUME"), ("mergedTargets", "MERGED_AUTOMATION")):
            if key in timing_info:
                issues.append(dict(code=code, path="/project/Arrangement/Lanes"))
        if "secondsAutomation" in timing_info or "expandedClips" in timing_info or any(timing_info[k] for k in ("audioReferences", "playStops", "secondsGroups")):
            model["project"] = archive.tree(root)
            _, root = archive.pack(model, require, large)
            issues.append(dict(code="CLIP_TIMING_RESOLVED", path="/project/Arrangement"))
    if local_curves:
        _route_envelopes(root, require, timing_info, issues)
    resolve = opts.get("resolveNoteLoops", False)
    require(type(resolve) is bool, "invalid", "OPTION", "/options/resolveNoteLoops")
    loops = [c for c in root.iter("Clip") if "loopStart" in c.attrib and c.find("Notes") is not None]
    materialize = opts.get("resolveNotes", False)
    require(type(materialize) is bool, "invalid", "OPTION", "/options/resolveNotes")
    require(not materialize or flatten, "unsupported", "RESOLVE_CLIP_TIMING", "/options/resolveClipTiming")
    candidates = score_daw.loop_candidates(root, ppq) if (resolve or materialize) and loops else {}
    if materialize:
        require(all(n.get("timeUnit", "beats") == "beats" and "track" not in n.attrib
                    for n in root.iter("Notes")), "unsupported", "NOTE_CLIP", "/project/Arrangement")
        archive.resolve_notes(model, root, require)
        issues.append(dict(code="NOTES_RESOLVED", path="/project/Arrangement/Lanes"))
    elif resolve and loops:
        archive.resolve_notes(model, root, require, loop_notes_only=True)
    if (resolve or materialize) and loops:
        issues.append(dict(code="NOTE_LOOPS_EXPANDED", path="/project/Arrangement/Lanes"))
    rendered = timing.render(root, model, large, require, issues, print_volume=print_volume,
                             print_loops=expand_audio) if printing else []
    if print_volume:
        layouts = {}
    gain_curves = opts.get("gainAutomation", False)
    require(type(gain_curves) is bool, "invalid", "OPTION", "/options/gainAutomation")
    extend_tail = opts.get("extendAutomationTail", False)
    require(type(extend_tail) is bool, "invalid", "OPTION", "/options/extendAutomationTail")
    mixed = []
    pan_targets, gain_targets, automation = {}, {}, []
    windows, audio_loops = {}, []
    for window in archive.audio_windows(root, require, loops=expand_audio):
        windows.setdefault(window["clip"], []).append(window)
    indices = {c: i for i, c in enumerate(root.iter("Clip"))}
    warnings = {}

    def warn(code, path):
        if code != "MIXER_LOSS":
            warnings.setdefault(code, dict(code=code, path=path))

    def ticks(value, path):
        v = Fraction(value)*ppq
        require(abs(round(v)-v) <= Fraction(1, 10**6), "unsupported", "OFF_GRID", path)
        return round(v)

    if "ppq" not in opts:
        warn("DEFAULT_PPQ", "/options/ppq")
    warn("PRODUCTION_PROJECTION", "/project")
    channels, descriptors, regions, assets, bindings, files = [], {}, [], [], [], []
    regular = {}
    masters = [t.find("Channel") for t in root.findall("Structure/Track") if t.find("Channel").get("role") == "master"]
    require(len(masters) <= 1, "unsupported", "MASTER", "/project/Structure")
    structure = root.find("Structure")
    master_id = masters[0].get("id") if masters else None
    buses = routing.read_buses(structure, master_id, require)
    route_counts = routing.summary(root)
    if route_counts["sends"] or buses:
        warn("ROUTING_REQUIRES_HOST_SUPPORT", "/project/Structure")
    for i, track in enumerate(list(structure)):
        path = f"/project/Structure/Track[{i+1}]"
        strip = track.find("Channel")
        master = strip.get("role") == "master"
        require(strip.get("audioChannels", "2") == "2", "unsupported", "CHANNELS", path)
        bus = strip.get("role") in ("submix", "effect")
        dest = strip.get("destination")
        output = "master"
        if dest is not None:
            require(not master and (dest == master_id or (dest in buses and buses[dest][0] == "submix")),
                    "unsupported", "OUTPUT", path)
            if dest in buses:
                output = buses[dest][1]
        if master:
            require(strip.find("Sends") is None, "unsupported", "MASTER", path)
            identifier = "master"
        elif bus:
            identifier = buses[strip.get("id")][1]
        else:
            key = track.get("id")
            require(key and key not in regular and track.get("contentType", "notes") in ("audio", "notes"),
                    "unsupported", "TRACK", path)
            regular[key] = (f"strip{len(regular)+1}", track.get("contentType") == "audio")
            identifier = regular[key][0]
            track.set("contentType", "notes")
        for field in ("Mute", "Volume", "Pan"):
            require(len(strip.findall(field)) <= 1, "unsupported", "DUPLICATE", path)
        vol, pan, mute = strip.find("Volume"), strip.find("Pan"), strip.find("Mute")
        level = 0
        if vol is not None:
            require(vol.get("unit") in ("decibel", "linear"), "unsupported", "VOLUME", path)
            level = float(vol.attrib["value"])
            vp = path + "/Channel/Volume/@value"
            if vol.get("unit") == "linear" and level == 0:
                require(zero_floor, "unsupported", "SILENT_GAIN", vp)
                mapped.append(vp)
                level = -100
            else:
                if vol.get("unit") == "linear":
                    level = 20*log10(level)
                # Never fold a finite source level into the reserved silence value.
                require(not zero_floor or level != -100, "unsupported", "GAIN_FLOOR_COLLISION", vp)
        require(-100 <= level <= 24 and (pan is None or pan.get("unit") == "normalized"),
                "unsupported", "LEVEL", path)
        channel = dict(id=identifier, kind="master" if master else "track",
                       audioChannels=2, gainDb=level, pan=0 if pan is None else 2*float(pan.attrib["value"])-1,
                       mute=mute is not None and mute.get("value") == "true", solo=strip.get("solo") == "true",
                       soloSafe=False, deviceIds=[])
        if master:
            require(not channel["solo"] and channel["pan"] == 0, "unsupported", "MASTER", path)
        elif bus:
            require(not channel["solo"] and channel["pan"] == 0, "unsupported", "BUS", path)
            channel.update(kind="bus", outputChannelId=output)
            if track.get("name"):
                channel["name"] = track.get("name")
            structure.remove(track)
        else:
            sends = routing.read_sends(strip, buses, identifier, req["target"] == "ostfp@1.2.0", require, path)
            if sends:
                channel["sends"] = sends
            if gain_curves and vol is not None and vol.get("id"):
                gain_targets[key] = vol.get("id")
            if pan is not None and pan.get("id"):
                pan_targets[key] = pan.get("id")
            channel.update(trackId=f"t{len(regular)}", outputChannelId=output)
        channels.append(channel)
    used = {s["targetChannelId"] for c in channels for s in c.get("sends", [])}
    require(all(role != "effect" or key in used for role, key in buses.values()),
            "unsupported", "UNUSED_RETURN", "/project/Structure")
    if not masters:
        channels.append(dict(id="master", kind="master", audioChannels=2, gainDb=0, pan=0,
                             mute=False, solo=False, soloSafe=False, deviceIds=[]))
        warn("DEFAULT_MASTER", "/project/Structure")
    require(all(el.tag == "Lanes" for el in root.find("Arrangement/Lanes")),
            "unsupported", "LANE", "/project/Arrangement/Lanes")
    for lane in root.findall("Arrangement/Lanes/Lanes"):
        path = "/project/Arrangement/Lanes"
        require(lane.get("track") in regular and all(el.tag in ("Clips", "Points") for el in lane),
                "unsupported", "LANE", path)
        channel, sound = regular[lane.get("track")]
        for curve in lane.findall("Points"):
            target = curve.find("Target").get("parameter")
            track = lane.get("track")
            gain = bool(target and target == gain_targets.get(track))
            targets = gain_targets if gain else pan_targets
            unit = curve.get("unit")
            require(target and target == targets.pop(track, None)
                    and unit in (("decibel", "linear") if gain else ("normalized",)),
                    "unsupported", "AUTOMATION", path)
            points = curve.findall("RealPoint")
            modes = {p.get("interpolation") for p in points}
            if not gain and local_changes and target in local_changes:
                mixed.append(channel)
                for location in local_changes[target]:
                    issues.append(dict(code="LOCAL_PAN_LINEARIZED", path=location,
                                       parameter=target, channelId=channel))
            if not gain and linearize and modes == {"hold", "linear"}:
                mixed.append(channel)
                issues.append(dict(code="PAN_LINEARIZED", path=path+"/Points",
                                   parameter=target, channelId=channel))
                modes = {"linear"}
            require(len(modes) == 1 and modes <= {"hold", "linear"}, "unsupported", "INTERPOLATION", path)
            # Linear amplitude ramps are not linear in dB. Only plateaus can change units exactly.
            if gain and unit == "linear":
                require(modes == {"hold"}, "unsupported", "GAIN_INTERPOLATION", path)
                warn("GAIN_TO_DB", path)
            values = []
            for point in points:
                at = ticks(point.attrib["time"], path)
                require(not values or at > values[-1]["atTick"], "unsupported", "GAIN_GRID" if gain else "PAN_GRID", path)
                value = float(point.attrib["value"])
                if gain:
                    if unit == "linear":
                        require(value > 0, "unsupported", "GAIN_SILENCE", path)
                        value = 20*log10(value)
                    require(-120 <= value <= 24, "unsupported", "GAIN_POINT", path)
                else:
                    value = 2*value-1
                values.append(dict(atTick=at, value=value))
            automation.append(dict(id=("gain-" if gain else "pan-")+channel, valueType="number", points=values,
                                   interpolation="linear" if "linear" in modes else "step",
                                   target=dict(kind="channel", channelId=channel, parameter="gainDb" if gain else "pan")))
            lane.remove(curve)
        for group in lane:
            require(group.get("timeUnit", "beats") == "beats" and "track" not in group.attrib,
                    "unsupported", "LANE", path)
            for c in group:
                cp = f"project.xml//Clip[{indices[c]+1}]"
                looped = expand_audio and "loopStart" in c.attrib and c.find("Audio") is not None
                require(("loopStart" not in c.attrib or looped) and not {"playStop", "reference"} & set(c.attrib),
                        "unsupported", "CLIP", cp)
                if not len(c):
                    continue
                if c[0].tag == "Notes":
                    require(not any(attr in c.attrib for attr in ("fadeInTime", "fadeOutTime")),
                            "unsupported", "NOTE_FADE", cp)
                    require(not sound and "playStart" not in c.attrib and "track" not in c[0].attrib and
                            c.get("contentTimeUnit", "beats") == "beats", "unsupported", "NOTE_CLIP", cp)
                    continue
                warped = c[0].tag == "Warps"
                if warped:
                    timing.check_warp(c, require, cp, False, split=split)
                require(sound and (warped or (c[0].tag == "Audio" and "track" not in c[0].attrib
                        and c.get("contentTimeUnit") == "seconds")) and c.get("fadeTimeUnit", "beats") == "beats",
                        "unsupported", "AUDIO_CLIP", cp)
                audio = c[0].find("Audio") if warped else c[0]
                name = audio.find("File").attrib["path"]
                if name not in descriptors:
                    key = f"wave{len(assets)+1}"
                    raw = model["assets"][name] if large else b64decode(model["assets"][name], validate=True)
                    rate = int(audio.attrib["sampleRate"])
                    require(int(audio.attrib["channels"]) in (1, 2), "unsupported", "CHANNELS", cp)
                    digest = sha256(raw).hexdigest()
                    descriptors[name] = dict(id=key, uri=name, purpose="audioSource", mediaType="audio/wav",
                                             sha256=digest, sampleRateHz=rate, audioChannels=int(audio.attrib["channels"]),
                                             frameCount=round(Fraction(audio.attrib["duration"])*rate))
                    assets.append(dict(id=key, path=name, purpose="audioSource", mediaType="audio/wav",
                                       sha256=digest, sizeBytes=len(raw)))
                    bindings.append(dict(assetId=key, documentPath="session.json", resourceKind="productionAsset",
                                         resourceId=key))
                    files.append((name, ByteSequence.capture(raw, budget)))
                parts = windows[indices[c]]
                if warped and split and len(c[0].findall("Warp")) > 2:
                    parts = timing.split_warp(c, parts[0], require, cp)
                    warp_groups.append(dict(firstRegion=len(regions), count=len(parts)))
                    issues.append(dict(code="WARP_MARKERS_SPLIT", path=cp))
                require(len(regions)+len(parts) <= 256, "limit", "AUDIO_WINDOWS", cp)
                start = ticks(c.attrib["time"], cp)
                end = start + ticks(c.attrib["duration"], cp)
                if looped:
                    rate = parts[0]["sampleRate"]
                    audio_loops.append(dict(firstRegion=len(regions), count=len(parts),
                                            playFrame=int(Fraction(c.get("playStart", "0")) * rate),
                                            startFrame=int(Fraction(c.get("loopStart")) * rate),
                                            endFrame=int(Fraction(c.get("loopEnd")) * rate)))
                    issues.append(dict(code="AUDIO_LOOPS_EXPANDED", path=cp))
                elif not warped:
                    first = parts[0]
                    require(abs(Fraction(c.get("playStart", "0"))*first["sampleRate"]-first["startFrame"])
                            <= Fraction(1, 10**6), "unsupported", "FRAME_GRID", cp)
                boundaries = [start, *(ticks(w["startBeat"], cp) for w in parts[1:]), end]
                for index, window in enumerate(parts):
                    at, stop = boundaries[index:index+2]
                    require(stop > at, "unsupported", "OFF_GRID", cp)
                    region = dict(id=f"region{len(regions)+1}", channelId=channel, sourceAssetId=descriptors[name]["id"],
                                  startTick=at, durationTicks=stop-at,
                                  sourceStartFrame=window["startFrame"], sourceFrameCount=window["frameCount"],
                                  gainDb=0, mute=c.get("enable") == "false", playbackMode="native")
                    if warped:
                        region.update(playbackMode="fit", pitchPolicy="preserve" if window["warp"]["preservePitch"]
                                      else "followRate")
                    for field, edge in (("fadeIn", 0), ("fadeOut", len(parts)-1)):
                        if index == edge and field+"Time" in c.attrib:
                            fade = ticks(c.get(field+"Time"), cp)
                            require(0 <= fade <= stop-at, "unsupported", "FADE", cp)
                            if fade:
                                region[field+"Ticks"] = fade
                    regions.append(region)
                c.remove(c[0])
    require((regions or allow_notes) and len(files) == len(model["assets"]), "unsupported", "LAYOUT", "/project")
    clip_ids = {} if candidates else None
    minimum = 0
    if extend_tail and automation:
        minimum = 1 + max(row["points"][-1]["atTick"] for row in automation)
        require(minimum <= 2**31-1, "limit", "AUTOMATION_END", "/project/Arrangement")
    score = score_daw.recover(dict(title=model["title"], assets={}), root, ppq, require, warn,
                              has_audio=bool(regions), clip_ids=clip_ids, minimum_duration=minimum)
    for row in automation:
        require(row["points"][-1]["atTick"] <= score["timeline"]["duration"], "unsupported",
                "GAIN_END" if row["target"]["parameter"] == "gainDb" else "PAN_END", "/project/Arrangement")
    projected = score_daw.project(score, None, 92, require, warn, has_audio=bool(regions))
    score_daw.map_drums(score, drums, mapping, warn)

    def encode(obj):
        return json.dumps(obj, ensure_ascii=False, separators=(",", ":")).encode()

    limits = OstfpLimits(budget, 256, budget)
    raw = encode(score)
    require(len(raw) <= LIMIT, "limit", "SCORE_SIZE", "/score")
    base = package_score(raw, limits, project_id, score["song"]["title"])
    manifest = json.loads(base.read_member("manifest.json").copy_bytes())
    session = dict(profile="OSTF-Production-Session", profileVersion="0.8.0",
                   score=dict(formatVersion="6.0.0", sha256=manifest["score"]["sha256"]),
                   channels=channels, devices=[], assets=list(descriptors.values()), audioRegions=regions,
                   **({"automation": automation} if automation else {}))
    content = encode(session)
    manifest.update(assets=assets, bindings=bindings, documents=[dict(id="session", path="session.json",
                    role="productionSession", family=session["profile"], version="0.8.0",
                    sha256=sha256(content).hexdigest(), required=True)])
    files.insert(0, ("session.json", ByteSequence.capture(content, LIMIT)))
    output = _write_stored_ostfp(base.score_path, base.read_member("mimetype"), ByteSequence.capture(encode(manifest), LIMIT),
                                 base.score.original, files, limits).copy_bytes()
    checked = open_project(output, limits)
    require(checked.score.original.copy_bytes() == raw and checked.read_member("session.json").copy_bytes() == content
            and checked.production_routing is not None and not checked.production_routing.issues,
            "failed", "READBACK", "/session")
    timing.placements(checked, regions, {a["id"]: a for a in descriptors.values()}, require)
    for a in descriptors.values():
        member = checked.resolve_resource("session.json", "productionAsset", a["id"])
        require(member.identify().sha256 == a["sha256"], "failed", "READBACK", a["uri"])
    if req["target"] == "ostfp@1.2.0":
        output = _write_legacy(score, project_id, channels, automation, regions, descriptors, assets, bindings,
                               files[1:], limits, require)
        warn("LEGACY_PROJECTION", "manifest.json")
    report = dict(profile=PROFILE, sourceSha256=sha256(data).hexdigest(), outputSha256=sha256(output).hexdigest(),
                  ppq=ppq, tracks=len(regular), notes=len(root.findall(".//Note")), assets=len(assets),
                  audioRegions=len(regions), projectionChecked=True, staticMixChecked=True, routing=route_counts, panCurves=len(automation),
                  notPreserved=["IDs", "audio clip names", "colors", "section ends", "application metadata"])
    score_daw.report_note_stops(report, stops, warn)
    if mixed:
        report["linearizedPanChannels"] = mixed
        report["notPreserved"].append("held segments in mixed pan curves")
    if "AUTOMATION_TAIL_EXTENDED" in warnings:
        report["automationEndTickExclusive"] = minimum
    if gain_curves:
        report["gainCurves"] = sum(row["target"]["parameter"] == "gainDb" for row in automation)
        report["panCurves"] -= report["gainCurves"]
    if layouts:
        timing.describe_layout(layouts, regular, descriptors, report, warn, projected, references, note_spans)
    timing.describe_note_references(references, regular, report, warn, note_spans, projected, score["timeline"]["duration"])
    timing.describe_local_markers(local_markers, regular, report, warn, projected, score["timeline"]["duration"])
    for shared, name in selected.items():
        rows = report.get("audioLayoutSnapshot", {}).get("noteReferences", [])
        visits = [row["visits"] for row in rows if row.get("splitWindows") and bool(row["bindings"]) == shared]
        trees_count, leaves_count = split_counts[shared]
        require(len(visits) == trees_count, "unsupported", "LAYOUT_NOTE_BRANCH", "/options/" + name)
        report[name] = dict(leaves=leaves_count, clips=sum(visits))
    if split_refs:
        report["splitLaneReferences"] = split_refs
        report["notPreserved"].append("shared editing across inherited lane clocks")
        warn("LANE_REFERENCES_SPLIT", "/project/Arrangement/Lanes")
    if lane_count:
        report["secondsLanes"] = lane_count
        report["notPreserved"].append("inherited seconds lane clocks")
        warn("LANE_SECONDS_RESOLVED", "/project/Arrangement/Lanes")
    if timing_info:
        report["clipTiming"] = timing_info
        if timing_info.get("loopStops"):
            report["notPreserved"].append("loop playStop attributes after resolving playback duration")
            warn("LOOP_STOP_RESOLVED", timing_info["loopStops"][0]["path"])
        if timing_info.get("unmappedAudioLoops"):
            report["notPreserved"].append("unmapped audio loop boundaries")
            warn("AUDIO_LOOP_SNAPSHOT_UNAVAILABLE", "/project/Arrangement/Lanes")
        if timing_info.get("relativeWarpWindows"):
            report["notPreserved"].append("shared warp editing and markers outside playback windows")
            warn("RELATIVE_WARPS_RESOLVED", "/project/Arrangement")
        if "secondsAutomation" in timing_info:
            report["notPreserved"].append("seconds automation clock and original point grouping")
            warn("AUTOMATION_SECONDS_RESOLVED", "/project/Arrangement/Lanes")
        if "secondNotes" in timing_info:
            report["secondNotes"] = timing_info["secondNotes"]
            report["notPreserved"].append("seconds note clock and source playback boundaries")
            warn("NOTE_SECONDS_RESOLVED", "/project/Arrangement")
        if timing_info.get("nestedSecondsNotes"):
            report["nestedSecondsNotes"] = timing_info["nestedSecondsNotes"]
            report["notPreserved"].append("nested seconds placement and shared editing")
            warn("NESTED_NOTE_SECONDS", "/project/Arrangement")
        if "routedEnvelopes" in timing_info:
            report["notPreserved"].append("original automation lane placement and grouping")
        if "volumeTargets" in timing_info:
            report["notPreserved"].append("clip-local volume, muted windows and original point grouping")
        if "panTargets" in timing_info:
            report["notPreserved"].append("clip-local pan, muted windows and original point grouping")
        for key, loss in (("audioReferences", "shared audio references"), ("playStops", "playStop and unused tails"),
                          ("secondsGroups", "seconds-based positions"), ("expandedClips", "container grouping, loop boundaries and fade units")):
            if timing_info.get(key):
                report["notPreserved"].append(loss)
    if warp_groups:
        report["warpSnapshot"] = dict(sourceSha256=report["outputSha256"], groups=warp_groups)
        report["notPreserved"].append("single-clip warp grouping and continuous processing across marker boundaries")
    if audio_loops:
        report["expandedAudioLoops"] = len(audio_loops)
        snapshot = dict(sourceSha256=report["outputSha256"], loops=audio_loops)
        if len(encode(snapshot)) <= 16384:
            report["audioLoopSnapshot"] = snapshot
        else:
            warn("AUDIO_LOOP_SNAPSHOT_UNAVAILABLE", "/project/Arrangement/Lanes")
        report["notPreserved"].append("editable audio loop boundaries")
    if materialize:
        report["notPreserved"].append("note references, playback offsets and trimmed note tails")
    if (resolve or materialize) and loops:
        report["expandedNoteLoops"] = len(loops)
        report["notPreserved"].append("editable note loop boundaries")
        score_daw.describe_loops(report, candidates, root, clip_ids, score, projected, warn)
    if drums:
        report.update(drumChannels=sorted(drums), drumMapping=mapping, drumTracks=sum(t["trackType"] == "drum" for t in score["tracks"]))
    report_zero_gain(report, issues, mapped)
    if print_volume:
        report["printedVolumeRegions"] = sum("printedVolume" in r for r in rendered)
        report["notPreserved"].append("editable volume automation and original track gain on printed tracks")
    timing.describe(report, rendered, sum(r["playbackMode"] == "fit" for r in regions))
    return dict(source=req["source"], target=req["target"], options=opts, report=report,
                warnings=list(warnings.values())+issues), output
