# SPDX-License-Identifier: MIT
"""Trusted local singing files. Optional codecs are loaded only on demand."""
from hashlib import sha256
from importlib.metadata import PackageNotFoundError, version
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile, is_zipfile

from . import SdkError
from ._note_exchange import LIMIT, PPQ, check, from_core, to_core

FORMATS = (".ostf", ".svp", ".vsqx", ".vpr", ".ustx", ".ust", ".vsq")
CODEC = "2.9.3"


def check_target(suffix, song):
    if suffix == ".ust" and len(song["tracks"]) != 1:
        raise ValueError("UST requires one voice")
    if suffix in (".ust", ".vsq"):
        for track in song["tracks"]:
            for note in track["notes"]:
                note["lyric"].encode("shift_jis")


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
            for entry in archive.infolist():
                if (entry.filename != entry.orig_filename or "\\" in entry.filename or ":" in entry.filename
                        or any(part in ("", ".", "..") for part in entry.filename.rstrip("/").split("/"))):
                    raise ValueError("invalid singing archive member")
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


def _projection(song):
    # Core may spell an integral BPM as 96 while the codec returns 96.0.
    tempo = song["tempo"]
    return [int(tempo) if tempo == int(tempo) else tempo, song["meter"], [
        [[n["start"], n["end"], n["pitch"], n["lyric"]] for n in track["notes"]]
        for track in song["tracks"]]]


def _digest(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def _convert(data, src, dst, folder, track_ids=None):
    if src == ".ostf":
        song = from_core(data, True, track_ids=track_ids)
    else:
        source = folder / ("source" + src)
        source.write_bytes(data)
        song = vocal_file(source)
        if src == ".ust" and len(song["tracks"]) != 1:
            raise ValueError("UST requires one voice")
    if dst == ".ust" and len(song["tracks"]) != 1:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "UST requires exactly one voice. No track was dropped.")
    try:
        check_target(dst, song)
    except UnicodeEncodeError:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Legacy lyrics must fit Shift_JIS. No text was replaced.") from None

    if dst == ".ostf":
        payload = to_core(song, True)
        reopened = from_core(payload, True)
    else:
        target = folder / ("candidate" + dst)
        options = {"default_lang_id": 0} if dst == ".vsqx" else {}
        reopened = vocal_file(target, song, options)
        payload = target.read_bytes()
    if len(payload) > LIMIT:
        raise SdkError("SDK.RESOURCE_LIMIT", "Converted file exceeds 4 MiB.")
    projection = _projection(song)
    if projection != _projection(reopened):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Reopened vocal timing, pitch, lyrics, tempo or meter changed.")
    report = dict(reportVersion=1, operation="convert-vocal", profile="vocal-notes/1", codecVersion=CODEC,
                  sourceFormat=src[1:], targetFormat=dst[1:], sourceSha256=sha256(data).hexdigest(),
                  projectionSha256=_digest(projection), projectionChecked=True, ppq=PPQ,
                  tempo=projection[0], meter=song["meter"], tracks=len(song["tracks"]),
                  notes=sum(len(t["notes"]) for t in song["tracks"]),
                  generatedSourceNames=song.get("generated", []), generatedTargetNames=reopened.get("generated", []),
                  notPreserved=["IDs", "names", "voice", "phonemes", "tuning", "velocity", "trailing silence",
                                "clip layout", "notation", "harmony", "audio", "automation", "routing"])
    # Some codecs regenerate IDs and ZIP timestamps. Approve only the checked musical
    # projection and its losses. Always report the actual bytes separately.
    report["approval"] = _digest(report)
    report["outputSha256"] = sha256(payload).hexdigest()
    return payload, report


def prepare(data, src, dst):
    if src == dst or src not in FORMATS or dst not in FORMATS:
        raise SdkError("SDK.INVALID_ARGUMENT", "Choose two different OSTF, SVP, VSQX, VPR, USTX, VSQ or UST formats.")
    try:
        if version("libresvip") != CODEC:
            raise ImportError
        with TemporaryDirectory(prefix="ostf-vocal-") as directory:
            return _convert(data, src, dst, Path(directory))
    except SdkError:
        raise
    except (ImportError, PackageNotFoundError):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Install the optional LibreSVIP 2.9.3 conversion environment.") from None
    except Exception as exc:
        # Third-party parsers use different exception types and may include lyrics in messages.
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Cannot convert this trusted vocal file within vocal-notes/1.") from exc
