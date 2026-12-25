"""Opt-in timed X-SAMPA input for the offline IPA host. No score write-back."""
from hashlib import sha256
import json
import math

from candidates import X_TO_IPA
from ostf_sdk import validate_core_vocal_references

# One symbol per event. This table is independent of singer availability.
TABLE = X_TO_IPA


def prepare(source):
    """Return (render bytes or None, audit). Leave IPA and lyric candidates intact."""
    if len(source) > 1048576:
        raise ValueError("score too large")
    validate_core_vocal_references(source, 1048576)
    score = json.loads(source)
    changes, errors = [], []
    audit = dict(format="timed-xsampa/1", sourceSha256=sha256(source).hexdigest(),
                 conversions=changes, diagnostics=errors)
    for track in score["tracks"]:
        for clip in track["clips"]:
            for perf in clip.get("vocalPerformances", []):
                for e in perf.get("phonemeEvents", []):
                    if e["alphabet"] == "ipa" and "namespace" not in e:
                        continue
                    row = dict(trackId=track["id"], clipId=clip["id"], voiceId=perf["voiceId"],
                               performanceId=perf["id"], eventId=e["id"], unitId=e["unitId"],
                               alphabet=e["alphabet"], symbol=e["symbol"])
                    if e["alphabet"] != "xsampa" or "namespace" in e:
                        errors.append(dict(row, code="unsupported-notation"))
                    elif e["symbol"] not in TABLE:
                        errors.append(dict(row, code="unmapped-token"))
                    else:
                        ipa = TABLE[e["symbol"]]
                        changes.append(dict(row, ipa=ipa))
                        e.update(alphabet="ipa", symbol=ipa)
    if errors:
        changes.clear()
        return None, audit
    data = (json.dumps(score, ensure_ascii=False, allow_nan=False, separators=(",", ":")).encode()
            if changes else source)
    validate_core_vocal_references(data, 1048576)
    audit["renderSourceSha256"] = sha256(data).hexdigest()
    return data, audit


def _trace(audit, reports):
    # The host accepts one performance per voice. Event IDs are scoped by voice.
    originals = {(r["voiceId"], r["eventId"]): r for r in audit["conversions"]}
    for report in reports:
        voice = report["voiceId"]
        engine = report.get("capabilities", report)["engineId"]
        decisions = {d["eventId"]: d for d in report.get("ipaDecisions", [])}
        for row in report.get("unsupported", []):
            decision = decisions.get(row["eventId"], {})
            source = decision.get("source", row["symbol"])
            original = originals.get((voice, row["eventId"]), dict(alphabet="ipa", symbol=source))
            audit["diagnostics"].append(dict(
                code="unsupported-phoneme", voiceId=voice, engineId=engine,
                eventId=row["eventId"], alphabet=original["alphabet"],
                symbol=original["symbol"], ipa=row["symbol"]))
        for decision in decisions.values():
            original = originals.get((voice, decision["eventId"]))
            if "candidateRank" in decision:
                audit.setdefault("selections", []).append(dict(
                    voiceId=voice, engineId=engine, eventId=decision["eventId"],
                    unitId=decision["unitId"], language=decision["language"],
                    alphabet=original["alphabet"] if original else "ipa",
                    symbol=original["symbol"] if original else decision["source"],
                    ipa=decision["source"], firstChoice=decision["firstChoice"],
                    selected=decision["selected"], candidateRank=decision["candidateRank"],
                    requested=decision["requested"], action=decision["action"],
                    startFrame=decision["startFrame"], endFrame=decision["endFrame"]))
            if decision["action"] != "approximation":
                continue
            audit.setdefault("approximations", []).append(dict(
                voiceId=voice, engineId=engine, eventId=decision["eventId"],
                language=decision["language"], unitId=decision["unitId"],
                alphabet=original["alphabet"] if original else "ipa",
                symbol=original["symbol"] if original else decision["source"],
                ipa=decision.get("selected", decision["source"]), requested=decision["requested"],
                startFrame=decision["startFrame"], endFrame=decision["endFrame"]))


def _phone_pitch(note, phone):
    """Intersect score targets with one phone, without extending the note gate."""
    result = []
    for segment in note["segments"]:
        origin = segment["startFrame"]
        left = max(origin, phone["startFrame"])
        right = min(segment["endFrame"], phone["endFrame"])
        if left >= right:
            continue
        first = segment["firstCents"]
        span = segment["endFrame"] - origin - 1
        slope = (segment["lastCents"] - first) / span if span else 0.
        result.append(dict(startFrame=left, endFrame=right,
                           firstCents=first + slope*(left-origin),
                           lastCents=first + slope*(right-1-origin)))
    return result


def _link_plan(source, reports, audit):
    """Keep authored identity separate from the host's resolved note and requested phone."""
    score = json.loads(source)
    units = {u["id"]: u for u in score["lyrics"]["units"]}
    events = {(perf["voiceId"], e["id"]): e for t in score["tracks"] for clip in t["clips"]
              for perf in clip.get("vocalPerformances", []) for e in perf.get("phonemeEvents", [])}
    links = {}
    used = {}
    for report in reports:
        voice = report["voiceId"]
        links[voice] = rows = []
        notes = {n["id"]: n for n in report["pitchPlan"]["notes"]}
        replacements = {}
        for timing in report.get("timingChanges", []):
            # A partition can change the number of phones. Keep the entire
            # source span, never infer individual origins from array positions.
            audit.setdefault("timingChanges", {}).setdefault(voice, []).append(timing)
            for i, event_id in enumerate(timing["eventIds"]):
                replacements[event_id] = (timing, i)
        for phone in report["pitchPlan"]["phonemes"]:
            note = notes[phone["noteId"]]
            event_id = phone["eventId"]
            if event_id in replacements:
                timing, i = replacements[event_id]
                unit = units[timing["unitId"]]
                origin = dict(sourceEventIds=timing["sourceEventIds"],
                              symbolIndex=timing["symbolIndices"][i] if "symbolIndices" in timing else i,
                              sourceNoteId=None, alphabet=None, symbol=None)
            else:
                original = events[voice, event_id]
                unit = units[original["unitId"]]
                origin = dict(sourceNoteId=original.get("noteId"), alphabet=original["alphabet"],
                              symbol=original["symbol"])
            used[unit["id"]] = unit
            rows.append(dict(eventId=event_id, unitId=unit["id"], **origin,
                             resolvedNoteId=phone["noteId"],
                             noteOffsetFrames=phone["startFrame"]-note["startFrame"],
                             scorePitchSegments=_phone_pitch(note, phone),
                             requestedIPA=phone["symbol"], startFrame=phone["startFrame"],
                             endFrame=phone["endFrame"]))
        pitch = audit.get("pitchEdit")
        for edit in pitch.get("points", [pitch]) if pitch else ():
            if voice != edit["voiceId"]:
                continue
            # The first assigned event may precede the edited point. Neither
            # timestamp is a claim about the first changed audio sample.
            curve, = (c for c in report["pitchPlan"]["pitchCurves"]
                      if c["targetNoteId"] == edit["noteId"] and c["id"] == edit["curveId"])
            point, = (p for p in curve["points"] if p["at"] == edit["at"] and not p.get("derived"))
            edit.update(pointFrame=point["frame"],
                        firstPhoneFrame=min((r["startFrame"] for r in rows
                                             if r["resolvedNoteId"] == edit["noteId"]),default=None))
    audit.update(eventLinks=links, lyricUnits=list(used.values()))


def _saved_choice(source, data, selection, audit):
    """Recheck a proposed variant before binding it to one timed voice."""
    from candidates import fingerprint, recall

    if isinstance(selection, dict) and set(selection) == {"before", "journal", "selections"}:
        return _saved_batch(source, data, selection, audit)
    if (not isinstance(selection, dict) or set(selection) != {"before", "origin", "voiceId"}
            or not isinstance(selection["before"], bytes) or len(selection["before"]) > 1048576
            or not isinstance(selection["voiceId"], str) or not selection["voiceId"]):
        raise ValueError("invalid saved pronunciation")
    validate_core_vocal_references(selection["before"], 1048576)
    current = json.loads(source)
    origin, voice = selection["origin"], selection["voiceId"]
    choice, issues = recall(json.loads(selection["before"]), current, origin,
                            sorted(set(TABLE) | set(TABLE.values())))
    if issues:
        raise ValueError("saved pronunciation: " + issues[0]["code"])
    if fingerprint(current) != origin["resultObjectSha256"]:
        raise ValueError("stale saved pronunciation")
    alias, row, detail = _choice_row(json.loads(data), voice, choice)
    audit["savedPronunciation"] = dict(detail, origin=origin)
    return {(voice, row["unitId"]): alias} if alias else {}, {voice: _choice_policy([row])}


def _choice_policy(rows):
    return json.dumps(dict(format="ipa-choice/5", choices=rows), ensure_ascii=False).encode()


def _saved_batch(source, data, selection, audit):
    """Select journal indices independently per voice, before contacting any engine."""
    from batch import restore
    from candidates import fingerprint

    before, journal, picks = (selection[k] for k in ("before", "journal", "selections"))
    if (not isinstance(before, bytes) or len(before) > 1048576 or not isinstance(picks, dict)
            or not picks or any(not isinstance(v, str) or not v for v in picks)):
        raise ValueError("invalid saved pronunciation batch")
    validate_core_vocal_references(before, 1048576)
    base, projected = json.loads(before), json.loads(data)
    current_hash = fingerprint(json.loads(source))
    aliases, policies, entries = {}, {}, []
    inventory = sorted(set(TABLE) | set(TABLE.values()))
    for voice in sorted(picks):
        rebuilt, choices, issues = restore(base, journal, picks[voice], inventory)
        if issues:
            raise ValueError("saved pronunciation: " + issues[0]["code"])
        if fingerprint(rebuilt) != current_hash:
            raise ValueError("stale saved pronunciation batch")
        rows = []
        for index, choice in zip(picks[voice], choices, strict=True):
            alias, row, detail = _choice_row(projected, voice, choice)
            if alias:
                aliases[voice, choice["unitId"]] = alias
            rows.append(row)
            edit = journal["data"]["edits"][index]
            entries.append(dict(detail, unitId=choice["unitId"], language=choice["language"],
                                index=index, origin="manual" if "manual" in edit else "fixture-dictionary/1"))
        policies[voice] = _choice_policy(rows)
    audit["savedPronunciations"] = dict(journalSha256=journal["sha256"], entries=entries)
    return aliases, policies


def _choice_row(projected, voice, choice):
    from candidates import locate
    from ostf_sdk._offline_singing import _HOLD_VOWELS

    uid, language = choice["unitId"], choice["language"]
    groups = [[e for e in perf["phonemeEvents"] if e["unitId"] == uid]
              for track in projected["tracks"] for clip in track["clips"]
              for perf in clip.get("vocalPerformances", []) if perf["voiceId"] == voice]
    if len(groups) != 1 or not groups[0]:
        raise ValueError("missing or ambiguous pronunciation voice")
    events = sorted(groups[0], key=lambda e: e["start"])
    source_symbols = [e["symbol"] for e in events]
    symbols = choice["symbols"]
    if choice["alphabet"] == "xsampa":
        if any(s not in TABLE for s in symbols):
            raise ValueError("unmapped saved X-SAMPA token")
        symbols = [TABLE[s] for s in symbols]
    if (len(symbols) != len(events) or any(a != b and not (a in _HOLD_VOWELS and b in _HOLD_VOWELS)
                                         for a, b in zip(source_symbols, symbols))):
        raise ValueError("saved pronunciation needs new timing")
    if source_symbols == symbols:
        raise ValueError("unchanged saved pronunciation")
    variants = locate(projected, uid)["phonetics"]
    matches = [v for v in variants if v["alphabet"] == "ipa" and "namespace" not in v
               and v.get("language") == language and v["symbols"] == symbols]
    if len(matches) > 1:
        raise ValueError("ambiguous saved IPA candidate")
    alias = None if matches else dict(alphabet="ipa", language=language, symbols=symbols)
    row = dict(voiceId=voice, unitId=uid, language=language, eventIds=[e["id"] for e in events],
               sourceSymbols=source_symbols, candidates=[symbols])
    detail = dict(voiceId=voice, alphabet=choice["alphabet"], symbols=choice["symbols"],
                  ipa=symbols, eventIds=row["eventIds"])
    return alias, row, detail


def _pitch_target(score, edit):
    ids = ("clipId", "voiceId", "noteId", "curveId")
    if (not isinstance(edit, dict) or set(edit) != {"at", "expectedCents", "cents", *ids}
            or type(edit["at"]) is not int or edit["at"] < 0
            or any(not isinstance(edit[k], str) or not edit[k] for k in ids)):
        raise ValueError("invalid pitch edit")
    for value in (edit["expectedCents"],edit["cents"]):
        if type(value) not in (float,int) or not -2400 <= value <= 2400 or not math.isfinite(value):
            raise ValueError("invalid pitch cents")
    matches = [(clip, curve, ("tracks", ti, "clips", ci, "vocalPerformances", pi, "pitchCurves", ri, "points"))
               for ti, track in enumerate(score["tracks"]) for ci, clip in enumerate(track["clips"])
               if clip["id"] == edit["clipId"]
               for pi, perf in enumerate(clip.get("vocalPerformances", [])) if perf["voiceId"] == edit["voiceId"]
               for ri, curve in enumerate(perf.get("pitchCurves", [])) if curve["targetNoteId"] == edit["noteId"]]
    if len(matches) != 1:
        raise ValueError("missing or ambiguous pitch curve")
    clip, curve, path = matches[0]
    if curve.get("id") != edit["curveId"] or curve["unit"] != "cents":
        raise ValueError("pitch curve mismatch")
    notes = [n for n in clip["notes"] if n["id"] == edit["noteId"]]
    if len(notes) != 1 or not 0 <= edit["at"]-notes[0]["start"] <= notes[0]["duration"]:
        raise ValueError("pitch point outside target note")
    points = [(i, p) for i, p in enumerate(curve["points"]) if p["at"] == edit["at"]]
    if len(points) != 1 or points[0][1]["value"] != edit["expectedCents"]:
        raise ValueError("missing or stale authored pitch point")
    if edit["cents"] == edit["expectedCents"]:
        raise ValueError("unchanged pitch point")
    index, point = points[0]
    detail = dict(edit, songTick=clip["start"]+edit["at"], interpolation=curve["interpolation"])
    return path, index, point, detail


def _edit_pitch(data, edit, audit, *, replacements=None):
    """Validate all points against one snapshot before changing any value."""
    if not isinstance(edit, dict) or type(edit.get("version")) is not int or edit["version"] not in (1, 2):
        raise ValueError("invalid pitch edit")
    if edit.get("sourceSha256") != audit["sourceSha256"]:
        raise ValueError("stale pitch source")
    if edit["version"] == 1:
        rows = [{k: v for k, v in edit.items() if k not in ("version", "sourceSha256")}]
    else:
        rows = edit.get("points")
        if set(edit) != {"version", "sourceSha256", "points"} or not isinstance(rows, list) or not 1 <= len(rows) <= 64:
            raise ValueError("expected 1 to 64 pitch points")
    score = json.loads(data)
    targets = [_pitch_target(score, row) for row in rows]
    if len({(path, i) for path, i, _, _ in targets}) != len(rows):
        raise ValueError("duplicate pitch point")
    for _, _, point, detail in targets:
        point["value"] = detail["cents"]
    result = json.dumps(score,ensure_ascii=False,allow_nan=False).encode()
    validate_core_vocal_references(result,1048576)
    if replacements is not None:
        for path, index, _, detail in targets:
            replacements.setdefault(path, {})[index] = detail["cents"]
    details = [item[3] for item in targets]
    receipt = (dict(edit, **details[0]) if edit["version"] == 1 else dict(edit, points=details))
    audit.update(pitchEdit=receipt,
                 beforePitchSha256=sha256(data).hexdigest(),
                 renderSourceSha256=sha256(result).hexdigest())
    return result


def render(source, dest, default, routes=None, *, reuse=None, inspect_only=False, ipa_map=None,
           voice_choices=None, boundaries=None, start_frame=None, pitch_plan=False, pitch_edit=None,
           singer_bindings=None, language_policies=None, apply_ipa=None, ipa_choices=None,
           review=False, reviewed_sha256=None, saved_pronunciation=None,
           frame_moves=None, tolerance_frames=0, voice_ends=False, _capture=None, _stored_caps=None):
    """Use trusted host commands. Return (reports or None, audit) before any write on mapping failure."""
    if type(voice_ends) is not bool:
        raise ValueError("expected voice_ends boolean")
    if type(review) is not bool or (review and not inspect_only):
        raise ValueError("review requires inspect_only")
    if reviewed_sha256 is not None and (inspect_only or not isinstance(reviewed_sha256, str)
            or len(reviewed_sha256) != 64 or any(c not in "0123456789abcdef" for c in reviewed_sha256)):
        raise ValueError("invalid reviewed render digest")
    if (review or reviewed_sha256 is not None) and not singer_bindings:
        raise ValueError("render review requires singer bindings")
    data, audit = prepare(source)
    if data is None:
        return None, audit
    # A DAW may reserve pre-roll before the first edit. Keep that same origin
    # when later adjustments carry an explicit startFrame of their own.
    alias = None
    if saved_pronunciation is not None:
        if any(x is not None for x in (voice_choices, ipa_choices, apply_ipa, ipa_map)):
            raise ValueError("conflicting saved pronunciation policies")
        alias, voice_choices = _saved_choice(source, data, saved_pronunciation, audit)
    origin = start_frame
    if origin is not None and (type(origin) is not int or origin < 0):
        raise ValueError("expected nonnegative integer start_frame")
    if frame_moves is not None:
        from boundaries import frame_boundaries
        if boundaries is not None:
            raise ValueError("choose frame or tick boundaries")
        boundaries, offsets = frame_boundaries(source, frame_moves, tolerance_frames=tolerance_frames)
        audit["frameEdits"] = dict(rateHz=48000, toleranceFrames=tolerance_frames, moves=offsets)
    elif type(tolerance_frames) is not int or tolerance_frames != 0:
        raise ValueError("frame tolerance requires frame moves")
    if boundaries is not None:
        from boundaries import adjust_boundaries
        # Bind the host edit to the actual input, even when several spellings
        # project to identical IPA bytes. Only rebind the local working copy.
        if not isinstance(boundaries, dict) or boundaries.get("sourceSha256") != audit["sourceSha256"]:
            raise ValueError("stale boundary source")
        projected = dict(boundaries, sourceSha256=audit["renderSourceSha256"])
        if origin is not None and projected.get("startFrame", origin) != origin:
            raise ValueError("boundary and host PCM origins differ")
        data, moves = adjust_boundaries(data, projected)
        origin = projected.get("startFrame", origin)
        audit.update(boundaryVersion=projected["version"], boundaryMoves=moves,
                     projectedSha256=audit["renderSourceSha256"],
                     renderSourceSha256=sha256(data).hexdigest())
    if pitch_edit is not None:
        data = _edit_pitch(data,pitch_edit,audit)
        pitch_plan = True
    from negotiate import run, UnsupportedPhonemes, SingerLanguageError, _SelectionError
    if ipa_map is not None:
        audit["mapSha256"] = sha256(ipa_map).hexdigest()
    if apply_ipa is not None:
        audit["selectionSha256"] = sha256(apply_ipa).hexdigest()
    if ipa_choices is not None:
        audit["sharedChoiceSha256"] = sha256(ipa_choices).hexdigest()
    if voice_choices is not None:
        audit["choiceSha256"] = {v: sha256(policy).hexdigest() for v, policy in voice_choices.items()}
    def verify_review(jobs, decisions, mix):
        # Exclude local commands and paths. Include the original notation as well
        # as the projection so equivalent IPA cannot silently replace reviewed input.
        payload = dict(version=1, notation=audit, jobs=jobs, decisions=decisions, mix=mix)
        raw = json.dumps(payload, sort_keys=True, separators=(",", ":"),
                         ensure_ascii=False, allow_nan=False).encode()
        digest = sha256(raw).hexdigest()
        if reviewed_sha256 is not None and digest != reviewed_sha256:
            raise ValueError("stale render review")
        audit["reviewSha256"] = digest
        if _capture is not None:
            _capture(jobs, decisions, mix)

    try:
        reports = run(data, dest, default, routes, strict=True, inspect_only=inspect_only,
                      reuse=reuse, mix=True, voice_ends=voice_ends, ipa_map=ipa_map, voice_choices=voice_choices,
                      ipa_choices=ipa_choices,
                      start_frame=origin, pitch_plan=pitch_plan, singer_bindings=singer_bindings,
                      language_policies=language_policies, apply_ipa=apply_ipa,
                      _selection_source_sha256=audit["sourceSha256"],
                      _choice_alias=alias, _stored_caps=_stored_caps,
                      _before_render=verify_review if review or reviewed_sha256 is not None else None)
    except _SelectionError as exc:
        exc.notation = audit
        if "recovery" in exc.report:
            exc.report["recovery"]["notationSourceSha256"] = audit["sourceSha256"]
        raise
    except SingerLanguageError as exc:
        if pitch_plan:
            _link_plan(source, exc.voices, audit)
        originals = {(r["voiceId"], r["eventId"]): r for r in audit["conversions"]}
        for issue in exc.issues:
            original = originals.get((issue["voiceId"], issue["eventId"]))
            audit["diagnostics"].append(dict(
                issue, inputAlphabet=original["alphabet"] if original else (issue["alphabet"] if issue["source"] is not None else None),
                inputSymbol=original["symbol"] if original else issue["source"]))
        exc.notation = audit
        raise
    except UnsupportedPhonemes as exc:
        _trace(audit, exc.report["voices"])
        if singer_bindings is not None:
            audit["singerBindings"] = {r["voiceId"]:r["singerBinding"] for r in exc.report["voices"]}
        if pitch_plan:
            _link_plan(source, exc.report["voices"], audit)
        exc.notation = audit
        raise
    _trace(audit, reports)
    if singer_bindings is not None:
        audit["singerBindings"] = {r["voiceId"]:r["singerBinding"] for r in reports}
    if pitch_plan:
        _link_plan(source, reports, audit)
    if origin is not None:
        audit["outputByVoice"] = {r["voiceId"]: r["outputPcm"] for r in reports}
    if not inspect_only:
        (dest / "notation.json").write_text(json.dumps(audit, ensure_ascii=False, indent=2), "utf8")
    return reports, audit


def _saved_events(audit):
    """Index a selected token by voice and event, including single edits."""
    rows = audit.get("savedPronunciations", {}).get("entries", [])
    if "savedPronunciation" in audit:
        rows = [audit["savedPronunciation"]]
    result = {}
    for row in rows:
        origin = row["origin"]
        for event, symbol in zip(row["eventIds"], row["symbols"], strict=True):
            result[row["voiceId"], event] = dict(
                alphabet=row["alphabet"], symbol=symbol, index=row.get("index"),
                origin=origin["origin"] if isinstance(origin, dict) else origin)
    return result


def _region_events(plans, jobs, audit, start, end):
    """Clip target pitch and phone spans to returned PCM, retaining authored gates."""
    from ostf_sdk._singing_mapping import _map_phones

    saved = _saved_events(audit)
    result = {}
    for plan, job in zip(plans, jobs, strict=True):
        voice = plan["voiceId"]
        notes = {n["id"]: n for n in plan["pitchPlan"]["notes"]}
        decisions = plan.get("ipaDecisions")
        if decisions is None:
            # Reuse the SDK's unambiguous language lookup without substitution.
            _, decisions = _map_phones(job, job["capabilities"], {})
        choices = {r["eventId"]: r for r in decisions}
        result[voice] = rows = []
        for link in audit["eventLinks"][voice]:
            left, right = max(start, link["startFrame"]), min(end, link["endFrame"])
            if left >= right:
                continue
            event = link["eventId"]
            note = notes[link["resolvedNoteId"]]
            segments = _phone_pitch(note, dict(startFrame=left, endFrame=right))
            rows.append(dict(link, offsetFrames=left-start, frameCount=right-left,
                             noteMidi=note["midi"], noteEndFrame=note["endFrame"],
                             curveId=note.get("curveId"),
                             language=choices.get(event, {}).get("language"),
                             savedToken=saved.get((voice, event)), scorePitchSegments=segments))
    return result


class RegionCache:
    """One render per host session. Use serially and only with trusted offline engines."""

    def __init__(self, folder=None):
        from reuse import previous_by_voice, receipt
        prior = previous_by_voice(folder) if folder is not None else {}
        self._entries = {voice: (item, receipt(*item)) for voice, item in prior.items()}

    def _read(self):
        from copy import deepcopy
        from reuse import receipt
        prior = {}
        for voice, (item, digest) in self._entries.items():
            if item[0]["voice"]["id"] != voice or receipt(*item) != digest:
                raise ValueError("stale region cache")
            prior[voice] = deepcopy(item)
        return prior

    def _read_for_jobs(self, jobs):
        return self._read()

    def _commit(self, results):
        from copy import deepcopy
        entries = {}
        for job, report, audio in results:
            item = (deepcopy(job), bytes(audio), deepcopy(report.get("checkpoints")))
            entries[job["voice"]["id"]] = item, report["renderSha256"]
        self._entries = entries


def _region_gaps(job, audio, start, end):
    """Report only internal phone gaps. Measure actual mono s16le, excluding padding."""
    import struct

    origin = job["pcm"]["startFrame"]
    rows = []
    phones = job["phonemes"]
    for left, right in zip(phones, phones[1:]):
        release, onset = left["endFrame"], right["startFrame"]
        lo, hi = max(start, release), min(end, onset)
        if lo >= hi:
            continue
        block = memoryview(audio)[2*(lo-origin):2*(hi-origin)]
        if lo < origin or len(block) != 2*(hi-lo):
            raise ValueError("gap outside rendered PCM")
        peak = count = 0
        for sample, in struct.iter_unpack("<h", block):
            if sample:
                count += 1
                peak = max(peak,abs(sample))
        rows.append(dict(leftEventId=left["id"],rightEventId=right["id"],
                         startFrame=release,endFrame=onset,offsetFrames=lo-start,
                         frameCount=hi-lo,nonzeroFrames=count,peakAbsS16=peak))
    return rows


def render_score_region(source, default, start, end, *, singer_bindings, routes=None,
                        language_policies=None, saved_pronunciation=None, start_frame=None,
                        voice_ends=False, reviewed_sha256=None, event_plan=False, pitch_edit=None,
                        cache=None, boundaries=None, frame_moves=None, tolerance_frames=0,
                        gap_plan=False):
    """Offline bounce from OSTF bytes. Return (region or None, notation audit).

    The host supplies trusted commands and singer identities. Absolute frame
    coordinates are half-open. No prior receipts or output files are required.
    Timing and pitch edits use the same source-bound requests as render(), before slicing.
    """
    import negotiate
    from reuse import render as bounce

    if type(start) is not int or type(end) is not int or start < 0 or end <= start:
        raise ValueError("invalid frame interval")
    if type(voice_ends) is not bool or not singer_bindings:
        raise ValueError("expected voice_ends boolean and pinned singers")
    default = tuple(default)
    routes = {voice: tuple(command) for voice, command in (routes or {}).items()}
    captured = []

    def collect(jobs, decisions, mix):
        shape = mix["pcm"]
        origin = shape["startFrame"]
        if start < origin or end > origin + shape["frameCount"]:
            raise ValueError("outside mix extent")
        captured.append((jobs, mix))

    if cache is not None and not isinstance(cache, RegionCache):
        raise ValueError("expected RegionCache")
    if type(gap_plan) is not bool:
        raise ValueError("expected gap_plan boolean")
    if type(event_plan) is not bool:
        raise ValueError("expected event_plan boolean")
    try:
        plans, audit = render(source, None, default, routes, inspect_only=True, review=True,
                              singer_bindings=singer_bindings, language_policies=language_policies,
                              saved_pronunciation=saved_pronunciation, start_frame=start_frame,
                              _capture=collect, voice_ends=voice_ends, pitch_plan=event_plan,
                              pitch_edit=pitch_edit, boundaries=boundaries,
                              frame_moves=frame_moves, tolerance_frames=tolerance_frames)
    except (negotiate.SingerLanguageError, negotiate.UnsupportedPhonemes) as exc:
        if event_plan:
            saved = _saved_events(exc.notation)
            for issue in exc.notation["diagnostics"]:
                key = issue.get("voiceId"), issue.get("eventId")
                if key in saved:
                    issue["savedToken"] = saved[key]
        raise
    if plans is None:
        return None, audit
    if reviewed_sha256 is not None and reviewed_sha256 != audit["reviewSha256"]:
        raise ValueError("stale render review")
    (jobs, mix), = captured
    links = _region_events(plans, jobs, audit, start, end) if event_plan else None
    shape = mix["pcm"]
    origin = shape["startFrame"]
    left, right = 2*(start-origin), 2*(end-origin)
    prior = cache._read_for_jobs(jobs) if cache is not None else {}
    results = [bounce(routes.get(job["voice"]["id"], default), job,
                      prior.get(job["voice"]["id"]), negotiate.exchange)
               for job in jobs]
    mixed = negotiate._mix_pcm(mix, results)
    stems = {}
    for job, report, audio in results:
        part = audio[left:right]
        stems[report["voiceId"]] = dict(requestId=job["requestId"], renderStartFrame=origin,
            paddingFrames=end-start-len(part)//2, audio=part.ljust(right-left, b"\0"))
        if gap_plan:
            stems[report["voiceId"]]["gaps"] = _region_gaps(job, audio, start, end)
        if links is not None:
            stems[report["voiceId"]]["events"] = links[report["voiceId"]]
    if cache is not None:
        # Publish the full take only after all stems, event links and the mix succeeded.
        audit["regionReuse"] = {
            report["voiceId"]: {k: report[k] for k in
                ("mode", "resumedAt", "verifiedOverlapFrames", "replacedFrames") if k in report}
            for _, report, _ in results}
        cache._commit(results)
    return dict(pcm=dict(shape, startFrame=start, frameCount=end-start),
                stems=stems, mix=bytes(mixed[left:right])), audit
