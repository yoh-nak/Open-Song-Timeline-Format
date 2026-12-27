# SPDX-License-Identifier: MIT
"""DAWproject 1.0 note-only interchange for ostf-convert."""
from decimal import Decimal, localcontext
from fractions import Fraction
from hashlib import sha256
from io import BytesIO
import json
import re
from xml.etree.ElementTree import Element, ParseError, SubElement, fromstring, tostring
from zipfile import BadZipFile, ZipFile, ZipInfo, ZIP_DEFLATED, ZIP_STORED
from zlib import error as DeflateError

from . import SDK_VERSION, SdkError
from ._note_exchange import LIMIT, PPQ, check, from_core, to_core, ticks


def beat(tick, ppq):
    # Use a fixed decimal representation even for recurring fractions such as 1/480.
    with localcontext() as ctx:
        ctx.prec = 32
        value = format(Decimal(tick) / ppq, ".18f").rstrip("0")
    return value + "0" if value.endswith(".") else value


def _beat_ticks(value):
    nearest = round(value * PPQ)
    if abs(value - Fraction(nearest, PPQ)) > Fraction(1, 2 * 10**18):
        raise ValueError("position outside the exact 480 PPQ grid")
    return ticks(Fraction(nearest, PPQ))


def write_bundle(review):
    root = Element("Project", version="1.0")
    SubElement(root, "Application", name="OSTF note exchange", version=SDK_VERSION)
    transport = SubElement(root, "Transport")
    SubElement(transport, "Tempo", unit="bpm", value=str(review["tempo"]))
    numerator, denominator = review["meter"]
    SubElement(transport, "TimeSignature", numerator=str(numerator), denominator=str(denominator))
    structure = SubElement(root, "Structure")
    arrangement = SubElement(root, "Arrangement")
    lanes = SubElement(arrangement, "Lanes", timeUnit="beats")
    ppq = review["ppq"]
    duration = beat(review["durationTicks"], ppq)
    for index, track in enumerate(review["tracks"], 1):
        track_id = f"track-{index}"
        entry = SubElement(structure, "Track", id=track_id, name=track["name"], contentType="notes", loaded="true")
        SubElement(entry, "Channel", id=f"channel-{index}", role="regular", audioChannels="2")
        lane = SubElement(lanes, "Lanes", track=track_id, timeUnit="beats")
        clips = SubElement(lane, "Clips", timeUnit="beats")
        clip = SubElement(clips, "Clip", time="0", duration=duration, playStart="0", playStop=duration, contentTimeUnit="beats")
        notes = SubElement(clip, "Notes", timeUnit="beats")
        for note in track["notes"]:
            SubElement(notes, "Note", time=beat(note["start"], ppq), duration=beat(note["end"] - note["start"], ppq),
                       channel=str(review["midiChannel"]), key=str(note["pitch"]), vel=str(note["velocity"] / 127))
    metadata = Element("MetaData")
    SubElement(metadata, "Title").text = review["title"]
    output = BytesIO()
    with ZipFile(output, "w") as bundle:
        for name, element in [("project.xml", root), ("metadata.xml", metadata)]:
            payload = tostring(element, encoding="utf-8", xml_declaration=True)
            try:
                fromstring(payload)
            except ParseError as error:
                raise ValueError(f"{name} cannot represent the input text as XML.") from error
            bundle.writestr(ZipInfo(name), payload)
    return output.getvalue()


def read_daw(data):
    def xml(archive, name):
        with archive.open(name) as stream:
            payload = stream.read(LIMIT + 1)
        if len(payload) > LIMIT or b"<!" in payload or b"\x00" in payload:
            raise ValueError("expected bounded UTF-8 XML without declarations or entities")
        return fromstring(payload.decode("utf-8"))

    def number(value):
        if not re.fullmatch(r"[0-9]{1,9}(?:\.[0-9]{1,18})?", value):
            raise ValueError("expected bounded nonnegative beat or velocity")
        return Fraction(value)

    def children(node, tags):
        if [c.tag for c in node] != tags.split():
            raise ValueError(f"unsupported DAWproject content in {node.tag}")
        return list(node)

    with ZipFile(BytesIO(data)) as archive:
        if sorted(archive.namelist()) != ["metadata.xml", "project.xml"]:
            raise ValueError("expected note-only project and metadata")
        for entry in archive.infolist():
            if (entry.flag_bits & 1 or entry.orig_filename != entry.filename or entry.file_size > LIMIT
                    or entry.compress_type not in (ZIP_STORED, ZIP_DEFLATED)):
                raise ValueError("unsupported or oversized ZIP member")
        root = xml(archive, "project.xml")
        meta = xml(archive, "metadata.xml")
    if root.tag != "Project" or root.get("version") != "1.0" or meta.tag != "MetaData":
        raise ValueError("expected DAWproject 1.0")
    application, transport, structure, arrangement = children(root, "Application Transport Structure Arrangement")
    if (set(root.attrib) != {"version"} or len(application) or meta.attrib
            or set(application.attrib) - {"name", "version"}
            or len(meta.findall("Title")) > 1 or any(len(child) for child in meta)):
        raise ValueError("unsupported project attributes or ambiguous title")
    tempo, meter = children(transport, "Tempo TimeSignature")
    lanes, = children(arrangement, "Lanes")
    if (tempo.get("unit") != "bpm" or lanes.get("timeUnit") != "beats"
            or len(lanes) != len(structure) or not 1 <= len(lanes) <= 8):
        raise ValueError("expected beat lanes with constant transport")
    if (transport.attrib or arrangement.attrib or structure.attrib or set(lanes.attrib) != {"timeUnit"}
            or set(tempo.attrib) != {"unit", "value"} or set(meter.attrib) != {"numerator", "denominator"}
            or len(tempo) or len(meter)):
        raise ValueError("unsupported transport or arrangement settings")
    if (meter.get("numerator"), meter.get("denominator")) != ("4", "4"):
        raise ValueError("expected a 4/4 meter")
    bpm = number(tempo.attrib["value"])
    if Fraction(str(float(bpm))) != bpm:
        raise ValueError("tempo would change on import")
    names = {}
    ids = set()
    for track in structure:
        channel, = children(track, "Channel")
        key = track.attrib["id"]
        if (track.tag != "Track" or key in names or track.get("contentType") != "notes"
                or track.get("loaded") != "true" or len(channel)
                or set(track.attrib) != {"id", "name", "contentType", "loaded"}
                or set(channel.attrib) != {"id", "role", "audioChannels"}
                or channel.get("role") != "regular" or channel.get("audioChannels") != "2"):
            raise ValueError("expected unique loaded note tracks without devices")
        channel_id = channel.attrib["id"]
        if not key.strip() or not channel_id.strip() or key == channel_id or ids.intersection((key, channel_id)):
            raise ValueError("duplicate or empty track/channel ID")
        ids.update((key, channel_id))
        names[key] = track.attrib["name"]
    tracks = {}
    duration = None
    for lane in lanes:
        clips, = children(lane, "Clips")
        clip, = children(clips, "Clip")
        notes, = children(clip, "Notes")
        length = _beat_ticks(number(clip.attrib["duration"]))
        if (lane.tag != "Lanes" or any(e.get("timeUnit") != "beats" for e in (lane, clips, notes))
                or set(lane.attrib) != {"timeUnit", "track"} or set(clips.attrib) != {"timeUnit"}
                or set(notes.attrib) != {"timeUnit"}
                or clip.get("contentTimeUnit") != "beats" or duration not in (None, length)
                or set(clip.attrib) != {"time", "duration", "playStart", "playStop", "contentTimeUnit"}
                or number(clip.get("time")) or number(clip.get("playStart"))
                or _beat_ticks(number(clip.get("playStop"))) != length or len(notes) > 2048):
            raise ValueError("expected one full-length unlooped beat clip per lane")
        duration = length
        rows = []
        for event in notes:
            if (event.tag != "Note" or len(event) or event.get("channel") != "0"
                    or set(event.attrib) != {"time", "duration", "channel", "key", "vel"}):
                raise ValueError("unsupported note data or channel")
            if not re.fullmatch(r"[0-9]{1,3}", event.attrib["key"]):
                raise ValueError("invalid MIDI key")
            start = _beat_ticks(number(event.attrib["time"]))
            velocity = number(event.attrib["vel"]) * 127
            if abs(velocity - round(velocity)) > Fraction(1, 10**12):
                raise ValueError("velocity is not on a MIDI 7-bit step")
            rows.append(dict(start=start, end=start + _beat_ticks(number(event.attrib["duration"])),
                             pitch=int(event.attrib["key"]), velocity=round(velocity), lyric=""))
        if lane.get("track") not in names or lane.get("track") in tracks:
            raise ValueError("duplicate or unknown track reference")
        key = lane.attrib["track"]
        tracks[key] = dict(name=names[key], notes=sorted(rows, key=lambda n: n["start"]))
    return check(dict(title=meta.findtext("Title") or "Imported notes",
                      tracks=[tracks[key] for key in names], durationTicks=duration,
                      tempo=float(bpm),
                      meter=[int(meter.attrib[k]) for k in ("numerator", "denominator")]), False)


def _identity(song):
    return (song["title"], song["durationTicks"], song["meter"], song["tempo"],
            [(track["name"], [(n["start"], n["end"], n["pitch"], n["velocity"])
                              for n in track["notes"]]) for track in song["tracks"]])


def prepare(operation, source, *, track_ids=None, missing_velocity=100):
    """Compute the exact bytes and bind consent to the source, result and declared losses."""
    exporting = operation == "export-dawproject"
    try:
        song = (from_core(source, False, track_ids=track_ids, missing_velocity=missing_velocity)
                if exporting else read_daw(source))
        payload = write_bundle(song) if exporting else to_core(song, False)
        if len(payload) > LIMIT:
            raise SdkError("SDK.RESOURCE_LIMIT", "Converted file exceeds 4 MiB.")
        reopened = read_daw(payload) if exporting else from_core(payload, False)
        if _identity(song) != _identity(reopened):
            raise ValueError("reopened projection differs")
    except (BadZipFile, DeflateError, EOFError, OSError, ParseError, KeyError, TypeError,
            ValueError, AttributeError, IndexError, OverflowError, RecursionError, RuntimeError, NotImplementedError) as exc:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected a supported Core or DAWproject note projection.") from exc
    report = dict(reportVersion=1, operation=operation, profile="dawproject-notes/1",
                  sourceSha256=sha256(source).hexdigest(), outputSha256=sha256(payload).hexdigest(),
                  projectionChecked=True, tracks=len(song["tracks"]), ppq=PPQ,
                  durationTicks=song["durationTicks"], tempo=song["tempo"], meter=song["meter"],
                  notes=sum(len(t["notes"]) for t in song["tracks"]),
                  notPreserved=["IDs", "clip layout", "lyrics", "notation", "audio", "devices",
                                "tuning", "harmony", "sections",
                                "automation", "routing", "other metadata", "release velocity"])
    if exporting:
        score = json.loads(source)
        report["defaultedVelocityCount"] = sum(
            "velocity" not in n for t in score["tracks"] if track_ids is None or t["id"] in track_ids
            for c in t["clips"] for n in c["notes"])
    report["approval"] = sha256(json.dumps(report, sort_keys=True).encode()).hexdigest()
    return payload, report
