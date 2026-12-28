# SPDX-License-Identifier: MIT
"""Exchange editable two-point source maps or explicitly print selected region edits."""
from base64 import b64decode
from fractions import Fraction
from hashlib import sha256
from xml.etree import ElementTree as ET

from . import _arrangement_archive as archive
from ._daw_timing import warp_window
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


def render(root, model, large, require, warnings, edits=None, *, silence_muted=False):
    """Use existing clip budgets and PCM checks. Resolve source indices before mutation."""
    plan, paths, digests = [], [], {}
    for index, clip in enumerate(root.iter("Clip")):
        warped = clip.find("Warps") is not None
        if edits is None:
            if not warped:
                continue
            path = f"project.xml//Clip[{index+1}]"
            check_warp(clip, require, path, True)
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
                           silence_muted=silence_muted)
    for report, path in zip(reports, paths, strict=True):
        report["path"] = path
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
        if any(r.get("silenced") for r in rendered):
            report["notPreserved"].append("audio under mute in silenced region prints")
        report["notPreserved"].extend(["printed source handles", "editable gain, fades and timing of printed regions"])
