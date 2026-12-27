"""Bounded materialization of beat-based clip containers and warped loops."""
from copy import deepcopy
from fractions import Fraction
from xml.etree import ElementTree as ET

from ._note_exchange import LIMIT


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


def containers(root, timelines, require):
    """Check every inline or referenced clip list for cycles, including silent branches."""
    active, depths = set(), {}

    def visit(group, depth):
        require(group not in active, "invalid", "CLIP_CYCLE", "/project/Arrangement")
        require(depth <= 8, "limit", "CLIP_DEPTH", "/project/Arrangement")
        if group in depths:
            return depths[group]
        active.add(group)
        height = 1
        for clip in group:
            ref = clip.get("reference")
            if not ref and not len(clip):
                continue
            child = timelines[ref] if ref else clip[0]
            if child.tag == "Clips":
                require(group.get("timeUnit", "beats") == child.get("timeUnit", "beats") == "beats",
                        "unsupported", "NESTED_CLOCK", "/project/Arrangement")
                height = max(height, 1 + visit(child, depth+1))
        active.remove(group)
        depths[group] = height
        require(height <= 8, "limit", "CLIP_DEPTH", "/project/Arrangement")
        return height

    for group in root.iter("Clips"):
        visit(group, 1)


def expand(root, clock, require):
    """Render the visible hierarchy to independent clips, retaining shared media paths."""
    timelines = {e.get("id"): e for e in root.iter() if e.get("id")}
    _, seconds = clock(root)
    visits, remaining = 32768, LIMIT
    outputs = []
    sizes = {}

    def charge(path):
        nonlocal visits
        visits -= 1
        require(visits >= 0, "limit", "EXPANSION", path)

    def emit(clip, origin, lower, upper, enabled, name, path, out):
        nonlocal remaining
        charge(path)
        ref = clip.get("reference")
        child = timelines[ref] if ref else next(iter(clip), None)
        start = origin + Fraction(clip.attrib["time"])
        end = start + Fraction(clip.attrib["duration"])
        left, right = max(start, lower), min(end, upper)
        if right <= left:
            return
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
        container = child.tag == "Clips"
        split = container or child.tag == "Warps"
        if container:
            require(not any(Fraction(clip.get(k, "0")) for k in ("fadeInTime", "fadeOutTime")),
                    "unsupported", "CONTAINER_FADE", path)
        if child.tag == "Audio" and left > start:
            require(start >= 0 and "loopStart" not in clip.attrib, "unsupported", "AUDIO_TRIM", path)
        if child.tag == "Notes" and "loopStart" in clip.attrib and left > start:
            split = True
        intervals = passes(clip, left-start, right-start, require, path) if split else [
            (left-start, Fraction(clip.get("playStart", "0")) + left-start, right-left)]
        for dest, offset, length in intervals:
            charge(path)
            pos = start + dest
            if container:
                for nested in child:
                    emit(nested, pos-offset, pos, pos+length, enabled, name, path, out)
                continue
            if child not in sizes:
                sizes[child] = len(ET.tostring(child, encoding="utf-8"))
            attrs = dict(clip.attrib, time=str(float(pos)), duration=str(float(length)))
            attrs.pop("reference", None)
            if name is not None:
                attrs["name"] = name
            if not enabled:
                attrs["enable"] = "false"
            if child.tag == "Audio":
                offset = Fraction(clip.get("playStart", "0"))
                if left > start:
                    offset += seconds(left) - seconds(start)
            if split:
                attrs.pop("loopStart", None)
                attrs.pop("loopEnd", None)
            if offset or "playStart" in attrs:
                attrs["playStart"] = str(float(offset))
            for key, edge in (("fadeInTime", pos == start), ("fadeOutTime", pos+length == end)):
                if key in attrs and (not edge or length != end-start):
                    require(not Fraction(attrs[key]), "unsupported", "SPLIT_FADE", path)
                    attrs.pop(key)
            result = ET.Element("Clip", attrs)
            remaining -= sizes[child] + len(ET.tostring(result, encoding="utf-8"))
            require(remaining >= 0, "limit", "EXPANSION", path)
            copy = deepcopy(child)
            for item in copy.iter():
                item.attrib.pop("id", None)
            result.append(copy)
            out.append(result)

    for lane in root.iter("Lanes"):
        for group in lane.findall("Clips"):
            out = []
            for i, clip in enumerate(group):
                emit(clip, 0, 0, Fraction(clip.attrib["time"])+Fraction(clip.attrib["duration"]),
                     True, None, f"project.xml//Clips/Clip[{i+1}]", out)
            outputs.append((group, out))
    for group, out in outputs:
        group[:] = out
        group.attrib.pop("id", None)
    return sum(len(out) for _, out in outputs)
