# SPDX-License-Identifier: MIT
"""Checked note exchange. Inputs must be trusted. See note-exchange.md."""

import argparse
from fractions import Fraction
from hashlib import sha256
from importlib import import_module
from io import BytesIO
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory
from zipfile import ZipFile, is_zipfile

from ostf_sdk import (read_core_lyric_window, read_core_note_window,
                      validate_core_vocal_references)
from ostf_sdk._json import parse_json
from ostfp_handoff_preview import write_new_handoff_file

LIMIT = 4 << 20
PPQ = 480


def ticks(value):
    result = Fraction(value) * PPQ
    if result.denominator != 1 or not 0 <= result <= 10_000_000:
        raise ValueError("position outside the exact 480 PPQ grid")
    return int(result)


def check(song, singing):
    if (not 1 <= len(song["tracks"]) <= 8 or not 0 < song["tempo"] <= 1000
            or song["meter"] != [4, 4] or not 0 < song["durationTicks"] <= 10_000_000):
        raise ValueError("expected 1–8 tracks, a single tempo and 4/4")
    for track in song["tracks"]:
        if not track["name"].strip() or not 1 <= len(track["notes"]) <= 2048:
            raise ValueError("expected named tracks with 1–2048 notes")
        end = 0
        for n in track["notes"]:
            if not (0 <= n["pitch"] <= 127 and 0 <= n["start"] < n["end"] <= song["durationTicks"]
                    and 1 <= n["velocity"] <= 127):
                raise ValueError("invalid pitch, gate or velocity")
            if singing and (n["start"] < end or not n["lyric"].strip()):
                raise ValueError("expected nonoverlapping notes with one lyric each")
            end = n["end"]
    return song


def from_core(data, singing):
    parse_json(data)
    score = json.loads(data)
    timeline = score["timeline"]
    duration = timeline["duration"]
    ppq = score["ppq"]
    if (score["version"] != "6.0.0" or type(ppq) is not int or ppq <= 0
            or len(timeline["tempoChanges"]) != 1 or len(timeline["meterChanges"]) != 1
            or timeline["tempoChanges"][0]["at"] != 0 or timeline["meterChanges"][0]["at"] != 0
            or timeline.get("barOrigin", 0) != 0 or len(score["tracks"]) > 8):
        raise ValueError("expected Core 6.0.0 with constant tempo and meter, no pickup")
    meter = timeline["meterChanges"][0]
    if singing:
        validate_core_vocal_references(data, LIMIT)
    tracks = []
    for track in score["tracks"]:
        if track["trackType"] != "melodic":
            raise ValueError("only melodic tracks")
        lyrics = {}
        if singing:
            window = read_core_lyric_window(data, track["id"], 0, duration, LIMIT, 2_000_000)
            notes = window.notes
            for link in window.alignments:
                if len(link.note_ids) != 1 or len(link.unit_ids) != 1 or link.note_ids[0] in lyrics:
                    raise ValueError("expected one unambiguous lyric per note")
                lyrics[link.note_ids[0]] = window.unit_text[link.unit_ids[0]]
        else:
            notes = read_core_note_window(data, 0, duration, LIMIT, 2_000_000, track["id"])
        if (len(notes) != sum(len(c["notes"]) for c in track["clips"])
                or any(n.probability != 1 or n.pitch is None for n in notes)):
            raise ValueError("disabled, probabilistic or unpitched notes")
        rows = [dict(start=ticks(Fraction(n.start_tick, ppq)), end=ticks(Fraction(n.end_tick, ppq)),
                     pitch=n.pitch, velocity=100 if n.velocity is None else n.velocity,
                     lyric=lyrics.get(n.id, "")) for n in sorted(notes, key=lambda n: n.start_tick)]
        tracks.append(dict(name=track["name"], notes=rows))
    return check(dict(title=score["song"]["title"], ppq=PPQ, durationTicks=ticks(Fraction(duration, ppq)),
                      tempo=timeline["tempoChanges"][0]["bpm"], meter=[meter["numerator"], meter["denominator"]],
                      tracks=tracks, midiChannel=0), singing)


def to_core(song, singing):
    check(song, singing)
    lyrics = dict(documents=[], phrases=[], voices=[], units=[], alignments=[])
    tracks = []
    duration = song["durationTicks"]
    for i, track in enumerate(song["tracks"]):
        key, doc, phrase, voice = f"t{i}", f"d{i}", f"p{i}", f"v{i}"
        notes = []
        if singing:
            lyrics["documents"].append(dict(id=doc))
            lyrics["voices"].append(dict(id=voice, trackId=key, documentId=doc))
            lyrics["phrases"].append(dict(id=phrase, documentId=doc, text="".join(n["lyric"] for n in track["notes"])))
        for j, n in enumerate(track["notes"]):
            note, unit = f"n{i}.{j}", f"u{i}.{j}"
            row = dict(id=note, start=n["start"], duration=n["end"]-n["start"], pitch=n["pitch"])
            if singing:
                lyrics["units"].append(dict(id=unit, phraseId=phrase, text=n["lyric"]))
                lyrics["alignments"].append(dict(id=f"a{i}.{j}", voiceId=voice, noteIds=[note], unitIds=[unit]))
            else:
                row["velocity"] = n["velocity"]
            notes.append(row)
        clip = dict(id=f"c{i}", start=0, duration=duration, notes=notes)
        tracks.append(dict(id=key, name=track["name"], trackType="melodic", clips=[clip]))
    score = dict(format="OSTF", version="6.0.0", ppq=PPQ, song=dict(title=song["title"]),
                 timeline=dict(duration=duration, sections=[], tempoChanges=[dict(at=0, bpm=song["tempo"])],
                               meterChanges=[dict(at=0, numerator=4, denominator=4)]),
                 tracks=tracks, lyrics=lyrics, harmony=dict(chords=[], scales=[]), resources=[], soundSlots=[])
    data = json.dumps(score, ensure_ascii=False, separators=(",", ":")).encode()
    from_core(data, singing)
    return data


def vocal_file(path, song=None, options=None):
    from libresvip.extension.manager import get_svs_plugin_by_value
    from libresvip.model.base import Note, Project, SingingTrack, SongTempo, TimeSignature

    plugin = get_svs_plugin_by_value(path.suffix[1:].lower())
    if plugin is None:
        raise ValueError("no installed singing converter for this suffix")
    if song is not None:
        tracks = [SingingTrack(title=t["name"], note_list=[
            Note(start_pos=n["start"], length=n["end"]-n["start"], key_number=n["pitch"], lyric=n["lyric"])
            for n in t["notes"]]) for t in song["tracks"]]
        project = Project(song_tempo_list=[SongTempo(position=0, bpm=song["tempo"])],
                          time_signature_list=[TimeSignature(bar_index=0, numerator=4, denominator=4)],
                          track_list=tracks)
        plugin.dump(path, project, options or {})
    if path.stat().st_size > LIMIT:
        raise ValueError("singing file exceeds 4 MiB")
    if is_zipfile(path):
        with ZipFile(path) as archive:
            if len(set(archive.namelist())) != len(archive.namelist()) or any(e.flag_bits & 1 for e in archive.infolist()):
                raise ValueError("duplicate or encrypted singing archive member")
            if len(archive.infolist()) > 128 or sum(e.file_size for e in archive.infolist()) > 4 * LIMIT:
                raise ValueError("archive exceeds singing projection limits")
            if archive.testzip() is not None:
                raise ValueError("singing archive checksum mismatch")
    project = plugin.load(path, {})
    if (len(project.song_tempo_list) != 1 or project.song_tempo_list[0].position != 0
            or len(project.time_signature_list) != 1 or project.time_signature_list[0].bar_index != 0
            or any(not isinstance(t, SingingTrack) for t in project.track_list)):
        raise ValueError("expected constant tempo, meter and singing tracks only")
    meter = project.time_signature_list[0]
    generated = [i+1 for i, t in enumerate(project.track_list) if not t.title.strip()]
    tracks = [dict(name=t.title if t.title.strip() else f"Voice {i+1}", notes=[dict(start=n.start_pos, end=n.start_pos+n.length,
                   pitch=n.key_number, velocity=100, lyric=n.lyric) for n in t.note_list]) for i, t in enumerate(project.track_list)]
    duration = max((n["end"] for t in tracks for n in t["notes"]), default=0)
    return check(dict(title="Imported vocals", generated=generated, tempo=project.song_tempo_list[0].bpm,
                      durationTicks=duration, meter=[meter.numerator, meter.denominator], tracks=tracks), True)


def identity(song, singing):
    return (song["tempo"], song["meter"], [[(n["start"], n["end"], n["pitch"],
            n["lyric"] if singing else n["velocity"]) for n in t["notes"]] for t in song["tracks"]])


def read_daw(data):
    from xml.etree import ElementTree as ET

    def xml(archive, name):
        with archive.open(name) as stream:
            payload = stream.read(LIMIT + 1)
        if len(payload) > LIMIT or b"<!" in payload or b"\x00" in payload:
            raise ValueError("expected bounded UTF-8 XML without declarations or entities")
        return ET.fromstring(payload.decode("utf-8"))

    def number(value):
        if not re.fullmatch(r"\d{1,9}(?:\.\d{1,18})?", value):
            raise ValueError("expected bounded nonnegative beat or velocity")
        return Fraction(value)

    def children(node, tags):
        if [c.tag for c in node] != tags.split():
            raise ValueError(f"unsupported DAWproject content in {node.tag}")
        return list(node)

    with ZipFile(BytesIO(data)) as archive:
        if sorted(archive.namelist()) != ["metadata.xml", "project.xml"]:
            raise ValueError("expected note-only project and metadata")
        root = xml(archive, "project.xml")
        meta = xml(archive, "metadata.xml")
    if root.tag != "Project" or root.get("version") != "1.0" or meta.tag != "MetaData":
        raise ValueError("expected DAWproject 1.0")
    _, transport, structure, arrangement = children(root, "Application Transport Structure Arrangement")
    tempo, meter = children(transport, "Tempo TimeSignature")
    lanes, = children(arrangement, "Lanes")
    if (tempo.get("unit") != "bpm" or lanes.get("timeUnit") != "beats"
            or len(lanes) != len(structure) or not 1 <= len(lanes) <= 8):
        raise ValueError("expected beat lanes with constant transport")
    if (transport.attrib or arrangement.attrib or structure.attrib or set(lanes.attrib) != {"timeUnit"}
            or set(tempo.attrib) != {"unit", "value"} or set(meter.attrib) != {"numerator", "denominator"}
            or len(tempo) or len(meter)):
        raise ValueError("unsupported transport or arrangement settings")
    names = {}
    for track in structure:
        channel, = children(track, "Channel")
        key = track.attrib["id"]
        if (track.tag != "Track" or key in names or track.get("contentType") != "notes"
                or track.get("loaded") != "true" or len(channel)
                or set(track.attrib) != {"id", "name", "contentType", "loaded"}
                or set(channel.attrib) != {"id", "role", "audioChannels"}
                or channel.get("role") != "regular" or channel.get("audioChannels") != "2"):
            raise ValueError("expected unique loaded note tracks without devices")
        names[key] = track.attrib["name"]
    tracks = []
    duration = None
    for lane in lanes:
        clips, = children(lane, "Clips")
        clip, = children(clips, "Clip")
        notes, = children(clip, "Notes")
        length = ticks(number(clip.attrib["duration"]))
        if (lane.tag != "Lanes" or any(e.get("timeUnit") != "beats" for e in (lane, clips, notes))
                or set(lane.attrib) != {"timeUnit", "track"} or set(clips.attrib) != {"timeUnit"}
                or set(notes.attrib) != {"timeUnit"}
                or clip.get("contentTimeUnit") != "beats" or duration not in (None, length)
                or set(clip.attrib) != {"time", "duration", "playStart", "playStop", "contentTimeUnit"}
                or number(clip.get("time")) or number(clip.get("playStart"))
                or ticks(number(clip.get("playStop"))) != length or len(notes) > 2048):
            raise ValueError("expected one full-length unlooped beat clip per lane")
        duration = length
        rows = []
        for event in notes:
            if (event.tag != "Note" or len(event) or event.get("channel") != "0"
                    or set(event.attrib) != {"time", "duration", "channel", "key", "vel"}):
                raise ValueError("unsupported note data or channel")
            start = ticks(number(event.attrib["time"]))
            velocity = number(event.attrib["vel"]) * 127
            if abs(velocity - round(velocity)) > Fraction(1, 10**12):
                raise ValueError("velocity is not on a MIDI 7-bit step")
            rows.append(dict(start=start, end=start + ticks(number(event.attrib["duration"])),
                             pitch=int(event.attrib["key"]), velocity=round(velocity), lyric=""))
        if lane.get("track") not in names:
            raise ValueError("duplicate or unknown track reference")
        tracks.append(dict(name=names.pop(lane.attrib["track"]), notes=sorted(rows, key=lambda n: n["start"])))
    return check(dict(title=meta.findtext("Title") or "Imported notes", tracks=tracks, durationTicks=duration,
                      tempo=float(number(tempo.attrib["value"])),
                      meter=[int(meter.attrib[k]) for k in ("numerator", "denominator")]), False)


def bounded(path):
    with path.open("rb") as source:
        data = source.read(LIMIT + 1)
    if len(data) > LIMIT:
        raise ValueError("file exceeds 4 MiB")
    return data


def convert(source, target, options=None):
    exporting = source.suffix.lower() == ".ostf"
    if exporting == (target.suffix.lower() == ".ostf"):
        raise ValueError("use exactly one standalone .ostf file")
    suffix = (target if exporting else source).suffix.lower()
    if suffix not in (".dawproject", ".svp", ".vsqx", ".ustx", ".vpr", ".vsq", ".ust"):
        raise ValueError("expected a tested project extension")
    singing = suffix != ".dawproject"
    if options is not None and not isinstance(options, dict):
        raise ValueError("expected an output options object")
    if options and not (singing and exporting):
        raise ValueError("output options apply only to singing export")
    if target.exists():
        raise FileExistsError("output already exists")
    data = bounded(source)
    with TemporaryDirectory() as folder:
        path = Path(folder) / ("notes" + suffix)
        if exporting:
            song = from_core(data, singing)
            if suffix == ".ust" and len(song["tracks"]) != 1:
                raise ValueError("UST requires one voice")
            if suffix in (".ust", ".vsq"):
                for track in song["tracks"]:
                    for note in track["notes"]:
                        note["lyric"].encode("shift_jis")
            if singing:
                reopened = vocal_file(path, song, options)
                output = bounded(path)
            else:
                output = import_module("export-visit-dawproject").write_bundle(song, visit=False)
                reopened = read_daw(output)
        else:
            if singing:
                path.write_bytes(data)
                song = vocal_file(path)
            else:
                song = read_daw(data)
            output = to_core(song, singing)
            reopened = from_core(output, singing)
        if len(output) > LIMIT or identity(song, singing) != identity(reopened, singing):
            raise ValueError("reopened note timing, pitch, lyrics/velocity, tempo or meter changed, or size exceeded")
        if suffix == ".ust" and len(song["tracks"]) != 1:
            raise ValueError("UST requires one voice")
        if bounded(source) != data:
            raise ValueError("source changed during conversion")
        write_new_handoff_file(target, output)
    return dict(reportVersion=1, projectionChecked=True, status="checked-projection", format=suffix, sourceSha256=sha256(data).hexdigest(),
                outputSha256=sha256(output).hexdigest(), tracks=len(song["tracks"]),
                notes=sum(len(t["notes"]) for t in song["tracks"]), ppq=PPQ,
                generatedTrackNames=reopened.get("generated", song.get("generated", [])),
                scope="notes, tempo, meter and " + ("lyrics" if singing else "velocity (missing defaults to 100)"),
                notPreserved=["IDs, clip layout, routing, audio, automation, notation and harmony",
                              "voice, tuning, phonemes, velocity, trailing silence and names" if singing else "lyrics and release velocity"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("target", type=Path)
    parser.add_argument("--allow-projection", required=True, action="store_true",
                        help="Keep only notes, tempo, meter and lyrics (singing) or velocity (DAWproject).")
    parser.add_argument("--output-options", type=json.loads, help="Optional external converter settings as JSON")
    args = parser.parse_args()
    try:
        print(json.dumps(convert(args.source, args.target, args.output_options)))
    except Exception as error:
        parser.exit(1, f"Conversion failed: {error}\n")
