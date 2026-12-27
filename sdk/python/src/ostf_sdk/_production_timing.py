# SPDX-License-Identifier: MIT
"""Exchange editable two-point source maps or explicitly print selected region edits."""
from base64 import b64decode
from fractions import Fraction
from hashlib import sha256
from xml.etree import ElementTree as ET

from . import _arrangement_archive as archive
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


def check_warp(clip, require, path, printing):
    warp = clip.find("Warps")
    require(not any(k in clip.attrib for k in ("loopStart", "playStop", "reference")) and
            clip.get("fadeTimeUnit", "beats") == "beats" and "track" not in warp.attrib
            and "track" not in warp.find("Audio").attrib,
            "unsupported", "WARP_CLIP", path)
    if not printing:
        points = warp.findall("Warp")
        require(len(points) == 2 and Fraction(clip.get("playStart", "0")) == 0
                and Fraction(points[0].get("time")) == 0
                and Fraction(points[1].get("time")) == Fraction(clip.get("duration")),
                "unsupported", "WARP_PRINT_REQUIRED", path)
        rate = int(warp.find("Audio").get("sampleRate"))
        for point in points:
            exact = Fraction(point.get("contentTime")) * rate
            require(abs(exact-round(exact)) <= Fraction(1, 10**6), "unsupported", "FRAME_GRID", path)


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
