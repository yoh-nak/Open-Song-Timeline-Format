"""One bounded, host-owned conversion transaction over binary stdin/stdout."""
from contextlib import redirect_stdout
from hashlib import sha256
from importlib.metadata import PackageNotFoundError, version
from io import BytesIO
import json
from pathlib import Path
import struct
import sys
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET
from zipfile import BadZipFile, ZipFile
from zlib import error as DeflateError

from . import SdkError, describe_capabilities
from . import _dawproject as daw, _vocal_exchange as vocal
from . import _vocal_arrangement as arrangement
from . import _arrangement_archive as archive_model
from . import _notation_worker as notation
from . import _notation_project as notation_project
from . import _midi_events as midi
from . import _score_midi as score_midi
from . import _midi_project as midi_project
from . import _score_daw as score_daw
from . import _pcm_exchange as pcm
from . import _chordpro as chordpro
from . import _package_conversion as package
from . import _media_limits as media
from . import _vocal_import as voice_input
from ._json import parse_json
from ._note_exchange import LIMIT

CORE, DAW = "ostf@6.0.0", "dawproject@1.0"
VOCALS = {"svp@100": ".svp", "vsqx@4": ".vsqx", "ustx@0.6": ".ustx"}
HEADER = 65536
STATUS = ("ok", "lossy", "unsupported", "invalid", "failed", "stale", "cancelled", "limit")


class Problem(Exception):
    def __init__(self, status, code, path):
        self.status, self.code, self.path = status, code, path


def require(condition, status, code, path):
    if not condition:
        raise Problem(status, code, path)


def available(suffix):
    try:
        if version("libresvip") != vocal.CODEC:
            return False
        from libresvip.extension.manager import get_svs_plugin_by_value
        return get_svs_plugin_by_value(suffix[1:]) is not None
    except (PackageNotFoundError, ImportError):
        return False


_PART_SOURCES = (CORE, notation_project.OLD, notation_project.CURRENT)
_JSON_FIELDS = {
    midi.NOTES: {"version", "ppq", "notes"},
    midi.MODEL: {"version", "ppq", "format", "tracks"},
    archive_model.MODEL: {"version", "title", "project", "assets"},
}


def _identify_json(data):
    """Select a model from its envelope only. Preview validates the contents."""
    parse_json(data)
    doc = json.loads(data)
    require(isinstance(doc, dict), "invalid", "JSON_MODEL", "/")
    keys = set(doc)
    candidates = [name for name, fields in _JSON_FIELDS.items() if fields <= keys]
    require(len(candidates) <= 1, "invalid", "AMBIGUOUS_MODEL", "/")
    require(candidates, "unsupported", "JSON_MODEL", "/")
    source = candidates[0]
    require(keys == _JSON_FIELDS[source], "invalid", "JSON_FIELDS", "/")
    require(type(doc["version"]) is int, "invalid", "VERSION", "/version")
    require(doc["version"] == 1, "unsupported", "VERSION", "/version")
    if source == archive_model.MODEL:
        require(isinstance(doc["project"], list) and doc["project"][:1] == ["Project"]
                and isinstance(doc["assets"], dict), "invalid", "JSON_MODEL", "/")
    else:
        require(type(doc["ppq"]) is int and 1 <= doc["ppq"] <= 32767, "invalid", "PPQ", "/ppq")
        if source == midi.MODEL:
            require(type(doc["format"]) is int and doc["format"] in (0, 1), "invalid", "FORMAT", "/format")
            field = "tracks"
        else:
            field = "notes"
        require(isinstance(doc[field], list), "invalid", "JSON_MODEL", "/" + field)
    return dict(source=source, sourceSha256=sha256(data).hexdigest(), envelopeOnly=True)


def capabilities(large=False):
    binding = json.loads(describe_capabilities())["implementation"]
    result = dict(implementation=binding, maxBytes=LIMIT, maxHeader=HEADER, maxTracks=8,
                identifyJson=dict(sources=list(_JSON_FIELDS), maxInputBytes=LIMIT, envelopeOnly=True),
                notationParts=dict(sources=list(_PART_SOURCES), maxInputBytes=LIMIT, maxParts=8,
                                   trackId=True, sourceSha256=True),
                ppq=480, meter=[4, 4], constantTempo=True, codec=vocal.CODEC,
                routes=score_daw.routes() +
                       [dict(source=CORE, target=t, options=["trackIds"], codecInstalled=available(VOCALS[t]))
                        for t in VOCALS] + arrangement.routes() +
                       [dict(source=s, target=t, options=["resolveNotes", "normalizeAudio", "resolveAudioLoops"] if s == DAW else [],
                             audioCodecInstalled=pcm.codec() is not None, profile="arrangement-v1",
                             constantTempo=False, timeUnit="beats", maxAssets=64)
                        for s, t in ((DAW, archive_model.MODEL), (archive_model.MODEL, DAW))] + notation.routes() + notation_project.routes() + midi.routes() + score_midi.routes() + midi_project.routes() + pcm.routes() + chordpro.routes() + voice_input.routes())
    result["routes"].extend(package.routes(result["routes"]))
    result["routes"].append(dict(score_daw.routes()[0], source="ostf@5.2.0"))
    for target in ("ostfp@2.0.0", "ostfp@1.2.0"):
        result["routes"].append(dict(source=DAW, target=target, profile="production-daw-v1",
                                     options=["ppq", "projectId", "profile"], nativeAudioRegions=256,
                                     staticMixer=True, maxSubmixes=8, maxReturns=8, panModes=["step", "linear"],
                                     sendTypes=["post"] if target == "ostfp@1.2.0" else ["pre", "post"],
                                     maxSendDb=0 if target == "ostfp@1.2.0" else 24))
    if large:
        media.describe(result["routes"], pcm.codec() is not None)
        result.update(resourceProfile="large-media-v1", maxBytes=media.FRAME_BYTES)
    for route in result["routes"]:
        if route["target"] == DAW and (route.get("scoreProfile") == score_daw.PROFILE
                                       or route.get("profile") == "production-daw-v1"):
            route["options"] = [*route["options"], "noteLoopTicks", "noteLoopSnapshot"]
            route["noteLoopWindows"] = True
            route["noteLoopCursors"] = True
        if route["source"] == DAW and route["target"] in (CORE, "ostfp@1.2.0", "ostfp@2.0.0"):
            route["notePlayStops"] = True
            route["sharedNotePlayStops"] = True
            route["secondsNotePlacements"] = True
            route["nestedSecondsNotes"] = True
            route["secondNotes"] = True
            route["directSecondNotes"] = True
            route["nestedSecondGates"] = True
            route["sharedSecondLists"] = True
            route["secondsLanes"] = True
            route["sharedLaneClocks"] = True
            route["nestedLaneReferences"] = True
            route["noteLoopSnapshot"] = True
            route["noteLoopWindows"] = True
            route["noteLoopCursors"] = True
        if route.get("scoreProfile") == score_daw.PROFILE and route["source"] in (CORE, "ostf@5.2.0"):
            route["options"] = [*route["options"], "mixSnapshot", "zeroGainAtMinus100Db"]
            route["mixSnapshotPan"] = ["step", "linear", "clear"]
        if route.get("productionProfile", route.get("profile")) == "production-daw-v1":
            from ._clip_warp import backend
            route["options"] = [*route["options"], "renderRegions", "allowNoteOnly", "zeroGainAtMinus100Db", "gainAutomation"]
            if route["source"].startswith("ostfp@") or route["target"].startswith("ostfp@"):
                route["routedNoteTailAttributesZlib"] = True
                route["routedNoteTailAttributeIndices"] = True
                route["localNoteMarkers"] = True
                route["localNoteGroups"] = True
                route["localNoteCurves"] = True
                route["localNoteCurveClocks"] = True
                route["localNoteClipClocks"] = True
                route["mixedNoteClipClocks"] = True
            if route["source"] == DAW:
                route["mixedSecondsPan"] = True
                route["audioLayoutSnapshot"] = True
                route["sharedAudioLayouts"] = True
                route["sharedWarpLayouts"] = True
                route["sharedAutomationLayouts"] = True
                route["trackAutomationLayouts"] = True
                route["nestedTrackAutomationLayouts"] = True
                route["noteEnvelopeLayouts"] = True
                route["mixedNoteEnvelopeLayouts"] = True
                route["multipleNoteGroupLayouts"] = True
                route["sharedNoteReferences"] = True
                route["nestedNoteReferenceLayouts"] = True
                route["parentNoteWindows"] = True
                route["branchedNoteReferences"] = True
                route["mixedReferenceBranches"] = True
                route["partialInlineVisits"] = True
                route["inlineNoteWindows"] = True
                route["laterNoteLoopVisits"] = True
                route["sharedNoteLoopSources"] = True
                route["nestedSharedNoteSources"] = True
                route["nestedSharedNoteLanes"] = True
                route["explicitOwnerNoteTracks"] = True
                route["routedNoteWindows"] = True
                route["routedArrangementOrder"] = True
                route["fullyRoutedNoteWindows"] = True
                route["adjacentRoutedNoteWindows"] = True
                route["emptyNoteDestinations"] = True
                route["noteDestinationLayouts"] = True
                route["nestedNoteDestinationLayouts"] = True
                route["mixedDepthNoteGroups"] = True
                route["nestedNoteGroupsWithoutAutomation"] = True
                route["singleNestedNoteGroup"] = True
                route["nestedNoteSeconds"] = True
                route["routedNoteTailTicks"] = True
                route["routedNoteTailMarkers"] = True
                route["options"].append("preserveEmptyClips")
                route["routedNoteTailAttributes"] = True
                route["secondsNoteReferenceLayouts"] = True
                route["sharedAudioClocks"] = True
                route["secondsWarpPlacements"] = True
                route["sharedCurvePlacements"] = True
                route["mixedSecondsContainers"] = True
                route["relativeWarpPlacements"] = True
                route["audioLoopStops"] = True
                route["secondsAutomation"] = True
                route["localSecondsAutomation"] = True
                route["warpSnapshot"] = True
                route["audioLoopSnapshot"] = True
                route["placedAudioLoops"] = True
                route["options"].extend(["splitBranchNoteWindows", "splitInlineNoteWindows", "drumChannels", "drumMapping", "resolveNoteLoops", "resolveAudioLoops", "resolveClipTiming", "resolveLaneAutomation", "resolveNotes", "renderVolumeAutomation", "splitWarpMarkers",
                                         "linearizeMixedPan", "linearizeLocalPan", "extendAutomationTail"])
            if route["target"] == DAW:
                route["options"].extend(["silenceMutedPrints", "mixSnapshot", "audioLoopSnapshot", "warpSnapshot", "audioLayoutSnapshot"])
                route["mixSnapshotPan"] = ["step", "linear", "clear"]
            route.update(audioOnly=True, editableFit=["followRate", "preserve"], renderBits=24, maxRenderedRegions=64,
                         renderPreservePitch=backend() is not None)
        if route.get("profile") in ("arrangement-v1", "arrangement-zip-v1"):
            route.update(embeddedWarps=True, playStop=True, audioReferences=True,
                         nestedClips=True, emptyBeatClips=True, warpLoops=True, maxClipLevels=8,
                         containerFades=True, secondsFades=True, nestedAudioLoops=True, nestedAudioSeconds=True,
                         nestedLanes=True, laneTrackRouting=True, directLaneNotes=True)
            if route["source"] == DAW:
                route["options"].extend(["resolveClipTiming", "resolveLaneAutomation"])
                route["sharedLaneClocks"] = True
                route["nestedLaneReferences"] = True
                route["sharedAudioClocks"] = True
                route["secondsWarpPlacements"] = True
                route["sharedCurvePlacements"] = True
                route["mixedSecondsContainers"] = True
                route["relativeWarpPlacements"] = True
                route["audioLoopStops"] = True
                route["nestedPanModes"] = ["hold", "linear"]
                route["secondsAutomation"] = True
                route["localSecondsAutomation"] = True
                route["nestedVolumeUnits"] = ["linear", "decibel", "normalized"]
                route["matchingAutomationOverlap"] = True
            if route["target"] == DAW:
                route["options"] = ["renderClips", "renderVolumeAutomation"]
                route["printVolumeUnits"] = ["linear", "decibel"]
                from ._clip_warp import backend
                installed = backend() is not None
                route.update(renderBits=24, maxRenderedClips=64, rateWarp=True,
                             pitchRanges=installed, preservePitch=installed, maxWarpMarkers=128,
                             stretchBackend="signalsmith-stretch@1.3.2" if installed else None)
            route.update(panInterpolation=["hold", "linear"], volumeUnits=["linear", "decibel"])
    return result


def core_scope(data, ids, singing):
    try:
        parse_json(data)
        score = json.loads(data)
    except SdkError as exc:
        raise Problem("invalid", exc.diagnostic.code, "/") from exc
    require(isinstance(score, dict) and score.get("format") == "OSTF", "invalid", "CORE", "/format")
    require(score.get("version") == "6.0.0", "unsupported", "VERSION", "/version")
    tracks = score["tracks"]
    require(isinstance(tracks, list) and tracks, "invalid", "TRACKS", "/tracks")
    require(len(tracks) <= 8, "unsupported", "TRACK_LIMIT", "/tracks")
    all_ids = [t["id"] for t in tracks]
    require(len(set(all_ids)) == len(tracks), "invalid", "DUPLICATE_ID", "/tracks")
    require(ids is None or set(ids) <= set(all_ids), "invalid", "TRACK_ID", "/trackIds")
    ppq = score["ppq"]
    require(type(ppq) is int and ppq > 0, "invalid", "PPQ", "/ppq")
    timeline = score["timeline"]
    for key in ("tempoChanges", "meterChanges"):
        path = "/timeline/" + key
        require(isinstance(timeline[key], list) and timeline[key], "invalid", "CLOCK", path)
        require(len(timeline[key]) == 1, "unsupported", "CLOCK_CHANGE", path + "/1")
    m = timeline["meterChanges"][0]
    require((m["numerator"], m["denominator"]) == (4, 4), "unsupported", "METER", "/timeline/meterChanges/0")
    require(type(timeline["duration"]) is int and timeline["duration"] > 0,
            "invalid", "DURATION", "/timeline/duration")
    require(timeline["duration"] * 480 % ppq == 0, "unsupported", "OFF_GRID", "/timeline/duration")
    warnings = []
    if singing:
        for i, unit in enumerate(score["lyrics"]["units"]):
            if unit.get("phonetics") or unit.get("pronunciation"):
                warnings.append(dict(code="PRONUNCIATION_LOSS", path=f"/lyrics/units/{i}"))
                break
    for key in ("resources", "soundSlots", "notation", "mixer", "audio", "automation"):
        if score.get(key):
            warnings.append(dict(code="NOT_TRANSFERRED", path="/" + key))
    if not singing and score.get("lyrics", {}).get("alignments"):
        warnings.append(dict(code="NOT_TRANSFERRED", path="/lyrics"))
    if timeline.get("sections"):
        warnings.append(dict(code="NOT_TRANSFERRED", path="/timeline/sections"))
    for i, track in enumerate(tracks):
        path = f"/tracks/{i}"
        if ids is not None and track["id"] not in ids:
            warnings.append(dict(code="EXCLUDED_TRACK", path=path))
            continue
        if any(track.get(key) for key in ("mixer", "automation", "devices", "audio")):
            warnings.append(dict(code="TRACK_SETTINGS_LOSS", path=path))
        require(track["trackType"] == "melodic", "unsupported", "TRACK_TYPE", path + "/trackType")
        if singing:
            voices = [v for v in score["lyrics"]["voices"] if v["trackId"] == track["id"]]
            require(len(voices) == 1, "unsupported", "VOICE_MAPPING", path)
        for j, clip in enumerate(track["clips"]):
            if any(clip.get(key) for key in ("loop", "loopStart", "loopEnd", "loopLength", "playStart")):
                raise Problem("unsupported", "CLIP", path + f"/clips/{j}")
            for k, note in enumerate(clip["notes"]):
                pos = path + f"/clips/{j}/notes/{k}"
                require(type(note["start"]) is int and type(note["duration"]) is int,
                        "invalid", "TICKS", pos)
                require(type(note.get("pitch")) is int and 0 <= note["pitch"] <= 127,
                        "invalid" if "pitch" in note else "unsupported", "PITCH", pos + "/pitch")
                start = clip["start"] + note["start"]
                require(note["duration"] > 0, "invalid", "DURATION", pos + "/duration")
                require(start * 480 % ppq == 0 and note["duration"] * 480 % ppq == 0,
                        "unsupported", "OFF_GRID", pos)
                if "channel" in note and note["channel"] != 1:
                    raise Problem("unsupported", "CHANNEL", pos + "/channel")
                if "releaseVelocity" in note or "phonemes" in note:
                    warnings.append(dict(code="EXPRESSION_LOSS", path=pos))
                    require(len(warnings) <= 128, "limit", "DIAGNOSTICS", path)
    return warnings


def daw_scope(data):
    with ZipFile(BytesIO(data)) as archive:
        names = archive.namelist()
        require("project.xml" in names and len(names) == len(set(names)), "invalid", "ZIP", "/")
        require(set(names) == {"project.xml", "metadata.xml"}, "unsupported", "MEMBERS", "/")
        for member in names:
            entry = archive.getinfo(member)
            require(entry.file_size <= LIMIT, "limit", "MEMBER_SIZE", member)
            require(not entry.flag_bits & 1, "unsupported", "ENCRYPTION", member)
            require(entry.compress_type in (0, 8), "unsupported", "COMPRESSION", member)
            xml = archive.read(member)
            require(b"<!" not in xml and b"\0" not in xml, "invalid", "XML", member)
            root = ET.fromstring(xml.decode("utf-8"))
            if member == "metadata.xml":
                require(root.tag == "MetaData", "invalid", "ROOT", member)
                continue
            require(root.tag == "Project", "invalid", "ROOT", member)
            require(root.get("version") == "1.0", "unsupported", "VERSION", member + "/@version")
            for i, note in enumerate(root.iter("Note")):
                path = f"project.xml//Note[{i+1}]"
                for key in ("key", "channel"):
                    if key in note.attrib:
                        require(note.attrib[key].isascii() and note.attrib[key].isdigit()
                                and len(note.attrib[key]) <= 3 and int(note.attrib[key]) <= (127 if key == "key" else 15),
                                "invalid", "NOTE", path + "/@" + key)
                require(note.get("channel", "0") == "0", "unsupported", "CHANNEL", path + "/@channel")
            require(root.find("Structure") is not None and root.find("Arrangement") is not None,
                    "invalid", "STRUCTURE", member)
            for tag in ("TempoAutomation", "TimeSignatureAutomation", "Audio", "Points", "Markers",
                        "Volume", "Pan", "Devices", "Sends"):
                require(root.find(".//" + tag) is None, "unsupported", "FEATURE", member + "//" + tag)
            for i, clip in enumerate(root.iter("Clip")):
                require(not {"loopStart", "loopEnd", "reference"}.intersection(clip.attrib),
                        "unsupported", "CLIP", f"project.xml//Clip[{i+1}]")
    return []


def prepare(req, data, *, large=False):
    require(isinstance(req.get("source"), str) and isinstance(req.get("target"), str),
            "invalid", "FORMAT", "/source")
    require(set(req) <= {"v", "op", "source", "target", "trackIds", "options"},
            "unsupported", "OPTION", "/")
    src, dst = req["source"], req["target"]
    opts = req.get("options", {})
    incoming, outgoing = media.limits(src, dst) if large else (LIMIT, LIMIT)
    require(len(data) <= incoming, "limit", "FRAME", "/")
    # Bind the outer bytes before any extraction or legacy score projection.
    adopted = opts.get("adoptedPart") if isinstance(opts, dict) else None
    if (src in _PART_SOURCES and dst in (notation.XML, notation.MXL, notation.PDF)
            and isinstance(adopted, dict) and "sourceSha256" in adopted):
        path = "/options/adoptedPart/sourceSha256"
        selection = adopted.copy()
        digest = selection.pop("sourceSha256")
        require(isinstance(digest, str) and len(digest) == 64 and all(c in "0123456789abcdef" for c in digest),
                "invalid", "SOURCE_DIGEST", path)
        require(digest == sha256(data).hexdigest(), "stale", "PART_SOURCE_CHANGED", path)
        opts = dict(opts, adoptedPart=selection)
        req = dict(req, options=opts)
    if dst == DAW and isinstance(opts, dict) and "noteLoopSnapshot" in opts:
        path = "/options/noteLoopSnapshot"
        snapshot = opts["noteLoopSnapshot"]
        require(isinstance(snapshot, dict) and set(snapshot) == {"sourceSha256", "noteLoopTicks"}
                and "noteLoopTicks" not in opts, "invalid", "LOOP_SNAPSHOT", path)
        digest = snapshot["sourceSha256"]
        require(isinstance(digest, str) and len(digest) == 64 and all(c in "0123456789abcdef" for c in digest),
                "invalid", "LOOP_DIGEST", path+"/sourceSha256")
        require(digest == sha256(data).hexdigest(), "stale", "LOOP_SOURCE", path+"/sourceSha256")
        replay = dict(opts)
        del replay["noteLoopSnapshot"]
        replay["noteLoopTicks"] = snapshot["noteLoopTicks"]
        try:
            meta, output = prepare(dict(req, options=replay), data, large=large)
        except Problem as exc:
            if exc.path.startswith("/options/noteLoopTicks"):
                raise Problem(exc.status, exc.code, path+exc.path[len("/options"):]) from exc
            raise
        meta["options"] = opts
        return meta, output
    if large and (src, dst) in media.BUNDLE_PAIRS:
        require(isinstance(opts, dict) and "trackIds" not in req, "unsupported", "OPTION", "/options")
        return archive_model.convert(src, dst, data, require, opts)
    if src in arrangement.TARGETS and dst == CORE:
        require(opts == {} and "trackIds" not in req, "unsupported", "OPTION", "/options")
        return voice_input.convert(src, data, require, replay_limit=incoming)
    if src == DAW and dst in ("ostfp@2.0.0", "ostfp@1.2.0"):
        from ._daw_production import convert as mixed
        return mixed(req, data, outgoing, require)
    if (src, dst) in notation_project.PAIRS:
        return notation_project.convert(req, data, require, outgoing)
    if src in midi.FILES and dst in midi_project.TARGETS:
        return midi_project.convert(req, data, require, outgoing)
    if src in package.VERSIONS or (src, dst) in package.WRITERS:
        # Only pass through a larger nested budget when the outer route offers it.
        def project_score(request, score):
            return prepare(request, score, large=large and dst == "svp@113")
        if dst == DAW and isinstance(opts, dict) and "mixSnapshot" in opts:
            require(opts.get("profile") == "production-daw-v1", "unsupported", "PROFILE", "/options/profile")
        return package.convert(req, data, require, project_score, incoming)
    if src in arrangement.SOURCES and dst == chordpro.TARGET:
        require("trackIds" not in req, "unsupported", "OPTION", "/trackIds")
        return chordpro.convert(src, data, opts, require)
    if (src, dst) in pcm.PAIRS:
        require(opts == {} and "trackIds" not in req, "unsupported", "OPTION", "/options")
        return pcm.convert(src, dst, data, require, outgoing)
    if (src, dst) in score_midi.PAIRS:
        require("trackIds" not in req or req["trackIds"] is not None, "invalid", "TRACK_SELECTION", "/trackIds")
        return score_midi.convert(src, dst, data, req.get("trackIds"), opts, require, outgoing)
    if (src, dst) in midi.PAIRS or (src, dst) == (midi.NOTES, "smf@1"):
        require(opts == {} and "trackIds" not in req, "unsupported", "OPTION", "/options")
        return midi.convert(src, dst, data, require, outgoing)
    if ((src, dst) in ((CORE, DAW), ("ostf@5.2.0", DAW), (DAW, CORE)) and isinstance(opts, dict)
            and opts.get("profile") == score_daw.PROFILE):
        require("trackIds" not in req or req["trackIds"] is not None, "invalid", "TRACK_SELECTION", "/trackIds")
        if dst == DAW and "mixSnapshot" in opts:
            from ._production_daw import score_snapshot
            return score_snapshot(req, data, require)
        return score_daw.convert(src, dst, data, req.get("trackIds"), opts, require)
    if (src, dst) in notation.PAIRS:
        require(isinstance(opts, dict) and "trackIds" not in req, "unsupported", "OPTION", "/options")
        return notation.convert(src, dst, data, require, opts)
    if (src, dst) in ((DAW, archive_model.MODEL), (archive_model.MODEL, DAW)):
        require(isinstance(opts, dict) and "trackIds" not in req, "unsupported", "OPTION", "/options")
        return archive_model.convert(src, dst, data, require, opts)
    if src in arrangement.SOURCES and dst in arrangement.TARGETS and (
            dst == "svp@113" or src != CORE or isinstance(opts, dict) and "profile" in opts):
        require(isinstance(opts, dict), "invalid", "OPTION", "/options")
        require("trackIds" not in req or req["trackIds"] is not None, "invalid", "TRACK_SELECTION", "/trackIds")
        return arrangement.project(data, src, dst, req.get("trackIds"), opts, require, output_limit=outgoing)
    require((src, dst) == (DAW, CORE) or (src == CORE and dst in (DAW, *VOCALS)),
            "unsupported", "ROUTE", "/target")
    ids, opts = req.get("trackIds"), req.get("options", {})
    if "trackIds" in req:
        require(isinstance(ids, list) and 1 <= len(ids) <= 8 and all(isinstance(t, str) and t for t in ids)
                and len(set(ids)) == len(ids), "invalid", "TRACK_SELECTION", "/trackIds")
        require(src == CORE, "unsupported", "TRACK_SELECTION", "/trackIds")
    require(isinstance(opts, dict) and set(opts) <= ({"missingVelocity"} if dst == DAW else set()),
            "unsupported", "OPTION", "/options")
    velocity = opts.get("missingVelocity", 100)
    require(type(velocity) is int and 1 <= velocity <= 127, "invalid", "VELOCITY", "/options/missingVelocity")
    require(data, "invalid", "EMPTY", "/")
    warnings = daw_scope(data) if src == DAW else core_scope(data, ids, dst in VOCALS)
    if dst in VOCALS:
        require(available(VOCALS[dst]), "unsupported", "CODEC_REQUIRED", "/target")
        try:
            with TemporaryDirectory(prefix="ostf-convert-") as tmp:
                output, report = vocal._convert(data, ".ostf", VOCALS[dst], Path(tmp), ids)
        except (SdkError, ValueError):
            raise
        except Exception as exc:
            raise Problem("failed", "CODEC", "/target") from exc
        if dst == "svp@100":
            valid = json.loads(output.rstrip(b"\0"))["version"] == 100
        elif dst == "vsqx@4":
            valid = ET.fromstring(output).tag == "{http://www.yamaha.co.jp/vocaloid/schema/vsq4/}vsq4"
        else:
            import yaml
            decoded = yaml.safe_load(output)
            valid = str(decoded["ustx_version"]) == "0.6" and decoded["resolution"] == 480
        require(valid, "failed", "CODEC_VERSION", "/target")
    else:
        operation = "import-dawproject" if src == DAW else "export-dawproject"
        output, report = daw.prepare(operation, data, track_ids=ids, missing_velocity=velocity)
        if report.get("defaultedVelocityCount"):
            warnings.append(dict(code="DEFAULT_VELOCITY", path="/tracks", value=velocity,
                                 count=report["defaultedVelocityCount"]))
    report.pop("approval", None)
    return dict(source=src, target=dst, trackIds=ids, options=opts, warnings=warnings, report=report), output


def receive(stream, large=False):
    prefix = stream.read(8)
    if not prefix:
        raise EOFError
    require(len(prefix) == 8, "invalid", "TRUNCATED", "/")
    size, length = struct.unpack(">II", prefix)
    require(0 < size <= HEADER and length <= (media.FRAME_BYTES if large else LIMIT), "limit", "FRAME", "/")
    head = stream.read(size)
    require(len(head) == size, "invalid", "TRUNCATED", "/")
    try:
        parse_json(head)
        req = json.loads(head)
    except SdkError as exc:
        raise Problem("invalid", "HEADER", "/") from exc
    require(isinstance(req, dict) and type(req.get("v")) is int and req["v"] == 1,
            "unsupported", "PROTOCOL", "/v")
    if large:
        maximum = media.limits(req.get("source"), req.get("target"))[0] if req.get("op") in ("preview", "acceptLoss") else 0
        if req.get("op") in ("identifyJson", "notationParts"):
            maximum = LIMIT
        require(length <= maximum, "limit", "FRAME", "/")
    data = stream.read(length)
    require(len(data) == length, "invalid", "TRUNCATED", "/")
    return req, data


def send(stream, status, meta, data=b"", budget=LIMIT):
    head = json.dumps(dict(meta, v=1, status=status), separators=(",", ":"), allow_nan=False).encode()
    require(len(head) <= HEADER and len(data) <= budget, "limit", "RESPONSE", "/")
    stream.write(struct.pack(">III", STATUS.index(status), len(head), len(data)))
    stream.write(head)
    stream.write(data)
    stream.flush()


def transaction(reader, writer, large=False):
    req, source = receive(reader, large)
    if req.get("op") == "notationParts":
        require(set(req) - {"trackId"} == {"op", "v", "source"}, "invalid", "UNEXPECTED_INPUT", "/")
        if "trackId" in req:
            require(isinstance(req["trackId"], str) and req["trackId"].strip(),
                    "invalid", "PART_TRACKS", "/trackId")
        src = req["source"]
        require(src in _PART_SOURCES, "unsupported", "ROUTE", "/source")
        original = source if src == CORE else package.extract(source, src, require, package.LIMITS)[0]
        current = original
        if src == notation_project.OLD:
            current = notation_project.project_fields(json.loads(original), False, require)
        parts = notation._part_catalog(current, require)
        if "trackId" in req:
            parts = [part for part in parts if req["trackId"] in part["trackIds"]]
            require(len(parts) == 1, "unsupported", "PART_TRACKS", "/trackId")
        send(writer, "ok", dict(source=src, sourceSha256=sha256(source).hexdigest(),
                                scoreSha256=sha256(original).hexdigest(), parts=parts))
        return
    if req.get("op") == "identifyJson":
        require(set(req) == {"op", "v"}, "invalid", "UNEXPECTED_INPUT", "/")
        send(writer, "ok", _identify_json(source))
        return
    if req.get("op") == "capabilities":
        require(not source and set(req) <= {"op", "v", "formatKinds"}, "invalid", "UNEXPECTED_INPUT", "/")
        if "formatKinds" in req:
            kinds = req["formatKinds"]
            require(isinstance(kinds, list) and len(kinds) <= 128
                    and all(isinstance(k, str) and 1 <= len(k) <= 64 and k.isascii()
                            and k[0].isalnum() and all(c.isalnum() or c in "-_." for c in k) for k in kinds)
                    and len(set(kinds)) == len(kinds), "invalid", "FORMAT_KINDS", "/formatKinds")
        result = capabilities(large)
        if "formatKinds" in req:
            accepted = set(kinds)
            result["routes"] = [r for r in result["routes"]
                                if r["source"].partition("@")[0] in accepted
                                and r["target"].partition("@")[0] in accepted]
            result["formatKinds"] = kinds
            visible = {r["source"] for r in result["routes"]}
            result["identifyJson"]["sources"] = [s for s in _JSON_FIELDS if s in visible]
            written = {r["source"] for r in result["routes"] if "adoptedPart" in r.get("options", [])}
            result["notationParts"]["sources"] = [s for s in _PART_SOURCES if s in written]
        send(writer, "ok", result)
        return
    require(req.get("op") == "preview", "unsupported", "OPERATION", "/op")
    preview = req
    if "identifiedSha256" in req:
        preview = req.copy()
        digest = preview.pop("identifiedSha256")
        require(isinstance(digest, str) and len(digest) == 64 and all(c in "0123456789abcdef" for c in digest),
                "invalid", "DIGEST", "/identifiedSha256")
        require(len(source) <= LIMIT, "limit", "FRAME", "/")
        require(digest == sha256(source).hexdigest(), "stale", "IDENTIFIED_INPUT", "/identifiedSha256")
        require(req.get("source") == _identify_json(source)["source"], "invalid", "FORMAT", "/source")
    meta, candidate = prepare(preview, source, large=large)
    budget = media.limits(req["source"], req["target"])[1] if large else LIMIT
    send(writer, "lossy", meta, candidate, budget)
    decision, current = receive(reader, large)
    if decision == {"v": 1, "op": "cancel"} and not current:
        send(writer, "cancelled", {})
        return
    require(json.dumps(decision, sort_keys=True) == json.dumps(dict(req, op="acceptLoss"), sort_keys=True)
            and current == source,
            "stale", "PREVIEW_CHANGED", "/")
    send(writer, "ok", meta, candidate, budget)


def serve(reader, writer, *, large=False):
    try:
        transaction(reader, writer, large)
        return
    except EOFError:
        return
    except Problem as exc:
        status, code, path = exc.status, exc.code, exc.path
    except SdkError as exc:
        code, path = exc.diagnostic.code, exc.pointer or "/"
        status = {"SDK.RESOURCE_LIMIT": "limit", "SDK.UNSUPPORTED_FORMAT": "unsupported"}.get(code, "invalid")
    except (BadZipFile, DeflateError, ET.ParseError, UnicodeError, KeyError, TypeError, AttributeError, IndexError, RecursionError):
        status, code, path = "invalid", "CONTENT", "/"
    except (ValueError, NotImplementedError):
        status, code, path = "unsupported", "PROFILE", "/"
    except Exception:
        status, code, path = "failed", "ENGINE", "/"
    send(writer, status, dict(error=dict(code=code, path=path)))


if __name__ == "__main__":
    # Never mix Python codec messages into the binary response.
    output = sys.stdout.buffer
    with redirect_stdout(sys.stderr):
        if sys.argv[1:] not in ([], ["--large-media"]):
            raise SystemExit(64)
        serve(sys.stdin.buffer, output, large=bool(sys.argv[1:]))
