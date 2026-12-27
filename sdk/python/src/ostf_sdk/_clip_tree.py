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
    active, depths, local_seconds = set(), {}, set()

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
                require(group.get("timeUnit") != "seconds", "unsupported", "NESTED_CLOCK", "/project/Arrangement")
                if child.get("timeUnit") == "seconds":
                    local_seconds.add(child)
                height = max(height, 1 + visit(child, depth+1))
        active.remove(group)
        depths[group] = height
        require(height <= 8, "limit", "CLIP_DEPTH", "/project/Arrangement")
        return height

    for group in root.iter("Clips"):
        visit(group, 1)
    return local_seconds


def expand(root, clock, require):
    """Render the visible hierarchy to independent clips, retaining shared media paths."""
    timelines = {e.get("id"): e for e in root.iter() if e.get("id")}
    beat, seconds = clock(root)
    visits, remaining = 32768, LIMIT
    outputs = []
    sizes = {}

    def charge(path):
        nonlocal visits
        visits -= 1
        require(visits >= 0, "limit", "EXPANSION", path)

    def audio_passes(clip, start, left, right, path):
        # Source offsets are seconds, even across held tempo changes.
        origin = seconds(start)
        for dest, offset, span in passes(clip, seconds(left)-origin, seconds(right)-origin, require, path):
            at = beat(origin+dest)
            yield at-start, offset, beat(origin+dest+span)-at

    def emit(clip, origin, lower, upper, enabled, name, path, out, parents=(), local_seconds=False):
        nonlocal remaining
        charge(path)
        ref = clip.get("reference")
        child = timelines[ref] if ref else next(iter(clip), None)
        at = Fraction(clip.attrib["time"])
        duration = Fraction(clip.attrib["duration"])
        if local_seconds:
            # Re-evaluate every placement, as a shared list can span different tempi.
            base = seconds(origin) + at
            start, end = beat(base), beat(base+duration)
        else:
            start = origin + at
            end = start + duration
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
        if child.tag == "Audio":
            split = "loopStart" in clip.attrib
        edges = parents + ((start, end, clip),)
        if child.tag == "Notes" and "loopStart" in clip.attrib and left > start:
            split = True
        if child.tag == "Audio":
            intervals = audio_passes(clip, start, left, right, path)
        elif split:
            intervals = passes(clip, left-start, right-start, require, path)
        else:
            intervals = [(left-start, Fraction(clip.get("playStart", "0")) + left-start, right-left)]
        for dest, offset, length in intervals:
            charge(path)
            pos = start + dest
            if container:
                for nested in child:
                    emit(nested, pos-offset, pos, pos+length, enabled, name, path, out, edges,
                         child.get("timeUnit") == "seconds")
                continue
            if child not in sizes:
                sizes[child] = len(ET.tostring(child, encoding="utf-8"))
            attrs = dict(clip.attrib, time=str(float(pos)), duration=str(float(length)))
            attrs.pop("reference", None)
            if name is not None:
                attrs["name"] = name
            if not enabled:
                attrs["enable"] = "false"
            if split:
                attrs.pop("loopStart", None)
                attrs.pop("loopEnd", None)
            if offset or "playStart" in attrs:
                attrs["playStart"] = str(float(offset))
            # Only audio touching the original boundary inherits its fade.
            if child.tag in ("Audio", "Warps"):
                fades = [Fraction(0), Fraction(0)]
                for begin, stop, owner in edges:
                    incoming = Fraction(owner.get("fadeInTime", "0"))
                    outgoing = Fraction(owner.get("fadeOutTime", "0"))
                    if owner.get("fadeTimeUnit", "seconds" if local_seconds and owner is clip else "beats") == "seconds":
                        if pos == begin:
                            incoming = beat(seconds(begin)+incoming) - begin
                        if pos+length == stop:
                            outgoing = stop - beat(max(0, seconds(stop)-outgoing))
                    if pos == begin:
                        fades[0] = max(fades[0], incoming)
                    if pos+length == stop:
                        fades[1] = max(fades[1], outgoing)
                attrs.pop("fadeTimeUnit", None)
                for key, fade in zip(("fadeInTime", "fadeOutTime"), fades):
                    attrs.pop(key, None)
                    if fade:
                        attrs[key] = str(float(min(length, fade)))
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
                end = Fraction(clip.attrib["time"]) + Fraction(clip.attrib["duration"])
                local = group.get("timeUnit") == "seconds"
                emit(clip, 0, 0, beat(end) if local else end,
                     True, None, f"project.xml//Clips/Clip[{i+1}]", out, local_seconds=local)
            outputs.append((group, out))
    for group, out in outputs:
        group[:] = out
        if group.get("timeUnit") == "seconds":
            group.set("timeUnit", "beats")
        group.attrib.pop("id", None)
    return sum(len(out) for _, out in outputs)
