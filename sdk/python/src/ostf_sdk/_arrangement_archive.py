"""Loss-aware DAWproject interchange tree for hosts with their own timeline."""
from base64 import b64decode, b64encode
from binascii import Error
from hashlib import sha256
from io import BytesIO
import json
import math
import re
import wave
from xml.etree import ElementTree as ET
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

from ._json import parse_json
from ._note_exchange import LIMIT

MODEL = "arrangement@1"
DAW = "dawproject@1.0"
# Only this grammar can reach the XML writer. All field values are strings.
GRAMMAR = {
    "Project": ("version", "Application Transport Structure Arrangement"),
    "Application": ("name version", ""),
    "Transport": ("", "Tempo TimeSignature"),
    "Tempo": ("id unit value", ""),
    "TimeSignature": ("id numerator denominator", ""),
    "Structure": ("", "Track"),
    "Track": ("id name color contentType", "Channel"),
    "Channel": ("id role destination audioChannels solo", "Mute Pan Volume"),
    "Mute": ("value", ""),
    "Pan": ("unit value id", ""),
    "Volume": ("unit value id", ""),
    "Arrangement": ("", "Lanes Markers TempoAutomation TimeSignatureAutomation"),
    "Lanes": ("timeUnit track", "Lanes Clips Points"),
    "Clips": ("timeUnit", "Clip"),
    "Clip": ("time duration name enable fadeTimeUnit fadeInTime fadeOutTime contentTimeUnit playStart loopStart loopEnd reference", "Notes Audio"),
    "Notes": ("id", "Note"),
    "Note": ("time duration key channel vel rel", ""),
    "Audio": ("channels sampleRate duration", "File"),
    "File": ("path", ""),
    "Markers": ("timeUnit", "Marker"),
    "Marker": ("time name", ""),
    "TempoAutomation": ("timeUnit unit", "Target RealPoint"),
    "TimeSignatureAutomation": ("timeUnit", "Target TimeSignaturePoint"),
    "Points": ("unit timeUnit", "Target RealPoint"),
    "Target": ("parameter", ""),
    "RealPoint": ("time value interpolation", ""),
    "TimeSignaturePoint": ("time numerator denominator", ""),
}
ASSET = re.compile(r"audio/[A-Za-z0-9_-]{1,128}\.wav")


def unpack(data, require):
    with ZipFile(BytesIO(data)) as z:
        names = z.namelist()
        require(len(names) <= 66 and sum(m.file_size for m in z.infolist()) <= LIMIT, "limit", "ARCHIVE", "/")
        require(len(names) == len(set(names)) and {"project.xml", "metadata.xml"} <= set(names),
                "invalid", "MEMBERS", "/")
        assets = {}
        for m in z.infolist():
            require(m.filename == m.orig_filename and not m.flag_bits & 1 and m.compress_type in (0, 8),
                    "unsupported", "MEMBER", "/")
            if m.filename not in ("project.xml", "metadata.xml"):
                require(ASSET.fullmatch(m.filename), "unsupported", "ASSET", "/")
                assets[m.filename] = b64encode(z.read(m)).decode("ascii")

        def xml(name):
            raw = z.read(name)
            require(b"<!" not in raw and b"\0" not in raw, "invalid", "XML", name)
            return ET.fromstring(raw.decode("utf-8"))

        def node(el, depth=0):
            require(depth < 12, "limit", "DEPTH", "project.xml")
            require(not (el.text or "").strip() and not (el.tail or "").strip(), "unsupported", "TEXT", "project.xml")
            return [el.tag, el.attrib, [node(c, depth+1) for c in el]]

        meta = xml("metadata.xml")
        require(meta.tag == "MetaData" and not meta.attrib and len(meta) <= 1 and
                all(t.tag == "Title" and not t.attrib and not len(t) and not (t.tail or "").strip() for t in meta)
                and not (meta.text or "").strip(), "unsupported", "METADATA", "metadata.xml")
        return dict(version=1, title=meta.findtext("Title"), project=node(xml("project.xml")), assets=assets)


def pack(model, require):
    def valid(ok, path):
        require(ok, "invalid", "VALUE", path)

    valid(set(model) == {"version", "project", "title", "assets"} and type(model["version"]) is int
          and model["version"] == 1 and isinstance(model["assets"], dict), "/")
    assets = {}
    require(len(model["assets"]) <= 64, "limit", "ASSETS", "/assets")
    for key, value in model["assets"].items():
        valid(ASSET.fullmatch(key) and isinstance(value, str), "/assets")
        try:
            raw = b64decode(value, validate=True)
            with wave.open(BytesIO(raw)) as wav:
                frames = wav.getnframes()
                size = frames * wav.getnchannels() * wav.getsampwidth()
                valid(0 < size <= len(raw) and len(wav.readframes(frames)) == size, "/assets")
                assets[key] = (raw, wav.getnchannels(), wav.getframerate(), frames)
        except (Error, wave.Error, EOFError, ValueError):
            valid(False, "/assets")
    ids, refs, used = {}, [], set()

    def build(item, allowed, path, depth=0):
        require(depth < 12, "limit", "DEPTH", path)
        valid(isinstance(item, list) and len(item) == 3, path)
        tag, fields, children = item
        require(tag in allowed, "unsupported", "ELEMENT", path)
        attrs, nested = GRAMMAR[tag]
        valid(isinstance(fields, dict) and isinstance(children, list) and
              all(isinstance(v, str) and len(v) <= 1024 for v in fields.values()), path)
        require(set(fields) <= set(attrs.split()), "unsupported", "ATTRIBUTE", path)
        if "id" in fields:
            key = fields["id"]
            valid(key and key not in ids, path)
            ids[key] = tag
        for name, kinds in (("track", ("Track",)), ("destination", ("Channel",)),
                            ("parameter", ("Pan", "Volume", "Tempo", "TimeSignature"))):
            if name in fields:
                refs.append((fields[name], kinds, path))
        for k in ("enable", "solo") + (("value",) if tag == "Mute" else ()):
            valid(fields.get(k, "true") in ("true", "false"), path)
        for k in ("timeUnit", "fadeTimeUnit"):
            require(fields.get(k, "beats") in (("beats", "seconds") if tag == "Clips" else ("beats",)), "unsupported", "TIME_UNIT", path)
        for key in ("time", "duration", "vel", "rel", "playStart", "loopStart", "loopEnd", "fadeInTime", "fadeOutTime", "value"):
            if key in fields and not (tag == "Mute" and key == "value"):
                valid(re.fullmatch(r"(?:[0-9]{1,12}(?:\.[0-9]{0,24})?|\.[0-9]{1,24})(?:[Ee][+-]?[0-9]{1,2})?", fields[key]), path)
                try:
                    n = float(fields[key])
                except ValueError:
                    valid(False, path)
                valid(math.isfinite(n) and 0 <= n <= 2**31 and (key != "duration" or n > 0), path)
                if key in ("vel", "rel") or tag == "Pan":
                    valid(n <= 1, path)
        for key, lo, hi in (("key", 0, 127), ("channel", 0, 15), ("numerator", 1, 128), ("denominator", 1, 128),
                            ("channels", 1, 64), ("sampleRate", 1, 768000)):
            if key in fields:
                valid(fields[key].isascii() and fields[key].isdigit() and lo <= int(fields[key]) <= hi, path)
        el = ET.Element(tag, fields)
        for i, child in enumerate(children):
            el.append(build(child, nested.split(), f"{path}/2/{i}", depth+1))
        if tag == "Project":
            require(fields.get("version") == "1.0", "unsupported", "VERSION", path)
        if tag in ("Project", "Transport", "Arrangement", "Track", "Audio", "Points", "TempoAutomation", "TimeSignatureAutomation"):
            required = {"Project": ["Structure", "Arrangement", "Transport"], "Transport": ["Tempo", "TimeSignature"],
                        "Arrangement": ["Lanes"], "Track": ["Channel"], "Audio": ["File"]}.get(tag, ["Target"])
            valid(all(len(el.findall(k)) == 1 for k in required), path)
        if tag in ("Clip", "Note"):
            valid("time" in fields and "duration" in fields, path)
            if tag == "Note":
                valid("key" in fields, path)
            else:
                if "reference" in fields:
                    refs.append((fields["reference"], ("Notes",), path))
                valid(len(el) == int("reference" not in fields) and ("loopStart" in fields) == ("loopEnd" in fields), path)
                if "loopStart" in fields:
                    valid(float(fields["loopEnd"]) > float(fields["loopStart"]), path)
                unit = "seconds" if len(el) and el[0].tag == "Audio" else "beats"
                require(fields.get("contentTimeUnit", "beats") == unit, "unsupported", "CONTENT_UNIT", path)
        if tag in ("TimeSignature", "TimeSignaturePoint"):
            den = int(fields["denominator"])
            valid("numerator" in fields and den & (den - 1) == 0, path)
        if tag == "Tempo":
            valid(fields["unit"] == "bpm" and float(fields["value"]) > 0, path)
        if tag in ("Marker", "RealPoint", "TimeSignaturePoint"):
            valid("time" in fields, path)
        if tag == "RealPoint":
            require(fields.get("interpolation") == "hold", "unsupported", "INTERPOLATION", path)
            valid("value" in fields, path)
        if tag == "Target":
            valid("parameter" in fields, path)
        if tag in ("TempoAutomation", "TimeSignatureAutomation", "Points"):
            kinds = {"TempoAutomation": ("Tempo",), "TimeSignatureAutomation": ("TimeSignature",),
                     "Points": ("Pan", "Volume")}[tag]
            refs.append((el.find("Target").attrib["parameter"], kinds, path))
            expected = {"TempoAutomation": "bpm", "Points": "normalized"}.get(tag)
            require(fields.get("unit") == expected, "unsupported", "UNIT", path)
            previous = -1
            for point in list(el)[1:]:
                pos = float(point.attrib["time"])
                valid(pos > previous, path)
                previous = pos
                if tag != "TimeSignatureAutomation":
                    value = float(point.attrib["value"])
                    valid(value > 0 if tag == "TempoAutomation" else value <= 1, path)
        if tag == "Audio":
            name = el[0].attrib["path"]
            valid(name in assets, path)
            _, channels, rate, frames = assets[name]
            valid(channels == int(fields["channels"]) and rate == int(fields["sampleRate"]) and
                  abs(float(fields["duration"]) * rate - frames) <= 0.5, path)
            used.add(name)
        return el

    root = build(model["project"], ["Project"], "/project")
    for key, kinds, path in refs:
        valid(ids.get(key) in kinds, path)
    valid(used == set(assets), "/assets")
    meta = ET.Element("MetaData")
    if model["title"] is not None:
        valid(isinstance(model["title"], str), "/title")
        ET.SubElement(meta, "Title").text = model["title"]
    buf = BytesIO()
    with ZipFile(buf, "w") as z:
        for name, node in (("project.xml", root), ("metadata.xml", meta)):
            z.writestr(ZipInfo(name), ET.tostring(node, encoding="utf-8", xml_declaration=True), ZIP_DEFLATED)
        for name in sorted(assets):
            z.writestr(ZipInfo(name), assets[name][0], ZIP_DEFLATED)
    return buf.getvalue(), root


def resolve_notes(model, root, require):
    """Materialize beat notes only. Non-note clips retain their original units."""
    from bisect import bisect_right
    from fractions import Fraction

    beats = [Fraction(0)]
    seconds = [Fraction(0)]
    rates = [Fraction(root.find("Transport/Tempo").get("value")) / 60]
    for point in root.findall("Arrangement/TempoAutomation/RealPoint"):
        at, rate = Fraction(point.get("time")), Fraction(point.get("value")) / 60
        if at == 0:
            rates[0] = rate
        else:
            seconds.append(seconds[-1] + (at - beats[-1]) / rates[-1])
            rates.append(rate)
            beats.append(at)

    def beat(pos):
        i = bisect_right(seconds, pos) - 1
        return beats[i] + (pos - seconds[i]) * rates[i]

    def decimal(value):
        return format(float(value), ".15f").rstrip("0").rstrip(".")

    shared = {n.get("id"): n for n in root.iter("Notes") if n.get("id")}
    budget = 32768
    count = 0
    for index, clips in enumerate(root.iter("Clips")):
        path = f"project.xml//Clips[{index+1}]"
        if any(c.find("Audio") is not None for c in clips):
            require(all(c.find("Audio") is not None for c in clips), "unsupported", "MIXED_CLIPS", path)
            continue
        unit = clips.get("timeUnit", "beats")
        clips.set("timeUnit", "beats")
        for clip in clips:
            ref = clip.get("reference")
            notes = shared[ref] if ref else clip.find("Notes")
            start, size = Fraction(clip.get("time")), Fraction(clip.get("duration"))
            if unit == "seconds":
                start, size = beat(start), beat(start+size) - beat(start)
            offset = Fraction(clip.get("playStart", "0"))
            loop = "loopStart" in clip.attrib
            left, right = Fraction(clip.get("loopStart", "0")), Fraction(clip.get("loopEnd", "0"))
            require(not loop or left <= offset < right, "unsupported", "LOOP_OFFSET", path)
            output = ET.Element("Notes")
            for n in notes:
                budget -= 1
                require(budget >= 0, "limit", "EXPANSION", path)
                pos = Fraction(n.get("time"))
                if loop and not left <= pos < right:
                    continue
                length = Fraction(n.get("duration"))
                if loop:
                    length = min(length, right-pos)
                pos -= offset
                if loop and pos < 0:
                    pos += right-left
                while pos < size:
                    budget -= 1
                    require(budget >= 0, "limit", "EXPANSION", path)
                    end = min(size, pos+length)
                    if end > max(pos, 0):
                        local = max(pos, 0)
                        ET.SubElement(output, "Note", dict(n.attrib, time=decimal(local), duration=decimal(end-local)))
                        count += 1
                    if not loop:
                        break
                    pos += right-left
            output[:] = sorted(output, key=lambda n: Fraction(n.get("time")))
            clip[:] = [output]
            for k in ("reference", "playStart", "loopStart", "loopEnd"):
                clip.attrib.pop(k, None)
            clip.set("time", decimal(start))
            clip.set("duration", decimal(size))

    def tree(node):
        return [node.tag, node.attrib, [tree(c) for c in node]]

    model["project"] = tree(root)
    return count


def convert(src, dst, data, require, options):
    if src == DAW:
        model = unpack(data, require)
    else:
        parse_json(data)
        model = json.loads(data)
    archive, root = pack(model, require)
    require(unpack(archive, require) == model, "failed", "READBACK", "/project")
    warnings = [dict(code="RESERIALIZED", path="/")]
    losses = ["ZIP layout", "XML formatting"]
    if options:
        require(src == DAW and set(options) == {"resolveNotes"} and options["resolveNotes"] is True,
                "unsupported", "OPTION", "/options")
        resolve_notes(model, root, require)
        warnings.append(dict(code="MATERIALIZED", path="/project"))
        losses.extend(["note loop boundaries", "shared note references", "out-of-window notes", "seconds grid"])
        archive, root = pack(model, require)
        require(unpack(archive, require) == model, "failed", "READBACK", "/project")
    output = archive if dst == DAW else json.dumps(model, ensure_ascii=False, separators=(",", ":")).encode()
    require(len(output) <= LIMIT, "limit", "OUTPUT", "/")
    report = dict(profile="arrangement-v1", sourceSha256=sha256(data).hexdigest(),
                  outputSha256=sha256(output).hexdigest(), projectionChecked=True,
                  tracks=len(root.findall("Structure/Track")), notes=len(root.findall(".//Note")),
                  assets=len(model["assets"]), notPreserved=losses)
    return dict(source=src, target=dst, trackIds=None, options=options, report=report, warnings=warnings), output
