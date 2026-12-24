# SPDX-License-Identifier: MIT
"""Checked note exchange. Inputs must be trusted. See note-exchange.md."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile, is_zipfile

from ostf_sdk._note_exchange import LIMIT, PPQ, check, from_core, to_core
from ostf_sdk._dawproject import read_daw, write_bundle
from ostfp_handoff_preview import write_new_handoff_file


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
                output = write_bundle(song)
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
