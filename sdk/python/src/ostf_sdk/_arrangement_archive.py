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

from . import _daw_timing as timing
from ._pcm_exchange import transcode
from ._media_limits import ASSET_BYTES, MEDIA_BYTES, FRAME_BYTES, BUNDLE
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
    "Track": ("id name color contentType loaded", "Channel"),
    "Channel": ("id role destination audioChannels solo", "Mute Pan Sends Volume"),
    "Sends": ("", "Send"),
    "Send": ("id destination type", "Enable Volume"),
    "Enable": ("value", ""),
    "Mute": ("value", ""),
    "Pan": ("unit value id", ""),
    "Volume": ("unit value id", ""),
    "Arrangement": ("", "Lanes Markers TempoAutomation TimeSignatureAutomation"),
    "Lanes": ("id timeUnit track", "Lanes Clips Points Notes"),
    "Clips": ("id timeUnit track", "Clip"),
    "Clip": ("time duration name enable fadeTimeUnit fadeInTime fadeOutTime contentTimeUnit playStart playStop loopStart loopEnd reference", "Notes Audio Warps Clips Lanes"),
    "Notes": ("id track timeUnit", "Note"),
    "Note": ("time duration key channel vel rel", ""),
    "Audio": ("id track channels sampleRate duration algorithm", "File"),
    "Warps": ("id track timeUnit contentTimeUnit", "Audio Warp"),
    "Warp": ("time contentTime", ""),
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


def normalize_audio(root, assets, require, warnings, large, resolve=False):
    """Resolve seconds to beats for constant-tempo audio lanes only."""
    transport = root.find("Transport")
    if transport is None:
        require(root.find(".//TempoAutomation") is None, "unsupported", "CLOCK", "/project")
        transport = ET.Element("Transport")
        ET.SubElement(transport, "Tempo", unit="bpm", value="120")
        ET.SubElement(transport, "TimeSignature", numerator="4", denominator="4")
        root.insert(1 if root.find("Application") is not None else 0, transport)
        warnings.append(dict(code="DEFAULT_CLOCK", path="/project"))
    for track in root.findall("Structure/Track"):
        if track.find("Channel") is None:
            ET.SubElement(track, "Channel", role="regular")
            if not any(w["code"] == "DEFAULT_CHANNEL" for w in warnings):
                warnings.append(dict(code="DEFAULT_CHANNEL", path="/project/Structure"))
    bpm = float(transport.find("Tempo").attrib["value"])
    require(math.isfinite(bpm) and 0 < bpm <= 1000, "invalid", "BPM", "/project/Transport")
    # With timing resolution the shared resolver must see the original inheritance.
    for lanes in root.iter("Lanes"):
        seconds = lanes.get("timeUnit") == "seconds"
        if seconds and not resolve:
            require(all(c.tag == "Clips" for c in lanes), "unsupported", "TIME_UNIT", "/project/Lanes")
            lanes.set("timeUnit", "beats")
        for clips in lanes.findall("Clips"):
            if not resolve and clips.get("timeUnit", "seconds" if seconds else "beats") == "seconds":
                require(all("duration" in c.attrib for c in clips), "unsupported", "RESOLVE_CLIP_TIMING", "/options")
                require(root.find(".//TempoAutomation") is None and all(c.find("Audio") is not None for c in clips),
                        "unsupported", "SECONDS_CLOCK", "/project/Clips")
                for clip in clips:
                    for k in ("time", "duration"):
                        clip.set(k, format(float(clip.attrib[k]) * bpm / 60, ".15g"))
                clips.set("timeUnit", "beats")
            for clip in clips:
                if clip.find("Audio") is not None and "contentTimeUnit" not in clip.attrib:
                    clip.set("contentTimeUnit", "seconds")
    aliases, normalized = {}, {}
    budget = MEDIA_BYTES if large else LIMIT
    for key, raw in assets.items():
        name = key
        if not ASSET.fullmatch(key):
            suffix = key.rsplit(".", 1)[1].lower()
            if suffix != "wav":
                src = "flac@1" if suffix == "flac" else "aiff@1"
                raw, _ = transcode(src, "wav@1", raw, require, key, min(ASSET_BYTES, budget), large=large)
            name = "audio/" + sha256(key.encode()).hexdigest() + ".wav"
        require(name not in normalized, "invalid", "ASSET_COLLISION", key)
        budget -= len(raw)
        require(budget >= 0, "limit", "PCM_SIZE", key)
        aliases[key] = name
        normalized[name] = raw
    for item in root.iter("File"):
        key = item.attrib["path"]
        require(key in aliases, "invalid", "REFERENCE", "/project/File")
        item.set("path", aliases[key])
    return normalized


def check_members(archive, documents, require):
    """Enforce separate limits before inflating any member."""
    infos = archive.infolist()
    require(len(infos) <= 66, "limit", "MEMBERS", "/")
    seen, total = set(), 0
    for m in infos:
        name = m.filename
        require(name == m.orig_filename and name not in seen and not m.flag_bits & 1
                and m.compress_type in (0, 8), "invalid", "MEMBER", "/")
        seen.add(name)
        if name in documents:
            require(m.file_size <= documents[name], "limit", "DOCUMENT_SIZE", name)
        else:
            total += m.file_size
            require(m.file_size <= ASSET_BYTES and total <= MEDIA_BYTES, "limit", "ASSET_SIZE", "/assets")


def read_bundle(data, require):
    with ZipFile(BytesIO(data)) as archive:
        check_members(archive, {"arrangement.json": 2*LIMIT}, require)
        names = archive.namelist()
        require("arrangement.json" in names, "invalid", "MANIFEST", "/")
        raw = archive.read("arrangement.json")
        parse_json(raw)
        model = json.loads(raw)
        digests = model["assets"]
        require(isinstance(digests, dict) and set(digests) == set(names)-{"arrangement.json"},
                "invalid", "MEMBERS", "/assets")
        assets = {}
        for name, expected in digests.items():
            require(ASSET.fullmatch(name), "invalid", "ASSET", "/assets")
            payload = archive.read(name)
            require(sha256(payload).hexdigest() == expected, "invalid", "DIGEST", name)
            assets[name] = payload
        model["assets"] = assets
        return model


def write_bundle(model, require):
    assets = model["assets"]
    header = dict(model, assets={k: sha256(v).hexdigest() for k, v in assets.items()})
    raw = json.dumps(header, ensure_ascii=False, separators=(",", ":")).encode()
    require(len(raw) <= 2*LIMIT, "limit", "DOCUMENT_SIZE", "arrangement.json")
    buf = BytesIO()
    with ZipFile(buf, "w") as archive:
        archive.writestr(ZipInfo("arrangement.json"), raw)
        for name in sorted(assets):
            archive.writestr(ZipInfo(name), assets[name])
    output = buf.getvalue()
    require(read_bundle(output, require) == model, "failed", "READBACK", "arrangement.json")
    return output


def unpack(data, require, warnings=None, large=False, resolve=False):
    normalize = warnings is not None
    with ZipFile(BytesIO(data)) as z:
        names = z.namelist()
        if large:
            check_members(z, {"project.xml": LIMIT, "metadata.xml": LIMIT}, require)
        else:
            require(len(names) <= 66 and sum(m.file_size for m in z.infolist()) <= LIMIT, "limit", "ARCHIVE", "/")
        require(len(names) == len(set(names)) and "project.xml" in names and (normalize or "metadata.xml" in names),
                "invalid", "MEMBERS", "/")
        assets = {}
        for m in z.infolist():
            require(m.filename == m.orig_filename and not m.flag_bits & 1 and m.compress_type in (0, 8),
                    "unsupported", "MEMBER", "/")
            if m.filename not in ("project.xml", "metadata.xml"):
                require(ASSET.fullmatch(m.filename) or (normalize and re.fullmatch(
                    r"(audio|media)/[A-Za-z0-9_-]{1,128}\.(?:flac|aiff?|wav)", m.filename, re.I)),
                    "unsupported", "ASSET", "/")
                assets[m.filename] = z.read(m)

        def xml(name):
            raw = z.read(name)
            require(b"<!" not in raw and b"\0" not in raw, "invalid", "XML", name)
            return ET.fromstring(raw.decode("utf-8"))

        def node(el, depth=0):
            require(depth < 24, "limit", "DEPTH", "project.xml")
            require(not (el.text or "").strip() and not (el.tail or "").strip(), "unsupported", "TEXT", "project.xml")
            return [el.tag, el.attrib, [node(c, depth+1) for c in el]]

        meta = xml("metadata.xml") if "metadata.xml" in names else ET.Element("MetaData")
        require(meta.tag == "MetaData" and not meta.attrib and len(meta) <= 1 and
                all(t.tag == "Title" and not t.attrib and not len(t) and not (t.tail or "").strip() for t in meta)
                and not (meta.text or "").strip(), "unsupported", "METADATA", "metadata.xml")
        root = xml("project.xml")
        if normalize:
            assets = normalize_audio(root, assets, require, warnings, large, resolve)
        return dict(version=1, title=meta.findtext("Title"), project=node(root),
                    assets=assets if large else {key: b64encode(raw).decode("ascii") for key, raw in assets.items()})


def pack(model, require, large=False):
    def valid(ok, path):
        require(ok, "invalid", "VALUE", path)

    valid(set(model) == {"version", "project", "title", "assets"} and type(model["version"]) is int
          and model["version"] == 1 and isinstance(model["assets"], dict), "/")
    assets = {}
    require(len(model["assets"]) <= 64, "limit", "ASSETS", "/assets")
    for key, value in model["assets"].items():
        valid(ASSET.fullmatch(key) and isinstance(value, bytes if large else str), "/assets")
        try:
            raw = value if large else b64decode(value, validate=True)
            with wave.open(BytesIO(raw)) as wav:
                frames = wav.getnframes()
                if large:
                    require(frames <= 8388608 and wav.getnchannels() <= 2, "limit", "WAV", key)
                size = frames * wav.getnchannels() * wav.getsampwidth()
                valid(0 < size <= len(raw) and len(wav.readframes(frames)) == size, "/assets")
                assets[key] = (raw, wav.getnchannels(), wav.getframerate(), frames)
        except (Error, wave.Error, EOFError, ValueError):
            valid(False, "/assets")
    ids, refs, used = {}, [], set()
    curves = []
    units = {}

    def build(item, allowed, path, depth=0, parent_unit=None):
        require(depth < 24, "limit", "DEPTH", path)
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
            units[key] = fields.get("unit")
        for name, kinds in (("track", ("Track",)), ("destination", ("Channel",)),
                            ("parameter", ("Pan", "Volume", "Tempo", "TimeSignature"))):
            if name in fields:
                refs.append((fields[name], kinds, path))
        for k in ("enable", "solo", "loaded") + (("value",) if tag in ("Mute", "Enable") else ()):
            valid(fields.get(k, "true") in ("true", "false"), path)
        for k in ("timeUnit", "fadeTimeUnit"):
            require(fields.get(k, "beats") in (("beats", "seconds") if tag in ("Clips", "Notes", "Lanes", "Points") or k == "fadeTimeUnit" else ("beats",)), "unsupported", "TIME_UNIT", path)
        for key in ("time", "contentTime", "duration", "vel", "rel", "playStart", "playStop", "loopStart", "loopEnd", "fadeInTime", "fadeOutTime", "value"):
            if key in fields and not (tag in ("Mute", "Enable") and key == "value"):
                db = key == "value" and ((tag == "Volume" and fields.get("unit") == "decibel")
                                         or (tag == "RealPoint" and parent_unit == "decibel"))
                magnitude = fields[key].removeprefix("-") if db else fields[key]
                valid(re.fullmatch(r"(?:[0-9]{1,12}(?:\.[0-9]{0,24})?|\.[0-9]{1,24})(?:[Ee][+-]?[0-9]{1,2})?", magnitude), path)
                try:
                    n = float(fields[key])
                except ValueError:
                    valid(False, path)
                valid(math.isfinite(n) and (-2**31 if db else 0) <= n <= 2**31 and (key != "duration" or n > 0), path)
                if key in ("vel", "rel") or tag == "Pan":
                    valid(n <= 1, path)
        for key, lo, hi in (("key", 0, 127), ("channel", 0, 15), ("numerator", 1, 128), ("denominator", 1, 128),
                            ("channels", 1, 64), ("sampleRate", 1, 768000)):
            if key in fields:
                valid(fields[key].isascii() and fields[key].isdigit() and lo <= int(fields[key]) <= hi, path)
        el = ET.Element(tag, fields)
        for i, child in enumerate(children):
            el.append(build(child, nested.split(), f"{path}/2/{i}", depth+1, fields.get("unit")))
        if tag == "Project":
            require(fields.get("version") == "1.0", "unsupported", "VERSION", path)
        if tag in ("Project", "Transport", "Arrangement", "Track", "Audio", "Points", "TempoAutomation", "TimeSignatureAutomation"):
            required = {"Project": ["Structure", "Arrangement", "Transport"], "Transport": ["Tempo", "TimeSignature"],
                        "Arrangement": ["Lanes"], "Track": ["Channel"], "Audio": ["File"]}.get(tag, ["Target"])
            valid(all(len(el.findall(k)) == 1 for k in required), path)
        if tag in ("Clip", "Note"):
            valid("time" in fields and ("duration" in fields or (tag == "Clip" and "playStop" in fields)), path)
            if tag == "Note":
                valid("key" in fields, path)
            else:
                if "reference" in fields:
                    refs.append((fields["reference"], ("Notes", "Audio", "Warps", "Clips", "Lanes"), path))
                empty = not len(el) and fields.keys() <= {"time", "duration", "name", "enable"}
                valid((empty or len(el) == int("reference" not in fields))
                      and ("loopStart" in fields) == ("loopEnd" in fields), path)
                if "loopStart" in fields:
                    valid(float(fields["loopEnd"]) > float(fields["loopStart"]), path)
        if tag == "Channel":
            valid(len(el.findall("Sends")) <= 1, path)
        if tag == "Send":
            require(fields.get("type") in ("pre", "post") and fields.get("destination"),
                    "unsupported", "SEND", path)
            valid([child.tag for child in el] in (["Volume"], ["Enable", "Volume"])
                  and "value" in el.find("Volume").attrib, path)
        if tag == "Enable":
            valid("value" in fields, path)
        if tag == "Warp":
            valid("time" in fields and "contentTime" in fields, path)
        if tag == "Warps":
            require(fields.get("contentTimeUnit") == "seconds", "unsupported", "WARP_UNIT", path)
            valid(len(el) >= 3 and el[0].tag == "Audio" and all(c.tag == "Warp" for c in list(el)[1:]), path)
        if tag == "Audio":
            require(fields.get("algorithm", "repitch") in ("repitch", "stretch"),
                    "unsupported", "AUDIO_ALGORITHM", path)
        if tag in ("TimeSignature", "TimeSignaturePoint"):
            den = int(fields["denominator"])
            valid("numerator" in fields and den & (den - 1) == 0, path)
        if tag == "Tempo":
            valid(fields["unit"] == "bpm" and float(fields["value"]) > 0, path)
        if tag in ("Marker", "RealPoint", "TimeSignaturePoint"):
            valid("time" in fields, path)
        if tag == "RealPoint":
            require(fields.get("interpolation") in ("hold", "linear"), "unsupported", "INTERPOLATION", path)
            valid("value" in fields, path)
        if tag == "Target":
            valid("parameter" in fields, path)
        if tag in ("TempoAutomation", "TimeSignatureAutomation", "Points"):
            kinds = {"TempoAutomation": ("Tempo",), "TimeSignatureAutomation": ("TimeSignature",),
                     "Points": ("Pan", "Volume")}[tag]
            refs.append((el.find("Target").attrib["parameter"], kinds, path))
            unit = fields.get("unit")
            if tag == "Points":
                require(unit in ("normalized", "linear", "decibel"), "unsupported", "UNIT", path)
                curves.append((el.find("Target").attrib["parameter"], unit, path, el))
            else:
                require(unit == ("bpm" if tag == "TempoAutomation" else None), "unsupported", "UNIT", path)
            for j, point in enumerate(el):
                if point.get("interpolation") == "linear":
                    location = f"{path}/2/{j}"
                    require(tag == "Points", "unsupported", "INTERPOLATION", location)
            previous = -1
            for point in list(el)[1:]:
                pos = float(point.attrib["time"])
                valid(pos > previous, path)
                previous = pos
                if tag != "TimeSignatureAutomation":
                    value = float(point.attrib["value"])
                    valid(value > 0 if tag == "TempoAutomation" else unit != "normalized" or value <= 1, path)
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
    for parameter, unit, path, curve in curves:
        if unit != "normalized":
            require(ids[parameter] == "Volume" and units[parameter] == unit, "unsupported", "UNIT", path)
        elif ids[parameter] == "Volume" and units[parameter] != unit:
            # Preserve the earlier editable-only normalized hold projection.
            require(all(p.get("interpolation") == "hold" for p in curve.findall("RealPoint")),
                    "unsupported", "INTERPOLATION", path)
    valid(used == set(assets), "/assets")
    timing.inspect(root, step_clock, require)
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


def step_clock(root, *, playback=False):
    """Return inverse beat/second maps for the same held tempo points."""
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
        i = max(0, bisect_right(seconds, pos) - 1)
        return beats[i] + (pos - seconds[i]) * rates[i]

    def time(pos):
        i = max(0, bisect_right(beats, pos) - 1)
        return seconds[i] + (pos - beats[i]) / rates[i]

    if playback:
        times = [float(s) for s in seconds]
        positions = [float(b) for b in beats]
        speeds = [float(r) for r in rates]

        def sample_beat(pos):
            i = bisect_right(times, pos) - 1
            return positions[i] + (pos - times[i]) * speeds[i]

        return sample_beat, time
    return beat, time


def resolve_notes(model, root, require, *, loop_notes_only=False):
    """Materialize beat notes only. Non-note clips retain their original units."""
    from fractions import Fraction
    beat, _ = step_clock(root)

    def decimal(value):
        return format(float(value), ".15f").rstrip("0").rstrip(".")

    shared = {n.get("id"): n for n in root.iter("Notes") if n.get("id")}
    budget = 32768
    count = 0
    for index, clips in enumerate(root.iter("Clips")):
        path = f"project.xml//Clips[{index+1}]"
        unit = clips.get("timeUnit", "beats")
        if loop_notes_only:
            if not any("loopStart" in c.attrib and c.find("Notes") is not None for c in clips):
                continue
            require(unit == "beats", "unsupported", "TIME_UNIT", path)
        audio = [c.find("Audio") is not None or c.find("Warps") is not None for c in clips]
        if any(audio):
            if all(audio):
                continue
            require(unit == "beats", "unsupported", "MIXED_CLIPS", path)
        clips.set("timeUnit", "beats")
        for clip in clips:
            if clip.find("Audio") is not None or clip.find("Warps") is not None:
                continue
            if loop_notes_only:
                if "loopStart" not in clip.attrib or clip.find("Notes") is None:
                    continue
                require(not {"playStop", "reference"}.intersection(clip.attrib)
                        and Fraction(clip.get("playStart", "0")) >= 0
                        and clip.get("contentTimeUnit", "beats") == "beats"
                        and clip.find("Notes").get("timeUnit", "beats") == "beats"
                        and "track" not in clip.find("Notes").attrib,
                        "unsupported", "NOTE_CLIP", path)
            ref = clip.get("reference")
            if not ref and not len(clip):
                continue
            notes = shared[ref] if ref else clip.find("Notes")
            require(clip.get("contentTimeUnit") != "seconds" and notes.get("timeUnit") != "seconds",
                    "unsupported", "RESOLVE_CLIP_TIMING", "/options/resolveClipTiming")
            start, size = Fraction(clip.get("time")), Fraction(clip.get("duration"))
            if unit == "seconds":
                start, size = beat(start), beat(start+size) - beat(start)
            offset = Fraction(clip.get("playStart", "0"))
            loop = "loopStart" in clip.attrib
            left, right = Fraction(clip.get("loopStart", "0")), Fraction(clip.get("loopEnd", "0"))
            if loop and offset >= right:
                offset = left + (offset-left) % (right-left)
            output = ET.Element("Notes")
            for n in notes:
                budget -= 1
                require(budget >= 0, "limit", "EXPANSION", path)
                onset = Fraction(n.get("time"))
                release = onset + Fraction(n.get("duration"))
                # The initial pass can include an intro or start inside a held note.
                # Only the repeated passes start at the loop's left boundary.
                origin, lower = -offset, offset
                while True:
                    local = origin + max(lower, onset)
                    end = min(size, origin + (min(release, right) if loop else release))
                    if end > local:
                        budget -= 1
                        require(budget >= 0, "limit", "EXPANSION", path)
                        ET.SubElement(output, "Note", dict(n.attrib, time=decimal(local), duration=decimal(end-local)))
                        count += 1
                    if not loop or release <= left or onset >= right or origin + right >= size:
                        break
                    origin += right-left
                    lower = left
            output[:] = sorted(output, key=lambda n: Fraction(n.get("time")))
            clip[:] = [output]
            for k in ("reference", "playStart", "loopStart", "loopEnd"):
                clip.attrib.pop(k, None)
            clip.set("time", decimal(start))
            clip.set("duration", decimal(size))

    model["project"] = tree(root)
    return count


def tree(node):
    return [node.tag, node.attrib, [tree(c) for c in node]]


def audio_windows(root, require, loops=False):
    """Describe loop playback without copying PCM or changing clip boundaries."""
    from fractions import Fraction
    beat, time = step_clock(root)
    windows = []
    for i, clip in enumerate(root.iter("Clip")):
        audio = clip.find("Audio")
        path = f"project.xml//Clip[{i+1}]"
        if clip.find("Warps") is not None:
            windows.append(dict(clip=i, **timing.warp_window(clip, require, path)))
            require(len(windows) <= 256, "limit", "AUDIO_WINDOWS", path)
            continue
        if audio is None:
            continue
        loop = "loopStart" in clip.attrib
        require(not loop or loops, "unsupported", "AUDIO_LOOP", path)
        rate = int(audio.attrib["sampleRate"])
        at, length = Fraction(clip.attrib["time"]), Fraction(clip.attrib["duration"])
        origin = time(at)

        def frames(seconds):
            return int(seconds * rate + Fraction(1, 2))

        stop = time(at + length)
        remaining = frames(stop - origin)
        size = frames(Fraction(audio.attrib["duration"]))
        # A full-length print uses rounded absolute timeline boundaries.
        if not loop and not Fraction(clip.get("playStart", "0")) and frames(stop) - frames(origin) == size:
            remaining = size
        require(remaining > 0, "invalid", "AUDIO_RANGE", path)
        offset = frames(Fraction(clip.get("playStart", "0")))
        left, right = 0, size
        if loop:
            positions = [Fraction(clip.get(k, "0")) * rate for k in ("playStart", "loopStart", "loopEnd")]
            require(all(x.denominator == 1 for x in positions), "unsupported", "LOOP_GRID", path)
            offset, left, right = map(int, positions)
            require(left < right <= size, "invalid", "AUDIO_RANGE", path)
            if offset >= right:
                offset = left + (offset - left) % (right - left)
        else:
            require(offset + remaining <= size, "invalid", "AUDIO_RANGE", path)
        elapsed = 0
        while remaining:
            require(len(windows) < 256, "limit", "AUDIO_WINDOWS", path)
            count = min(right - offset, remaining)
            start = beat(origin + Fraction(elapsed, rate))
            windows.append(dict(clip=i, startBeat=float(start), startFrame=offset,
                                frameCount=count, sampleRate=rate))
            elapsed += count
            remaining -= count
            offset = left
    return windows


def mixer_summary(root, warnings):
    """Report stored mixer data without implying the host can render it."""
    channels = root.findall("Structure/Track/Channel")
    pans = {p.get("id") for c in channels for p in c.findall("Pan") if "id" in p.attrib}
    counts = dict(channels=len(channels), masters=sum(c.get("role") == "master" for c in channels),
                  decibelVolumes=len(root.findall(".//Channel/Volume[@unit='decibel']")),
                  linearPanPoints=0, heldPanPoints=0, mixedPanCurves=0)
    for curve in root.iter("Points"):
        if curve.find("Target").get("parameter") not in pans:
            continue
        points = curve.findall("RealPoint")
        linear = sum(p.get("interpolation") == "linear" for p in points)
        counts["linearPanPoints"] += linear
        counts["heldPanPoints"] += len(points) - linear
        counts["mixedPanCurves"] += int(0 < linear < len(points))
    volumes = {v.get("id") for v in root.iter("Volume") if v.get("id")}
    automated = [c for c in root.iter("Points") if c.find("Target").get("parameter") in volumes]
    if automated:
        counts["volumeCurves"] = len(automated)
        counts["volumePoints"] = sum(len(c.findall("RealPoint")) for c in automated)
        warnings.append(dict(code="VOLUME_AUTOMATION", path="/project/Arrangement/Lanes"))
    if root.find(".//Sends") is not None:
        from ._daw_routing import summary
        counts["routing"] = summary(root)
    if counts["mixedPanCurves"]:
        warnings.append(dict(code="MIXED_PAN_INTERPOLATION", path="/project/Arrangement/Lanes"))
    return counts


def convert(src, dst, data, require, options):
    require(not options or (dst == DAW and "renderClips" in options
                            and set(options) <= {"renderClips", "renderVolumeAutomation"}
                            and options.get("renderVolumeAutomation", True) is True) or (src == DAW and set(options) <= {"resolveNotes", "normalizeAudio", "resolveAudioLoops", "resolveClipTiming", "resolveLaneAutomation"}
                            and all(v is True for v in options.values())), "unsupported", "OPTION", "/options")
    require(not options.get("resolveAudioLoops") or options.get("normalizeAudio"),
            "unsupported", "OPTION", "/options/resolveAudioLoops")
    require(not options.get("resolveLaneAutomation") or options.get("resolveClipTiming"),
            "unsupported", "RESOLVE_CLIP_TIMING", "/options/resolveClipTiming")
    warnings = [dict(code="RESERIALIZED", path="/")]
    large = BUNDLE in (src, dst)
    if src == DAW:
        model = unpack(data, require, warnings if options.get("normalizeAudio") else None, large,
                       resolve=options.get("resolveClipTiming", False))
    elif src == BUNDLE:
        model = read_bundle(data, require)
    else:
        parse_json(data)
        model = json.loads(data)
    archive, root = pack(model, require, large)
    require(unpack(archive, require, large=large) == model, "failed", "READBACK", "/project")
    losses = ["ZIP layout", "XML formatting"]
    resolved = options.get("resolveClipTiming", False)
    info = timing.inspect(root, step_clock, require, resolve=resolved,
                          lane_automation=options.get("resolveLaneAutomation", False),
                          resolve_notes=options.get("resolveNotes", False))
    if info.get("secondsAutomation") and resolved:
        warnings.append(dict(code="AUTOMATION_SECONDS_RESOLVED", path="/project/Arrangement/Lanes"))
        losses.append("seconds automation clock and original point grouping")
    if info.get("loopStops"):
        losses.append("loop playStop attributes after resolving playback duration")
        warnings.append(dict(code="LOOP_STOP_RESOLVED", path=info["loopStops"][0]["path"]))
    if info.get("splitLaneReferences") and resolved:
        warnings.append(dict(code="LANE_REFERENCES_SPLIT", path="/project/Arrangement/Lanes"))
        losses.append("shared editing across inherited lane clocks")
    if info.get("secondsLanes") and resolved:
        warnings.append(dict(code="LANE_SECONDS_RESOLVED", path="/project/Arrangement/Lanes"))
        losses.append("inherited seconds lane clocks")
    if "secondNotes" in info:
        warnings.append(dict(code="NOTE_SECONDS_RESOLVED", path="/project/Arrangement"))
        losses.append("seconds note clock and source playback boundaries")
    if "volumeTargets" in info:
        losses.append("clip-local volume automation, muted windows and original point grouping")
        warnings.append(dict(code="MATERIALIZED_VOLUME", path="/project/Arrangement/Lanes"))
    if "mergedTargets" in info:
        warnings.append(dict(code="MERGED_AUTOMATION", path="/project/Arrangement/Lanes"))
    if "panTargets" in info:
        losses.append("clip-local pan automation, muted windows and original point grouping")
        warnings.append(dict(code="MATERIALIZED_PAN", path="/project/Arrangement/Lanes"))
    if "expandedClips" in info:
        if info.get("nestedLanes") or info.get("directNotes") or info.get("trackOverrides"):
            losses.append("nested lane grouping and inherited track placement")
            warnings.append(dict(code="ROUTED_LANES", path="/project/Arrangement/Lanes"))
        paths = {file.attrib["path"] for file in root.iter("File")}
        model["assets"] = {k: v for k, v in model["assets"].items() if k in paths}
        losses.extend(["fade units and container fade placement", "clip containers and loop boundaries", "timeline IDs and references", "unused assets"])
        warnings.append(dict(code="FLATTENED_CLIPS", path="/project/Arrangement"))
        if info.get("relativeWarpWindows"):
            losses.append("shared warp editing and markers outside playback windows")
            warnings.append(dict(code="RELATIVE_WARPS_RESOLVED", path="/project/Arrangement"))
        if info.get("nestedSecondsNotes"):
            warnings.append(dict(code="NESTED_NOTE_SECONDS", path="/project/Arrangement"))
            losses.append("nested seconds placement and shared editing")
    if resolved and (info.get("secondsAutomation") or info.get("secondsLanes") or info["audioReferences"] or info["playStops"] or info["secondsGroups"] or "expandedClips" in info):
        model["project"] = tree(root)
        archive, root = pack(model, require, large)
        require(unpack(archive, require, large=large) == model, "failed", "READBACK", "/project")
        warnings.append(dict(code="CLIP_TIMING_RESOLVED", path="/project"))
        if info["audioReferences"]:
            losses.append("shared audio references")
        if info["playStops"]:
            losses.append("playStop and unused clip tail")
        if info["secondsGroups"]:
            losses.append("seconds-based clip positions")
    if not resolved and options and (info.get("secondsAutomation") or info.get("secondsLanes") or info.get("directNotes") or info.get("trackOverrides") or
                                     info.get("secondsFades") or info.get("nestedClips") or info.get("warpLoops") or info["audioReferences"] or info["playStops"] or
                                     (info["warpClips"] and options.get("normalizeAudio"))):
        require(False, "unsupported", "RESOLVE_CLIP_TIMING", "/options/resolveClipTiming")
    if "renderClips" in options:
        if options.get("renderVolumeAutomation"):
            require(root.find(".//Send[@type='pre']") is None, "unsupported", "PRE_FADER", "/project")
        from ._clip_render import render_clips
        rendered = render_clips(root, model, options["renderClips"], step_clock(root, playback=True),
                                large, require, warnings, options.get("renderVolumeAutomation", False))
        if options.get("renderVolumeAutomation"):
            losses.extend(["editable volume curves", "original static track levels"])
        model["project"] = tree(root)
        archive, root = pack(model, require, large)
        require(unpack(archive, require, large=large) == model, "failed", "READBACK", "/project")
        losses.extend(["rendered source handles", "editable gain, fades and loops", "rendered WAV metadata"])
    if options.get("normalizeAudio"):
        warnings.append(dict(code="NORMALIZED_AUDIO", path="/assets"))
        losses.extend(["media names", "compressed audio containers", "audio metadata", "seconds grid"])
    if options.get("resolveNotes"):
        resolve_notes(model, root, require)
        warnings.append(dict(code="MATERIALIZED", path="/project"))
        losses.extend(["note loop boundaries", "shared note references", "out-of-window notes", "seconds grid"])
        archive, root = pack(model, require, large)
        require(unpack(archive, require, large=large) == model, "failed", "READBACK", "/project")
    if dst == BUNDLE:
        output = write_bundle(model, require)
    elif dst == DAW:
        output = archive
    else:
        output = json.dumps(model, ensure_ascii=False, separators=(",", ":")).encode()
    require(len(output) <= (FRAME_BYTES if large else LIMIT), "limit", "OUTPUT", "/")
    report = dict(profile="arrangement-zip-v1" if large else "arrangement-v1", sourceSha256=sha256(data).hexdigest(),
                  outputSha256=sha256(output).hexdigest(), projectionChecked=True,
                  tracks=len(root.findall("Structure/Track")), notes=len(root.findall(".//Note")),
                  assets=len(model["assets"]), notPreserved=losses, mixer=mixer_summary(root, warnings))
    if any(info.values()):
        report["clipTiming"] = info
    if "renderClips" in options:
        report["renderedClips"] = rendered
    if options.get("normalizeAudio"):
        report["audioWindows"] = audio_windows(root, require, options.get("resolveAudioLoops"))
    return dict(source=src, target=dst, trackIds=None, options=options, report=report, warnings=warnings), output
