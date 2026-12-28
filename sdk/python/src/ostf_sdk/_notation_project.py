"""Checked notation projects. The 5.2 path accepts only the generated score subset."""
from hashlib import sha256
import json
import re

from . import _notation_worker as notation
from . import _package_conversion as package
from ._midi_project import encode, store_legacy
from ._package import package_score

OLD = "ostfp@1.2.0"
CURRENT = "ostfp@2.0.0"
INPUTS = (notation.XML, notation.MXL)
PROFILE = "notation-project-v1"
PAIRS = [(s, t) for s in INPUTS for t in (OLD, CURRENT)] + [(OLD, t) for t in (*INPUTS, notation.PDF)]


def routes():
    pdf = next(r for r in notation.routes() if r["target"] == notation.PDF)
    return [dict(pdf, source=OLD, profile=PROFILE, scoreOnly=True, requiredOptions=["adoptedPart"],
                 projection=package.VERSIONS[OLD]) if t == notation.PDF else
            dict(source=s, target=t, profile=PROFILE, scoreOnly=True, maxParts=8,
                 options=["syncNotePitches", "syncNoteTiming", "syncNoteSet", "syncLyrics", "lyricSource", "phraseUnits", "chordReference", "adoptedPart"] if s == OLD else ["fallbackBpm", "projectId", "chordReference"],
                 projection=package.VERSIONS[OLD if s == OLD else t])
            for s, t in PAIRS]


def project_fields(score, writing, require):
    drums = len(score["tracks"]) == 1 and score["tracks"][0].get("trackType") == "drum"
    fields = {"song", "timeline", "tracks", "harmony", "soundSlots", "resources", "lyrics", "notation", "ppq"}
    require(set(score) == fields | {"format", "version"} and not score["resources"] and (drums or not score["soundSlots"])
            and score["notation"]["profileVersion"] == "1.0.0" and 1 <= len(score["tracks"]) <= 8
            and 1 <= len(score["notation"]["parts"]) <= 8,
            "unsupported", "NOTATION_SUBSET", "/score")
    routed = {i for index, definition in enumerate(score["notation"]["parts"])
              if "instrumentIds" in definition and not drums for i, _ in notation._lanes(score, index)}
    for i, part in enumerate(score["tracks"]):
        path = f"/tracks/{i}"
        channel = dict(mode="singleChannel", channel=i+1)
        if drums:
            require(part.get("midi") == dict(mode="singleChannel", channel=10),
                    "unsupported", "ROUTING", path)
            continue
        explicit = i in routed
        require(part.get("trackType") == "melodic" and (explicit or
                part.get("midi") == (None if writing else channel)), "unsupported", "ROUTING", path)
        if not explicit and writing:
            part["midi"] = channel
        elif not explicit:
            del part["midi"]
        for j, clip in enumerate(part["clips"]):
            require("midiEvents" not in clip, "unsupported", "PERFORMANCE", f"{path}/clips/{j}")
            for k, note in enumerate(clip["notes"]):
                require("pitch" in note and "channel" not in note and
                        (("velocity" not in note) if writing else note.get("velocity") == 80),
                        "unsupported", "PERFORMANCE", f"{path}/clips/{j}/notes/{k}")
                if writing:
                    note["velocity"] = 80
                else:
                    del note["velocity"]
    return encode(dict(format="OSTF", version="5.2.0" if writing else "6.0.0",
                       **{key: score[key] for key in score if key in fields}))


def _sync_pitch(current, require):
    """Resolve only pitch conflicts in the importer's untransposed notation."""
    from ._notation_melody import _LETTERS, _NATURAL, _spelling

    score = json.loads(current)
    written = score["notation"]
    require(not written.get("attributeChanges") and
            all(not ({"key", "transpose"} & set(staff["initialAttributes"])) for staff in written["staves"]),
            "unsupported", "PITCH_CONTEXT", "/notation/staves")
    natural = dict(zip(_LETTERS, _NATURAL))
    groups = {}
    for i, event in enumerate(written["events"]):
        if event["kind"] != "note":
            continue
        path = f"/notation/events/{i}"
        match = re.fullmatch(r"(p[1-8]:)?event:(.+):([0-9]+)", event["id"])
        require(match, "unsupported", "PITCH_BINDING", path)
        identity = (match[1] or "") + match[2]
        groups.setdefault(identity, []).append(event)
    edits = []
    for i, part in enumerate(score["tracks"]):
        for j, clip in enumerate(part["clips"]):
            for k, note in enumerate(clip["notes"]):
                path = f"/tracks/{i}/clips/{j}/notes/{k}/pitch"
                notes = groups.pop(note["id"], None)
                require(notes, "unsupported", "PITCH_BINDING", path)
                pitch = note["pitch"]
                require(type(pitch) is int and 0 <= pitch <= 127, "invalid", "PITCH", path)
                old = notes[0]["writtenPitch"]
                require(all(e["writtenPitch"] == old for e in notes), "unsupported", "PITCH_TIE", path)
                require(old.get("step") in natural and type(old.get("octave")) is int and
                        type(old["alter"]["numerator"]) is int, "invalid", "PITCH", path)
                previous = (old["octave"] + 1) * 12 + natural[old["step"]] + old["alter"]["numerator"]
                require(old == _spelling(previous), "unsupported", "PITCH_CONTEXT", path)
                if pitch != previous:
                    edits.append((note, notes, pitch, path))
                    note["pitch"] = previous
    require(not groups, "unsupported", "PITCH_BINDING", "/notation/events")
    if edits:
        # Verify the old notation and every non-pitch binding before changing it.
        notation.checked_export(encode(score))
        for note, notes, pitch, _ in edits:
            note["pitch"] = pitch
            for event in notes:
                event["writtenPitch"] = _spelling(pitch)
    return encode(score), edits


def convert(req, data, require, budget):
    src, dst, opts = req["source"], req["target"], req.get("options", {})
    require(isinstance(opts, dict) and "trackIds" not in req, "unsupported", "OPTION", "/options")
    if src == OLD:
        if dst == notation.PDF:
            require(set(opts) == {"adoptedPart"}, "unsupported", "ADOPTED_PART_REQUIRED", "/options")
        require(set(opts) <= {"syncNotePitches", "syncNoteTiming", "syncNoteSet", "syncLyrics", "lyricSource", "phraseUnits", "chordReference", "adoptedPart"}, "unsupported", "OPTION", "/options")
        if "adoptedPart" in opts:
            require(set(opts) <= {"adoptedPart", "chordReference"}, "unsupported", "ADOPTION_SYNC", "/options")
        sync = opts.get("syncNotePitches", False)
        require(type(sync) is bool, "invalid", "OPTION", "/options/syncNotePitches")
        core, path = package.extract(data, src, require, package.LIMITS)
        timing = opts.get("syncNoteTiming", False)
        require(type(timing) is bool, "invalid", "OPTION", "/options/syncNoteTiming")
        score = json.loads(core)
        if any(t.get("trackType") == "drum" for t in score["tracks"]):
            require(set(opts) <= {"adoptedPart"}, "unsupported", "DRUM_SYNC", "/options")
        current = project_fields(score, False, require)
        membership = opts.get("syncNoteSet", False)
        require(type(membership) is bool, "invalid", "OPTION", "/options/syncNoteSet")
        selected = "lyricSource" in opts
        words = opts.get("syncLyrics", selected)
        require(not selected or words is True, "invalid", "LYRIC_SOURCE", "/options/syncLyrics")
        require(selected or "phraseUnits" not in opts, "invalid", "PHRASE_UNITS", "/options/phraseUnits")
        require(type(words) is bool, "invalid", "OPTION", "/options/syncLyrics")
        if words:
            from ._notation_words import detach, reconcile
            projection = json.loads(current)
            if selected:
                from ._notation_words import select_text
                conflicts, readings = select_text(projection["lyrics"], opts, require)
            saved, lines = detach(projection, require)
            current = encode(projection)
        inserted, removed, changes = {}, {}, {}
        if timing or membership:
            from ._notation_timing import restore_note_set, restore_written_times, rebuild
            prior = json.loads(current)
            if membership:
                inserted, removed = restore_note_set(prior, require)
            changes = restore_written_times(prior, require, removed)
            require(not changes or timing, "unsupported", "TIMING_CONFLICT", "/tracks")
            current = encode(prior)
        if sync:
            current, edits = _sync_pitch(current, require)
        if changes or inserted or removed:
            notation.checked_export(current)
            current = rebuild(current, changes, require, inserted, removed)
        if words:
            current, changed, added = reconcile(current, saved, lines, inserted, require)
        settings = {k: v for k, v in opts.items() if k in ("chordReference", "adoptedPart")}
        meta, output = notation.convert(notation.CORE, dst, current, require, settings, original_score=core)
        if words:
            meta["report"].update(changedLyrics=changed, addedLyrics=added)
            if changed or added:
                meta["warnings"].append(dict(code="SYNCED_LYRICS", path="/lyrics/alignments"))
                meta["report"]["notPreserved"].append("previous written text and phrase grouping")
        if selected:
            meta["report"].update(lyricSource=opts["lyricSource"], conflictingPhrases=len(conflicts),
                                  projectedReadings=readings)
            if conflicts:
                meta["warnings"].append(dict(code="LYRIC_SOURCE_SELECTED", path=conflicts[0]))
                meta["report"]["notPreserved"].append("alternate lyric text")
            if readings:
                meta["warnings"].append(dict(code="READINGS_AS_TEXT", path="/lyrics/units"))
                meta["report"]["notPreserved"].append("separate pronunciation and original unit text")
        if membership:
            meta["report"].update(insertedNotes=sum(map(len, inserted.values())), removedNotes=len(removed))
            if inserted:
                meta["warnings"].append(dict(code="INSERTED_NOTES", path=next(iter(inserted.values()))[0][1]))
            if removed:
                meta["warnings"].append(dict(code="REMOVED_NOTES", path=next(iter(removed.values()))))
            if inserted or removed:
                meta["report"]["notPreserved"].append("previous note set and rhythm spelling")
        if timing:
            meta["report"]["retimedNotes"] = len(changes)
            if changes:
                meta["warnings"].append(dict(code="SYNCED_NOTE_TIMING", path=next(iter(changes.values()))[2]))
                meta["report"]["notPreserved"].append("previous rhythm spelling")
        if sync:
            meta["report"].update(syncedNotes=len(edits), syncedEvents=sum(len(e[1]) for e in edits))
            if edits:
                meta["warnings"].append(dict(code="SYNCED_NOTE_PITCH", path=edits[0][3]))
                meta["report"]["notPreserved"].append("previous written pitches")
        meta["report"]["notPreserved"].extend(["assets", "session state", "companion documents"])
    else:
        project_id = opts.get("projectId", "notation-" + sha256(data).hexdigest())
        require(isinstance(project_id, str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,127}", project_id),
                "invalid", "PROJECT_ID", "/options/projectId")
        settings = {k: v for k, v in opts.items() if k != "projectId"}
        meta, core = notation.convert(src, notation.CORE, data, require, settings)
        score = json.loads(core)
        if dst == OLD:
            core = project_fields(score, True, require)
            output = store_legacy(core, project_id, score["song"]["title"], budget)
        else:
            output = package_score(core, package.LIMITS, project_id, score["song"]["title"]).original.copy_bytes()
        reopened, path = package.extract(output, dst, require, package.LIMITS)
        require(reopened == core, "failed", "READBACK", path)
        meta["report"]["projectId"] = project_id
    require(len(output) <= budget, "limit", "OUTPUT", "/")
    meta.update(source=src, target=dst, options=opts)
    meta["warnings"].append(dict(code="SCORE_ONLY", path="/"))
    if OLD in (src, dst):
        meta["warnings"].append(dict(code="DEFAULT_PERFORMANCE", path="/tracks"))
    meta["report"].update(profile=PROFILE, sourceSha256=sha256(data).hexdigest(), scorePath=path,
                          scoreSha256=sha256(core).hexdigest(), outputSha256=sha256(output).hexdigest())
    return meta, output
