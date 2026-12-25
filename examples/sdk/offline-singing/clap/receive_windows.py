"""Control-thread receiver for ordered, published CLAP stems from a trusted host."""
from bisect import bisect_right
from copy import deepcopy
from hashlib import sha256
import json
import math
import re
from pathlib import Path
import struct
import sys
from threading import Lock

from receive_transition import integer, parse, pinned, read, require


def check_ranges(ranges, intervals):
    require(1 <= len(ranges) <= 64 and 1 <= len(intervals) <= 64, "invalid batch size")
    ticket = index = previous = 0
    rate = ranges[0]["rateHz"]
    require(type(rate) is int and rate in (44100, 48000, 96000), "unsupported rate")
    for span in ranges:
        cursor = integer(span["startFrame"], previous, 2147483647 * rate)
        end = cursor + integer(span["frameCount"], 1, 60 * rate)
        require(span["rateHz"] == rate and end <= 2147483647 * rate, "invalid host span")
        while cursor < end:
            require(index < len(intervals), "missing fragment")
            fragment = intervals[index]
            ticket = integer(fragment["ticket"], ticket + 1, 2**53 - 1)
            host = fragment["transport"]
            require(host["rateHz"] == rate and host["startFrame"] == cursor, "host discontinuity")
            first = cursor * 48000 // rate
            cursor += integer(host["frameCount"], 1, end - cursor)
            stop = ((cursor - 1) * 48000 + rate - 1) // rate + 1
            require(fragment["pcm"] == dict(rateHz=48000, startFrame=first, frameCount=stop-first),
                    "source clock mismatch")
            index += 1
        previous = end
    require(index == len(intervals), "extra fragment")


def receive(expected_path, expected_sha256, directory):
    """Return one ordered {voiceId: bytes} mapping per independently pinned host range."""
    return _receive(pinned(expected_path, expected_sha256), directory)


def receive_selected(expected_path, expected_sha256, directory, *, voice_ids,
                     publication_id=None, requested_ranges=None):
    """Read selected mono f32le stems and absolute host spans without a base take.

    Validate the whole manifest and selected PCM before returning any ranges.
    A selective delivery must match exactly. Full exports allow a subset.
    """
    _, parts = _selected_parts(expected_path, expected_sha256, directory, voice_ids,
                               publication_id=publication_id, requested_ranges=requested_ranges)
    return parts


def receive_tracks(expected_path, expected_sha256, directory, *, voice_ids,
                   rate_hz, start_frame, frame_count, publication_id=None, requested_ranges=None):
    """Build one mono f32le buffer per requested track in host order, filling gaps with zeros."""
    require(type(rate_hz) is int and rate_hz in (44100, 48000, 96000), "unsupported target rate")
    integer(start_frame, 0, 2147483647 * rate_hz)
    integer(frame_count, 1, 60 * rate_hz)
    end = start_frame + frame_count
    require(end <= 2147483647 * rate_hz, "target outside timeline")
    ids, parts = _selected_parts(expected_path, expected_sha256, directory, voice_ids,
                                 bounds=(rate_hz, start_frame, end), publication_id=publication_id,
                                 requested_ranges=requested_ranges)
    stems = {}
    for key in ids:
        track = bytearray(4 * frame_count)
        for part in parts:
            offset = 4 * (part["startFrame"] - start_frame)
            track[offset:offset + 4 * part["frameCount"]] = part["stems"][key]
        stems[key] = bytes(track)
    return dict(rateHz=rate_hz, startFrame=start_frame, frameCount=frame_count,
                format="f32le", stems=stems)


class TrackBlocks:
    """Offline, position-independent reads of a receive_tracks result."""

    def __init__(self, tracks):
        rate, start, count = tracks["rateHz"], tracks["startFrame"], tracks["frameCount"]
        require(type(rate) is int and rate in (44100, 48000, 96000), "unsupported track rate")
        integer(start, 0, 2147483647 * rate)
        integer(count, 1, 60 * rate)
        require(start + count <= 2147483647 * rate and tracks["format"] == "f32le",
                "invalid track format or extent")
        stems = tracks["stems"]
        require(type(stems) is dict and 1 <= len(stems) <= 3, "invalid track count")
        self._seams = ()
        self._review_limit = None
        self._held = False
        self._sources = {}
        for key, pcm in stems.items():
            require(type(key) is str and key and type(pcm) is bytes and len(pcm) == count * 4,
                    "invalid prepared stem")
            self._sources[key] = memoryview(pcm)
        self._rate, self._start, self._end = rate, start, start + count

    def read_into(self, outputs, *, rate_hz, start_frame, frame_count):
        """Fill the requested prefix of distinct host bytearrays. Return overlap in frames."""
        destinations = self._buffers(outputs, rate_hz, frame_count)
        integer(start_frame, 0, 2147483647 * rate_hz - frame_count)
        return self._copy(destinations, 0, start_frame, frame_count)

    def read_loop_into(self, outputs, *, rate_hz, start_frame, frame_count, loop_start, loop_end):
        """Play up to loop_end, repeat [loop_start, loop_end), return the next host frame."""
        return self._loop(outputs, rate_hz, start_frame, frame_count, loop_start, loop_end, self)

    def _loop(self, outputs, rate_hz, start_frame, frame_count, loop_start, loop_end, following):
        destinations = self._buffers(outputs, rate_hz, frame_count)
        limit = 2147483647 * rate_hz
        integer(loop_start, 0, limit - 1)
        integer(loop_end, loop_start + 1, limit)
        integer(start_frame, 0, loop_end)
        # A lead-in before loop_start plays once. Never copy the exclusive end.
        initial = min(frame_count, loop_end - start_frame)
        if initial:
            self._copy(destinations, 0, start_frame, initial)
        if start_frame + initial < loop_end:
            return start_frame + initial
        remaining = frame_count - initial
        period = loop_end - loop_start
        if remaining:
            ordered = tuple(outputs[key] for key in following._sources)
            following._copy(ordered, 4 * initial, loop_start, min(remaining, period))
        # Repeat already aligned bytes rather than iterating once per wrap.
        if remaining > period:
            repeats, tail = divmod(remaining - period, period)
            begin, stop = 4 * initial, 4 * (initial + period)
            for buf in destinations:
                cycle = buf[begin:stop]
                buf[stop:4 * frame_count] = cycle * repeats + cycle[:4 * tail]
        return loop_start + remaining % period

    def _buffers(self, outputs, rate_hz, frame_count):
        require(type(rate_hz) is int and rate_hz == self._rate, "block rate mismatch")
        integer(frame_count, 1, 60 * rate_hz)
        require(type(outputs) is dict and outputs.keys() == self._sources.keys(),
                "block voice mismatch")
        size = 4 * frame_count
        destinations = tuple(outputs[key] for key in self._sources)
        require(all(type(buf) is bytearray and len(buf) >= size for buf in destinations)
                and len({id(buf) for buf in destinations}) == len(destinations),
                "invalid or shared block buffer")
        return destinations

    def _copy(self, destinations, pos, start_frame, frame_count):
        end = start_frame + frame_count
        size = 4 * frame_count
        first = max(self._start, start_frame)
        overlap = max(0, min(self._end, end) - first)
        offset = 4 * (first - self._start)
        left = 4 * (first - start_frame) if overlap else 0
        right = left + 4 * overlap
        prefix, suffix = bytes(left), bytes(size - right)
        for source, buf in zip(self._sources.values(), destinations, strict=True):
            buf[pos:pos+left] = prefix
            buf[pos+left:pos+right] = source[offset:offset + 4 * overlap]
            buf[pos+right:pos+size] = suffix
        return overlap


def _check_publication_id(value, scope):
    if value is not None:
        require(type(value) is str and re.fullmatch(
            r"[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}", value),
            f"invalid {scope} publication ID")


def _measure_seams(active, candidate, parts, publications):
    # Use the original job boundaries even when a group fade joined them.
    ends = {}
    for job, part in zip(publications, parts, strict=True):
        for key, offset, data, _ in part:
            ends[key, offset + len(data)] = job
    rows = []
    for job, part in zip(publications, parts, strict=True):
        for key, offset, _, _ in part:
            prior = ends.get((key, offset))
            if prior is None or prior == job:
                continue
            steps = []
            for take in (active, candidate):
                a, b = struct.unpack_from("<ff", take._sources[key], offset - 4)
                steps.append(abs(b-a) if math.isfinite(a) and math.isfinite(b) else None)
            rows.append((key, active._start + offset//4, prior, job, *steps))
    return tuple(sorted(rows))


def _check_limit(value):
    require(type(value) in (int, float) and 0 <= value <= sys.float_info.max,
            "invalid seam threshold")


def _seam_warning(before, after, limit):
    if before is None or after is None:
        return "nonfinite-sample"
    return "step-increase" if after - before > limit else None


def _review_policy(jobs, ids, frame, policy, digest, edges):
    """Keep authored and selected identities separate, even for a many-to-one choice."""
    from ostf_sdk._singing_mapping import _choices, _selected_events

    require(type(policy) is bytes and len(policy) <= 65536 and type(digest) is str
            and sha256(policy).hexdigest() == digest, "stale review IPA choices")
    try:
        choices = _choices(jobs, policy)
    except (KeyError, IndexError, TypeError, AttributeError) as exc:
        raise ValueError("malformed review IPA choices") from exc
    changes = []
    for job in jobs:
        voice = job["voice"]["id"]
        if voice not in ids:
            continue
        for event, choice in _selected_events(job, choices):
            key = (voice, "selectedPhoneme", event["id"])
            start, end = frame(event["start_tick"]), frame(event["end_tick"])
            require(start < end, "selected phoneme collapses at review rate")
            require(key not in edges, "ambiguous selected phoneme")
            edges[key] = (start, end)
            if choice and choice.replacement and event is choice.replacement[0]:
                audit = choice.audit
                # The engine audit uses 48 kHz. Recompute both timelines from ticks.
                changes.append(dict(audit, voiceId=voice,
                                    sourceFrames=[frame(t) for t in audit["sourceTicks"]],
                                    frames=[frame(t) for t in audit["ticks"]]))
    return dict(ipaChoicesSha256=digest, timingChanges=changes), choices


def _issue_origins(request, choices, edges):
    """Link identical IDs directly. Repartitioned phones only have temporal overlaps."""
    from ostf_sdk._singing_mapping import _selected_events

    voice = request["voice"]["id"]
    units = {u["id"]: u for u in request["units"]}
    original = request["phonemes"]
    ends = [e["end_tick"] for e in original]
    result = {}
    for event, choice in _selected_events(request, choices):
        unit = units[event["unit_id"]]
        a, b = event["start_tick"], event["end_tick"]
        overlaps = []
        i = bisect_right(ends, a)
        while i < len(original) and original[i]["start_tick"] < b:
            src = original[i]
            require(src["unit_id"] == event["unit_id"], "review source unit mismatch")
            start, end = edges[voice, "phoneme", src["id"]]
            overlaps.append(dict(eventId=src["id"], noteId=src["resolvedNoteId"],
                                 alphabet=src["alphabet"], namespace=src.get("namespace"),
                                 symbol=src["symbol"], startTick=src["start_tick"],
                                 endTick=src["end_tick"], startFrame=start, endFrame=end))
            i += 1
        require(overlaps, "missing review source overlap")
        direct = None if choice and choice.replacement else event["id"]
        result[event["id"]] = dict(sourceEventId=direct, sourceOverlaps=overlaps,
                                   text=unit.get("text"), pronunciation=unit.get("pronunciation"),
                                   startTick=a, endTick=b)
    return result


def _selection_impact(old, job, frame, rate, blocked, receipt=None):
    """Compare requests, not PCM. Partial plans require a verified matching prior render."""
    from ostf_sdk._singing_range import _window

    changes = []
    for a, b in zip(old["phonemes"], job["phonemes"], strict=True):
        require(all(a[k] == b[k] for k in ("id","unit_id","resolvedNoteId","start_tick","end_tick")),
                "selection changed event timing or ownership")
        if a["symbol"] != b["symbol"]:
            changes.append(dict(eventId=b["id"], unitId=b["unit_id"], noteId=b["resolvedNoteId"],
                                before=a["symbol"], after=b["symbol"],
                                startFrame=frame(b["start_tick"]), endFrame=frame(b["end_tick"])))
    # Project the complete voice, including unchanged events outside a solo view.
    events = [dict(kind="note", id=n["id"], startFrame=frame(n["startTick"]),
                   endFrame=frame(n["endTick"])) for n in job["notes"]]
    events.extend(dict(kind="phoneme", id=e["id"], unitId=e["unit_id"], noteId=e["resolvedNoteId"],
                       startFrame=frame(e["start_tick"]), endFrame=frame(e["end_tick"]))
                  for e in job["phonemes"])
    shape = job["pcm"]
    report = dict(previousRequestId=old["requestId"], requestId=job["requestId"], loopEvents=events,
                  hostRateHz=rate, changedPhonemes=changes, blocked=blocked,
                  engineRateHz=shape["rateHz"], render=None, replace=None,
                  outputPcm=dict(shape, frameCount=shape["frameCount"]+job["capabilities"]["timing"]["tailFrames"]))
    from ostf_sdk._singing_checkpoints import _resume, _stateful
    from ostf_sdk._singing_transport import _wire
    if receipt is not None:
        require(_wire(receipt[0]) == _wire(old), "prior render request mismatch")
    report["priorVerified"] = receipt is not None
    if old["requestId"] == job["requestId"]:
        return dict(report, mode="unchanged")
    stateful = _stateful(job)
    if stateful:
        plan = _resume(old, job, receipt[2]) if receipt is not None else None
    else:
        plan = _window(old, job)
    if plan:
        context, left, right = plan
        report.update(mode="resume" if stateful else "window",
                      render=dict(startFrame=context["pcm"]["startFrame"],
                                              frameCount=context["pcm"]["frameCount"]),
                      replace=dict(startFrame=left, frameCount=right-left))
    else:
        # No usable partial plan. Include the entire release tail.
        length = shape["frameCount"]
        report.update(mode="full", render=dict(startFrame=shape["startFrame"], frameCount=length),
                      replace=dict(startFrame=shape["startFrame"],
                                   frameCount=length+job["capabilities"]["timing"]["tailFrames"]))
    return report


def _review_singers(jobs, ids, choices, singer_caps, singer_bindings, language_policies, edges,
                    payload, previous, frame, rate, previous_render_dir):
    """Inspect host-supplied capabilities only. Never launch an engine from a review."""
    from negotiate import _check_singer, _language_limits, _plan_voice
    from ostf_sdk._singing_preflight import _resolve_selections

    by_id = {job["voice"]["id"]: job for job in jobs}
    require(len(by_id) == len(jobs) and set(ids) <= set(by_id), "review score voice mismatch")
    compare = payload is not None or previous is not None
    scope = tuple(by_id) if compare else ids
    require(all(type(rows) is dict and set(rows) == set(scope) for rows in (singer_caps, singer_bindings)),
            "review singer voice set mismatch")
    limits = (_language_limits(language_policies, singer_bindings, set(scope))
              if language_policies is not None else None)
    reports, decisions, issues = {}, {}, {}
    requests, audits, planned = [], [], []
    inspected = {}
    for voice in scope:
        require(voice in by_id and type(singer_caps[voice]) is dict, "missing review singer capabilities")
        caps = deepcopy(singer_caps[voice])
        _check_singer(voice, singer_bindings[voice], caps)
        job, details = _plan_voice(by_id[voice], caps, choices, {}, {}, True, False, limits)
        inspected[voice] = caps, job, details
        requests.append(by_id[voice])
        audits.append(dict(phonemeIssues=details.get("phonemeIssues", [])))
        planned.append(((), job))

    # Confirm against the original full cast before projecting even a solo block.
    impact, accepted, prior = {}, {}, {}
    if previous is not None:
        prior, _ = _resolve_selections(previous, requests, {}, audits, planned)
    old_choices = {**choices, **prior}
    if payload is not None:
        overrides, accepted = _resolve_selections(payload, requests, {}, audits, planned)
        choices.update(overrides)
    render_inputs = {}
    receipts = None
    if previous_render_dir is not None:
        from reuse import previous_by_voice
        receipts = previous_by_voice(Path(previous_render_dir))
        require(receipts.keys() == by_id.keys(), "prior render voice set mismatch")
    for voice in scope:
        caps, job, details = inspected[voice]
        old = job
        if any(v == voice for v, _ in prior):
            old, _ = _plan_voice(by_id[voice], caps, old_choices, {}, {}, True, False, limits)
        if any(v == voice for v, _ in accepted):
            original = details["phonemeIssues"]
            job, details = _plan_voice(by_id[voice], caps, choices, {}, {}, True, False, limits)
            # Remaining offers must still validate against the original request ID.
            details["phonemeIssues"] = [row for row in original if (voice,row["unitId"]) not in accepted]
        candidates = details.get("ipaCandidates", [])
        unresolved = [row["unitId"] for row in candidates if row["candidateRank"] is None]
        language_issues = details.get("languageIssues", [])
        blocked = bool(unresolved or job["unsupported"] or language_issues)
        if compare:
            impact[voice] = _selection_impact(old, job, frame, rate, blocked,
                                              receipts[voice] if receipts is not None else None)
            if receipts is not None and not blocked:
                render_inputs[voice] = (job, receipts[voice])
        if voice not in ids:
            continue
        reports[voice] = dict(engineId=caps["engineId"], singerBinding=caps["singerBinding"],
                              candidates=candidates, unresolvedUnits=unresolved,
                              unsupported=job["unsupported"], languageIssues=language_issues,
                              phonemeIssues=details.get("phonemeIssues", []),
                              diagnosticRateHz=job["pcm"]["rateHz"],
                              blocked=blocked)
        # Anchor diagnostics to the selected score ticks on the host clock. Never
        # rescale the already rounded engine timestamps from the preflight report.
        unsupported = {row["eventId"] for row in job["unsupported"]}
        restricted = {row["eventId"]: row["code"] for row in language_issues}
        missing = set(unresolved)
        issues[voice] = []
        origins = _issue_origins(by_id[voice], choices, edges)
        for row in details["ipaDecisions"]:
            event_id = row["eventId"]
            codes = []
            if event_id in unsupported:
                codes.append("unsupported-phoneme")
            if event_id in restricted:
                codes.append(restricted[event_id])
            if row["unitId"] in missing:
                codes.append("no-compatible-candidate")
            if codes:
                start, end = edges[voice, "selectedPhoneme", event_id]
                issues[voice].append(dict(eventId=event_id, unitId=row["unitId"], noteId=row["noteId"],
                                          language=row["language"], alphabet=row["alphabet"],
                                          checkedSymbol=row["requested"], codes=codes,
                                          startFrame=start, endFrame=end, **origins[event_id]))
            if "candidateRank" in row:
                rank = row["candidateRank"]
                decisions[voice, row["eventId"]] = (rank, row["selected"] if rank is not None else None)
    # Neither edits to the public report nor a returned conflict report may
    # change the choices against which the next confirmation is checked.
    snapshot = deepcopy((requests, audits, planned))
    # Never expose a partial cast, including when only one voice is being reviewed.
    batch = deepcopy(render_inputs) if render_inputs.keys() == by_id.keys() else None
    return reports, decisions, issues, snapshot, list(accepted.values()), impact, batch


def inspect_saved_selection(*, score, source_sha256, ipa_choices, ipa_choices_sha256,
                            payload, payload_sha256, singer_caps, singer_bindings,
                            language_policies=None):
    """Recheck saved confirmations offline against a new full cast, independent of a held take."""
    for data, digest, limit, label in ((score, source_sha256, 1048576, "score"),
                                       (ipa_choices, ipa_choices_sha256, 65536, "IPA choices"),
                                       (payload, payload_sha256, 65536, "selection")):
        require(type(data) is bytes and len(data) <= limit and type(digest) is str
                and sha256(data).hexdigest() == digest, "stale or oversized " + label)
    require(type(singer_caps) is dict and type(singer_bindings) is dict and singer_caps
            and set(singer_caps) == set(singer_bindings)
            and all(type(c) is dict for c in singer_caps.values()), "selection singer voice set mismatch")
    return _inspect_selection(score, source_sha256, ipa_choices, ipa_choices_sha256,
                              payload, payload_sha256, singer_caps, singer_bindings, language_policies)


def _inspect_selection(score, source_sha256, ipa_choices, ipa_choices_sha256, payload, payload_sha256,
                       singer_caps, singer_bindings, language_policies):
    from negotiate import SingerLanguageError, run
    from ostf_sdk._singing_preflight import _SelectionError

    header = dict(sourceSha256=source_sha256, ipaChoicesSha256=ipa_choices_sha256,
                  payloadSha256=payload_sha256)
    try:
        # An empty default command prevents a missing inventory from launching a process.
        plans = run(score, None, (), inspect_only=True, ipa_choices=ipa_choices, apply_ipa=payload,
                    singer_bindings=deepcopy(singer_bindings), language_policies=deepcopy(language_policies),
                    _stored_caps=deepcopy(singer_caps))
    except _SelectionError as exc:
        if "conflicts" not in exc.report:
            raise
        return dict(**header, status="conflict", conflicts=exc.report["conflicts"],
                    recovery=exc.report["recovery"])
    except SingerLanguageError as exc:
        if not exc.voices:
            raise
        plans = exc.voices
    # A confirmed batch can be current while other units still prevent synthesis.
    blocked = [p["voiceId"] for p in plans if p["unsupported"] or p.get("languageIssues")
               or any(row["candidateRank"] is None for row in p.get("ipaCandidates", ()))]
    return dict(**header, status="current" if payload is not None else "no-selection",
                blockedVoices=blocked, voices=plans)


def recover_saved_selection(*, score, source_sha256, ipa_choices, ipa_choices_sha256,
                            payload, payload_sha256, singer_caps, singer_bindings,
                            replacements, retirements=(), language_policies=None):
    """Rebuild an obsolete batch only after explicit decisions for every conflicting row."""
    from ostf_sdk._singing_transport import _wire

    # Recompute the recovery from pinned inputs, never trust a UI's cached recovery rows.
    caps, pins, limits = deepcopy((singer_caps, singer_bindings, language_policies))
    prior = inspect_saved_selection(score=score, source_sha256=source_sha256, ipa_choices=ipa_choices,
                                    ipa_choices_sha256=ipa_choices_sha256, payload=payload,
                                    payload_sha256=payload_sha256, singer_caps=caps,
                                    singer_bindings=pins, language_policies=limits)
    require(prior["status"] == "conflict", "no selection conflicts to recover")
    conflicts = {(r["voiceId"], r["unitId"]): r["reason"] for r in prior["conflicts"]}
    decisions = {}
    for rows, retire in ((replacements, False), (retirements, True)):
        require(type(rows) in (list, tuple), "invalid recovery rows")
        fields = {"voiceId", "unitId", "selectionId"}
        if not retire:
            fields.add("symbols")
        for row in rows:
            require(type(row) is dict and set(row) == fields and
                    all(type(row[k]) is str and row[k] for k in ("voiceId","unitId","selectionId")),
                    "invalid recovery decision")
            key = row["voiceId"], row["unitId"]
            require(key in conflicts and key not in decisions, "unexpected or duplicate recovery decision")
            require(retire == (conflicts[key] == "no-current-issue"), "wrong recovery action")
            if not retire:
                require(type(row["symbols"]) is list and row["symbols"] and
                        all(type(s) is str and s for s in row["symbols"]), "invalid recovery symbols")
            decisions[key] = deepcopy(row)
    require(decisions.keys() == conflicts.keys(), "incomplete selection recovery")
    rebuilt, reused, retired = [], [], []
    for old in json.loads(payload)["selections"]:
        key = old["voiceId"], old["unitId"]
        if key not in decisions:
            reused.append(old)
            rebuilt.append(old)
        elif conflicts[key] == "no-current-issue":
            require(old["selectionId"] == decisions[key]["selectionId"], "stale retirement")
            retired.append(old)
        else:
            rebuilt.append(decisions[key])
    # offline-selection/1 does not permit an empty list. Inspect without overrides instead.
    data = _wire(dict(format="offline-selection/1", selections=rebuilt)) if rebuilt else None
    digest = sha256(data).hexdigest() if data is not None else None
    report = _inspect_selection(score, source_sha256, ipa_choices, ipa_choices_sha256,
                                data, digest, caps, pins, limits)
    require(report["status"] != "conflict", "stale or unavailable recovery choice")
    return dict(payload=data, report=report, reusedSelections=reused, retiredSelections=retired)


def _confirmed_selections(snapshot, selections):
    """Validate one complete offline-selection/1 batch without applying the overrides."""
    from ostf_sdk._singing_preflight import _SelectionError, _resolve_selections
    from ostf_sdk._singing_transport import _wire

    require(type(selections) is list and selections, "expected a nonempty list of confirmed selections")
    try:
        data = _wire(dict(format="offline-selection/1", selections=selections))
    except (TypeError, OverflowError) as exc:
        raise ValueError("invalid review selections") from exc
    requests, audits, planned = snapshot
    try:
        _resolve_selections(data, requests, {}, audits, planned)
    except _SelectionError as exc:
        # Only recovery reports expose references to issues and job PCM metadata.
        exc.report = deepcopy(exc.report)
        raise
    return data


def _review_offers(reports):
    """Snapshot engine preflight offers before exposing the mutable singer report."""
    result = {}
    for voice, report in reports.items():
        units = {}
        for group in report["phonemeIssues"]:
            units[group["unitId"]] = dict(
                language=group["language"], selectionId=group.get("selectionId"),
                alternatives=deepcopy(group["alternatives"]),
                noAlternativeReason=group.get("noAlternativeReason"))
        for unit in report["unresolvedUnits"]:
            units.setdefault(unit, dict(language=None, selectionId=None, alternatives=[],
                                        noAlternativeReason="no-compatible-candidate"))
        result[voice] = units
    return result


def _visible_offers(offers, issues):
    # A partial vowel or several repeated notes still select one complete lyric unit.
    return {voice: {unit: deepcopy(offers[voice][unit])
                    for unit in dict.fromkeys(row["unitId"] for row in rows)}
            for voice, rows in issues.items()}


def _issue_window(issues, start, count):
    result = {}
    for voice, events in issues.items():
        visible = []
        for event in events:
            lo = max(start, event["startFrame"])
            hi = min(start+count, event["endFrame"])
            if lo < hi:
                row = deepcopy(event)
                row.update(offset=lo-start, frameCount=hi-lo)
                for source in row["sourceOverlaps"]:
                    left = max(lo, source["startFrame"])
                    right = min(hi, source["endFrame"])
                    source.update(offset=left-start if left < right else None,
                                  frameCount=max(0, right-left))
                visible.append(row)
        result[voice] = visible
    return result


def _review_lyrics(jobs, ids, choices, edges, decisions):
    """Preserve distinct authored and selected timelines. A ranked policy still needs a singer."""
    from ostf_sdk._singing_mapping import _selected_events

    result = {}
    for job in jobs:
        voice = job["voice"]["id"]
        if voice not in ids:
            continue
        units = {unit["id"]: unit for unit in job["units"]}

        def phone(event, choice, kind):
            start, end = edges[voice, kind, event["id"]]
            symbol = event["symbol"]
            if choice:
                symbol = None if choice.candidates else choice.symbols[event["id"]]
            resolved = {}
            pending = bool(choice and choice.candidates)
            if pending and decisions is not None:
                rank, symbol = decisions[voice, event["id"]]
                resolved["candidateRank"] = rank
                pending = False
            return dict(eventId=event["id"], unitId=event["unit_id"], noteId=event["resolvedNoteId"],
                        alphabet="ipa" if choice else event["alphabet"], symbol=symbol,
                        namespace=None if choice else event.get("namespace"),
                        language=choice.language if choice else None,
                        pendingSinger=pending, startFrame=start, endFrame=end, **resolved)

        authored = [phone(e, None, "phoneme") for e in job["phonemes"]]
        selected = ([phone(e, c, "selectedPhoneme") for e,c in _selected_events(job, choices)]
                    if choices is not None else authored)
        result[voice] = (units, authored, selected)
    return result


def _lyric_window(tracks, ids, start, count):
    result = {}
    for voice in ids:
        units, authored, selected = tracks[voice]
        visible = {}

        def clip(events):
            rows = []
            for event in events:
                a, b = max(start, event["startFrame"]), min(start+count, event["endFrame"])
                if a >= b:
                    continue
                unit = event["unitId"]
                require(unit in units, "missing review lyric unit")
                if unit not in visible:
                    visible[unit] = deepcopy(units[unit])
                rows.append(dict(event, offset=a-start, frameCount=b-a))
            return rows

        original, chosen = clip(authored), clip(selected)
        result[voice] = dict(units=list(visible.values()), phonemes=original, selectedPhonemes=chosen)
    return result


def _review_symbols(changes):
    """Index only validated explicit note assignments, never infer them from proximity."""
    symbols = {}
    for row in changes:
        if "symbolIndices" not in row:
            continue
        for note, index, event in zip(row["noteIds"], row["symbolIndices"], row["eventIds"], strict=True):
            key = (row["voiceId"], row["unitId"], note, index)
            require(key not in symbols, "ambiguous review symbol")
            symbols[key] = (event, row["selectedSymbols"][index])
    return symbols


def _review_pitch(jobs, ids, frame):
    """Index the score once. No PCM-derived or engine-generated pitch is inferred."""
    tracks = {}
    for job in jobs:
        voice = job["voice"]["id"]
        if voice not in ids:
            continue
        curves = {}
        for curve in job["pitchCurves"]:
            times = tuple(frame(job["clipStartTick"] + p["at"]) for p in curve["points"])
            curves[curve["targetNoteId"]] = (curve, times)
        tracks[voice] = [(frame(n["startTick"]), frame(n["endTick"]), n,
                          curves.get(n["id"])) for n in job["notes"]]
    return tracks


def _pitch_part(note, indexed, lo, hi, start):
    result = dict(noteId=note["id"], midi=note["midi"], offset=lo-start,
                  startFrame=lo, endFrame=hi, curveId=None, interpolation="step",
                  points=[dict(frame=lo, cents=0)])
    if indexed is None:
        return result
    curve, times = indexed
    require(all(a < b for a,b in zip(times,times[1:])), "pitch points collapse at review rate")
    points = curve["points"]
    mode = curve["interpolation"]

    def sample(t):
        i = max(0, bisect_right(times,t)-1)
        cents = points[i]["value"]
        if mode == "linear" and times[i] < t and i+1 < len(times):
            cents += (points[i+1]["value"]-cents)*(t-times[i])/(times[i+1]-times[i])
        return dict(frame=t, cents=cents)

    # Retain actual sample endpoints, never sample the next note at its exclusive gate.
    clipped = [sample(lo)]
    if hi-lo > 1:
        clipped.extend(sample(t) for t in times[bisect_right(times,lo):bisect_right(times,hi-2)])
        clipped.append(sample(hi-1))
    result.update(curveId=curve.get("id"), interpolation=mode, points=clipped)
    return result


def _pitch_window(tracks, ids, start, count):
    result = {}
    for voice in ids:
        require(voice in tracks, "missing review pitch voice")
        result[voice] = [_pitch_part(note, curves, max(a,start), min(b,start+count), start)
                         for a,b,note,curves in tracks[voice] if a < start+count and b > start and a < b]
    return result


def _review_runs(start, count, loop):
    """Split canonical playback into a prefix, repeated cycle and suffix without expanding wraps."""
    if loop is None:
        yield 0, start, count, 1
        return
    left, right = loop
    offset = 0
    if start != left:
        offset = min(count, right-start)
        if offset:
            yield 0, start, offset, 1
    period = right-left
    repeats, tail = divmod(count-offset, period)
    if repeats:
        yield offset, left, period, repeats
    if tail:
        yield count-tail, left, tail, 1


def _visible_span(a, b, start, count, loop, occurrence):
    """Find one visible visit in constant time, keeping wraps as separate visits."""
    first_end = min(start+count, loop[1]) if loop else start+count
    lo, hi = max(a, start), min(b, first_end)
    if lo < hi:
        if occurrence == 0:
            return lo, hi, lo-start
        occurrence -= 1
    require(loop is not None, "unreachable symbol span")
    left, right = loop
    lo, hi = max(a, left), min(b, right)
    offset = right-start + occurrence*(right-left) + lo-left
    require(lo < hi and offset < count, "unreachable symbol span")
    return lo, min(hi, lo+count-offset), offset


def _review_span(selector, symbols, edges, start, count, loop):
    require(type(selector) is dict and set(selector) == {"voiceId", "unitId", "symbolIndex", "occurrence"}
            and type(selector["voiceId"]) is str and type(selector["unitId"]) is str
            and type(selector["symbolIndex"]) is int, "invalid symbol span")
    occurrence = integer(selector["occurrence"], 0, count-1)
    parts = []
    for (voice, unit, note, index), (event, symbol) in symbols.items():
        if (voice, unit, index) != (selector["voiceId"], selector["unitId"], selector["symbolIndex"]):
            continue
        a, b = edges[voice, "selectedPhoneme", event]
        require(not parts or parts[-1]["endFrame"] == a, "discontinuous symbol span")
        parts.append(dict(noteId=note, eventId=event, startFrame=a, endFrame=b, symbol=symbol))
    require(parts, "unknown symbol span")
    a, b = parts[0]["startFrame"], parts[-1]["endFrame"]
    lo, hi, offset = _visible_span(a, b, start, count, loop, occurrence)
    visible = []
    for part in parts:
        x, y = max(lo, part["startFrame"]), min(hi, part["endFrame"])
        if x < y:
            visible.append(dict(noteId=part["noteId"], eventId=part["eventId"],
                                offset=x-lo, frameCount=y-x))
    return dict(**selector, symbol=parts[0]["symbol"], startFrame=a, endFrame=b, parts=parts,
                visibleStartFrame=lo, visibleEndFrame=hi, offset=offset, frameCount=hi-lo,
                visibleParts=visible)


def _review_switches(switches, frames):
    require(type(switches) in (list, tuple) and 1 <= len(switches) <= 256,
            "expected 1 to 256 review switches")
    plan = []
    end = 0
    for item in switches:
        require(type(item) in (list, tuple) and len(item) == 2, "expected offset and fade length")
        start = integer(item[0], end, frames-2)
        length = integer(item[1], 2, frames-start)
        end = start + length
        plan.append((start, end))
    return tuple(plan)


def _review_preview(active, held, plan):
    """Linearly alternate matched stems. Preserve exact endpoint bytes, including signed zero."""
    out = bytearray(len(active))
    pos = 0
    for start, end in plan:
        out[pos*4:(start+1)*4] = active[pos*4:(start+1)*4]
        width = end-start-1
        for frame in range(start+1, end-1):
            a, = struct.unpack_from("<f", active, frame*4)
            b, = struct.unpack_from("<f", held, frame*4)
            step = frame-start
            struct.pack_into("<f", out, frame*4, ((width-step)*a + step*b)/width)
        active, held = held, active
        pos = end-1
    out[pos*4:] = active[pos*4:]
    return memoryview(bytes(out))


class LoopTakes:
    """Offline host. Reserve revisions before dispatch, publish only at a loop wrap."""

    def __init__(self, tracks, *, revision, loop_start, loop_end):
        self._active = TrackBlocks(tracks)
        self._revision = self._latest = integer(revision, 0, 2**53 - 1)
        self._left = integer(loop_start, 0, 2147483647 * self._active._rate - 1)
        self._right = integer(loop_end, loop_start + 1, 2147483647 * self._active._rate)
        self._lock = Lock()
        self._parts = {}
        self._pending = self._request = None

    def begin(self, *, revision):
        """Reserve a newer revision and return a one-use completion for its prepared tracks."""
        token = self._reserve(revision)

        def complete(tracks):
            with self._lock:
                if self._request is not token:
                    return False
                self._request = None
                self._pending = self._compatible(tracks)
                return True

        return complete

    def begin_delivery(self, *, revision, state_sha256, stored_project_sha256, publication_id=None):
        """Bind a full loop replacement to host inputs known before dispatch."""
        load = self._loader(state_sha256, stored_project_sha256, publication_id)
        return self._batch(revision, None, [load])[0]

    def begin_edit(self, *, revision, base_revision, state_sha256, stored_project_sha256,
                   publication_id, requested_ranges, voice_ids, fade_frames=0, join_adjacent=False):
        """Reserve a sparse edit against the audible revision, effective at the next wrap."""
        integer(base_revision, 0, 2**53 - 1)
        _, load = self._edit_loader(state_sha256=state_sha256, stored_project_sha256=stored_project_sha256,
                                    publication_id=publication_id, requested_ranges=requested_ranges,
                                    voice_ids=voice_ids, fade_frames=fade_frames, join_adjacent=join_adjacent)
        return self._batch(revision, base_revision, [load])[0]

    def begin_edits(self, *, revision, base_revision, edits, joined_fade_frames=None,
                    review_limit=None):
        """Reserve nonoverlapping voice intervals together. Each callback accepts one part of a single revision."""
        integer(base_revision, 0, 2**53 - 1)
        require(type(edits) in (tuple, list) and 2 <= len(edits) <= 3, "expected two or three edits")
        if review_limit is not None:
            _check_limit(review_limit)
        occupied, jobs, loaders = {}, [], []
        for spec in edits:
            require(type(spec) is dict, "invalid edit")
            if joined_fade_frames is not None:
                require(spec.get("fade_frames", 0) == 0, "conflicting loop fade lengths")
            intervals, load = self._edit_loader(**spec)
            require(spec["publication_id"] not in jobs, "duplicate loop job")
            for key, left, right in intervals:
                prior = occupied.setdefault(key, [])
                require(all(right <= a or left >= b for a, b in prior), "overlapping loop edits")
                prior.append((left, right))
            jobs.append(spec["publication_id"])
            loaders.append(load)
        plan = None
        if joined_fade_frames is not None:
            # Validate the assembled lengths before replacing any pending reservation.
            with self._lock:
                active = self._active
            plan = []
            for key, intervals in occupied.items():
                spans = [dict(rateHz=active._rate, startFrame=a, frameCount=b-a)
                         for a, b in sorted(intervals)]
                runs = _placement_runs(spans, active._rate, active._start, active._end,
                                       joined_fade_frames, True)
                for left, _, begin, stop in runs:
                    offsets = tuple(4*(s["startFrame"]-active._start) for s in spans[begin:stop])
                    plan.append((key, offsets, joined_fade_frames))
        return self._batch(revision, base_revision, loaders, plan, tuple(jobs), review_limit)

    def _edit_loader(self, *, state_sha256, stored_project_sha256, publication_id,
                     requested_ranges, voice_ids, fade_frames=0, join_adjacent=False):
        require(publication_id is not None and requested_ranges is not None and voice_ids is not None,
                "missing loop edit selection")
        spans = _range_copy(requested_ranges)
        with self._lock:
            active = self._active
            selected = _selection(voice_ids, active._sources)
        runs = _placement_runs(spans, active._rate, active._start, active._end, fade_frames, join_adjacent)
        intervals = [(key, a, b) for key in selected for a, b, _, _ in runs]
        return intervals, self._loader(state_sha256, stored_project_sha256, publication_id,
                                      spans, selected, runs, fade_frames)

    def _loader(self, state_sha256, stored_project_sha256, publication_id,
                spans=None, selected=None, runs=None, fade_frames=0):
        _check_publication_id(publication_id, "loop")
        pins = (state_sha256,) if stored_project_sha256 is None else (state_sha256, stored_project_sha256)
        for value in pins:
            require(type(value) is str and len(value) == 64
                    and all(ch in "0123456789abcdef" for ch in value), "invalid loop digest")

        def load(active, expected_path, expected_sha256, directory):
            expected = _pinned_edit(expected_path, expected_sha256, publication_id, spans, "loop")
            report = expected["report"]
            require("receiptSha256" in expected, "loop requires a pinned receipt")
            require(report["stateSha256"] == state_sha256, "wrong loop state")
            require(report["storedProjectSha256"] == stored_project_sha256, "wrong loop archive")
            ids = _selection(tuple(active._sources), tuple(v["voiceId"] for v in report["voices"]))
            if spans is None:
                span = dict(rateHz=active._rate, startFrame=active._start,
                            frameCount=active._end - active._start)
                require(expected["ranges"] == [span], "expected full loop take")
                group, = _receive(expected, directory, ids, selected_only=True)
                return [(key, 0, group[key], 0) for key in ids]
            groups = _receive(expected, directory, selected, selected_only=True)
            return list(_patches(selected, groups, runs, active._start, fade_frames))

        return load

    def _batch(self, revision, base_revision, loaders, plan=None, publications=(), review_limit=None):
        token = self._reserve(revision, base_revision)
        claimed = set()

        def callback(index, load):
            def deliver(expected_path, expected_sha256, directory):
                with self._lock:
                    if self._request is not token or index in claimed:
                        return False
                    claimed.add(index)
                    active = self._active
                try:
                    changes = load(active, expected_path, expected_sha256, directory)
                except Exception:
                    with self._lock:
                        if self._request is token:
                            self._request = None
                            self._parts.clear()
                    raise
                with self._lock:
                    if self._request is not token:
                        return False
                    self._parts[index] = changes
                    if len(self._parts) < len(loaders):
                        return True
                    parts = [self._parts[i] for i in range(len(loaders))]
                    self._parts.clear()
                # Merge once per voice outside the playback lock. A newer
                # reservation or cancellation during copying wins.
                base = {key: src.obj for key, src in active._sources.items()}
                patches = (patch for part in parts for patch in part)
                if plan is not None:
                    # Job order and completion order need not match timeline order.
                    by_position = {(key, offset): pcm for key, offset, pcm, _ in patches}
                    patches = ((key, offsets[0], b"".join(by_position[key, i] for i in offsets), fade)
                               for key, offsets, fade in plan)
                stems = _apply_patches(base, patches)
                candidate = TrackBlocks(dict(rateHz=active._rate, startFrame=active._start,
                    frameCount=active._end-active._start, format="f32le", stems=stems))
                if publications:
                    candidate._seams = _measure_seams(active, candidate, parts, publications)
                    if review_limit is not None:
                        candidate._review_limit = review_limit
                        candidate._held = any(_seam_warning(before, after, review_limit)
                                              for *_, before, after in candidate._seams)
                with self._lock:
                    if self._request is not token:
                        return False
                    self._pending = candidate
                    self._request = None
                    return True

            return deliver

        return tuple(callback(i, load) for i, load in enumerate(loaders))

    def seam_report(self, *, revision, max_increase):
        """Snapshot adjacent-job sample steps for one pending or active revision."""
        integer(revision, 0, 2**53 - 1)
        _check_limit(max_increase)
        with self._lock:
            if revision == self._revision:
                take, status = self._active, "active"
            elif revision == self._latest and self._pending is not None:
                take = self._pending
                status = "held" if take._held else "pending"
            else:
                return None
        rows = []
        for key, frame, left, right, before, after in take._seams:
            increase = None if before is None or after is None else after - before
            code = _seam_warning(before, after, max_increase)
            rows.append(dict(voiceId=key, frame=frame, leftPublicationId=left,
                             rightPublicationId=right, baseStep=before, editedStep=after,
                             increase=increase, warning=code))
        report = dict(revision=revision, status=status, rateHz=take._rate,
                      maxIncrease=max_increase, seams=rows)
        if take._review_limit is not None:
            report["reviewLimit"] = take._review_limit
        return report

    def review_pair(self, *, revision, rate_hz, start_frame, frame_count, voice_ids=None, looped=False):
        """Return aligned, unscaled active and held buffers, or None if review expired."""
        integer(revision, 0, 2**53 - 1)
        require(type(looped) is bool, "expected boolean loop mode")
        with self._lock:
            held = self._pending
            if revision != self._latest or held is None or not held._held:
                return None
            active, base_revision = self._active, self._revision
            ids = _selection(voice_ids, active._sources)
        require(type(rate_hz) is int and rate_hz == active._rate, "review rate mismatch")
        integer(frame_count, 1, 60 * rate_hz)
        integer(start_frame, 0, self._right if looped else 2147483647 * rate_hz - frame_count)

        def extract(take):
            # Reuse the playback clock without reading files or advancing the player.
            view = TrackBlocks(dict(rateHz=rate_hz, startFrame=take._start,
                                    frameCount=take._end-take._start, format="f32le",
                                    stems={key: take._sources[key].obj for key in ids}))
            outputs = {key: bytearray(4*frame_count) for key in ids}
            args = dict(rate_hz=rate_hz, start_frame=start_frame, frame_count=frame_count)
            if looped:
                cursor = view.read_loop_into(outputs, **args, loop_start=self._left, loop_end=self._right)
            else:
                view.read_into(outputs, **args)
                cursor = start_frame + frame_count
            return cursor, {key: bytes(buf) for key, buf in outputs.items()}

        cursor, original = extract(active)
        other_cursor, candidate = extract(held)
        require(cursor == other_cursor, "review clock mismatch")
        with self._lock:
            if self._pending is not held or not held._held or self._active is not active:
                return None
        return dict(baseRevision=base_revision, revision=revision, rateHz=rate_hz,
                    startFrame=start_frame, frameCount=frame_count, nextFrame=cursor,
                    looped=looped, format="f32le", active=original, held=candidate)

    def _review_frame(self, frame, looped):
        if looped and frame >= self._right:
            return self._left + (frame - self._right) % (self._right - self._left)
        return frame

    def review_levels(self, *, revision, rate_hz, start_frame, frame_count, voice_ids=None, looped=False):
        """Compare a held edit with playback at unity gain. Return JSON data or None if stale."""
        pair = self.review_pair(revision=revision, rate_hz=rate_hz, start_frame=start_frame,
                                frame_count=frame_count, voice_ids=voice_ids, looped=looped)
        if pair is None:
            return None
        active, held = pair.pop("active"), pair.pop("held")

        def position(offset):
            if offset is None:
                return None
            return dict(offset=offset, frame=self._review_frame(start_frame + offset, looped))

        voices = {}
        for key, original in active.items():
            changed = 0
            first = last = peak_at = None
            peak = energy_a = energy_b = 0.0
            samples = zip(struct.iter_unpack("<f", original), struct.iter_unpack("<f", held[key]),
                          strict=True)
            for i, ((a,), (b,)) in enumerate(samples):
                require(math.isfinite(a) and math.isfinite(b), "nonfinite review sample")
                energy_a += a*a
                energy_b += b*b
                if a != b:
                    changed += 1
                    if first is None:
                        first = i
                    last = i
                    delta = abs(b-a)
                    if delta > peak:
                        peak, peak_at = delta, i
            rms_a = math.sqrt(energy_a/frame_count)
            rms_b = math.sqrt(energy_b/frame_count)
            voices[key] = dict(changedFrames=changed, firstChange=position(first),
                               lastChange=position(last), peakDifference=peak,
                               peakPosition=position(peak_at), activeRms=rms_a, heldRms=rms_b,
                               rmsDeltaDb=20*math.log10(rms_b/rms_a) if rms_a and rms_b else None)
        with self._lock:
            if self._latest != revision or self._pending is None or not self._pending._held:
                return None
        return dict(**pair, voices=voices)

    def review_matched(self, *, revision, rate_hz, start_frame, frame_count, voice_ids=None,
                       looped=False, peak_limit=1.0):
        """Attenuate review copies to equal pooled RMS and a per-stem sample peak ceiling."""
        require(type(peak_limit) in (float, int) and 0 < peak_limit <= 1, "invalid peak limit")
        # Use the largest f32 ceiling no higher than the host's requested limit.
        bits, = struct.unpack("<I", struct.pack("<f", peak_limit))
        ceiling, = struct.unpack("<f", struct.pack("<I", bits))
        if ceiling > peak_limit:
            ceiling, = struct.unpack("<f", struct.pack("<I", bits-1))
        require(ceiling > 0, "peak limit below f32 range")
        pair = self.review_pair(revision=revision, rate_hz=rate_hz, start_frame=start_frame,
                                frame_count=frame_count, voice_ids=voice_ids, looped=looped)
        if pair is None:
            return None

        def measure(stems):
            energy = peak = 0.0
            for buf in stems.values():
                for x, in struct.iter_unpack("<f", buf):
                    require(math.isfinite(x), "nonfinite review sample")
                    energy += x*x
                    peak = max(peak, abs(x))
            return math.sqrt(energy/(frame_count*len(stems))), peak

        a, peak_a = measure(pair["active"])
        b, peak_b = measure(pair["held"])
        ga = gb = 1.0
        if a and b:
            status = "matched"
            ga, gb = min(a,b)/a, min(a,b)/b
        else:
            status = "silent-both" if not (a or b) else ("silent-held" if a else "silent-active")
        scale = ceiling/max(ceiling, peak_a*ga, peak_b*gb)
        ga *= scale
        gb *= scale
        for side, gain in (("active", ga), ("held", gb)):
            if gain == 1:
                continue
            for key, buf in pair[side].items():
                out = bytearray(len(buf))
                for i, (x,) in enumerate(struct.iter_unpack("<f", buf)):
                    struct.pack_into("<f", out, i*4, x*gain)
                pair[side][key] = bytes(out)
        with self._lock:
            if self._latest != revision or self._pending is None or not self._pending._held:
                return None
        return dict(**pair, status=status, activeGain=ga, heldGain=gb,
                    activeRms=a, heldRms=b, peakLimit=ceiling)

    def prepare_score_review(self, *, score, source_sha256, cues=None, revision, rate_hz,
                             start_frame, frame_count, voice_ids=None, looped=False, peak_limit=1.0,
                             ipa_choices=None, ipa_choices_sha256=None, symbol_span=None,
                             singer_caps=None, singer_bindings=None, language_policies=None,
                             selection_payload=None, selection_sha256=None,
                             previous_selection_payload=None, previous_selection_sha256=None,
                             previous_render_dir=None):
        """Resolve authored and optionally selected IPA edges on the pinned host timeline."""
        from ostf_sdk._offline_singing import _clock, _project_score

        require(type(score) is bytes and len(score) <= 1048576 and
                sha256(score).hexdigest() == source_sha256, "stale review score")
        if cues is None and symbol_span is not None:
            cues = ()
        else:
            require(type(cues) in (tuple, list) and 1 <= len(cues) <= 256, "invalid review cues")
        require(type(looped) is bool, "expected boolean loop mode")
        integer(revision, 0, 2**53-1)
        with self._lock:
            if self._latest != revision or self._pending is None or not self._pending._held:
                return None
            ids = _selection(voice_ids, self._active._sources)
            require(type(rate_hz) is int and rate_hz == self._active._rate, "review rate mismatch")
        integer(frame_count, 1, 60*rate_hz)
        integer(start_frame, 0, self._right if looped else 2147483647*rate_hz-frame_count)
        try:
            jobs, _ = _project_score(score)
            frame = _clock(json.loads(score), rate=rate_hz)
        except (KeyError, IndexError, TypeError, AttributeError) as exc:
            raise ValueError("malformed review score") from exc
        edges = {}
        for job in jobs:
            voice = job["voice"]["id"]
            if voice not in ids:
                continue
            for kind, events, a, b in (("note", job["notes"], "startTick", "endTick"),
                                       ("phoneme", job["phonemes"], "start_tick", "end_tick")):
                for event in events:
                    key = (voice, kind, event["id"])
                    require(key not in edges, "ambiguous review event")
                    edges[key] = (frame(event[a]), frame(event[b]))

        mapping, choices = {}, None
        if ipa_choices is not None or ipa_choices_sha256 is not None:
            mapping, choices = _review_policy(jobs, ids, frame, ipa_choices, ipa_choices_sha256, edges)

        decisions = issues = None
        if previous_render_dir is not None:
            require(selection_payload is not None or previous_selection_payload is not None,
                    "prior render requires selection comparison")
        if selection_payload is not None or selection_sha256 is not None:
            require(type(selection_payload) is bytes and len(selection_payload) <= 65536
                    and type(selection_sha256) is str and sha256(selection_payload).hexdigest() == selection_sha256,
                    "stale review selection")
        if previous_selection_payload is not None or previous_selection_sha256 is not None:
            require(type(previous_selection_payload) is bytes and len(previous_selection_payload) <= 65536
                    and type(previous_selection_sha256) is str
                    and sha256(previous_selection_payload).hexdigest() == previous_selection_sha256,
                    "stale previous selection")
        if any(x is not None for x in (singer_caps, singer_bindings, language_policies,
                                       selection_payload, previous_selection_payload)):
            require(choices is not None, "singer review requires pinned IPA choices")
            mapping["singerReview"], decisions, issues, snapshot, accepted, impact, batch = _review_singers(
                jobs, ids, choices, singer_caps, singer_bindings, language_policies, edges,
                selection_payload, previous_selection_payload, frame, rate_hz, previous_render_dir)
            if impact:
                mapping.update(selectionImpact=impact, previousSelectionSha256=previous_selection_sha256)
            if accepted:
                mapping.update(selectionSha256=selection_sha256, appliedAlternatives=deepcopy(accepted))
                for row in mapping["timingChanges"]:
                    # Reconfirmed melismas reuse the exact partition and note assignments.
                    audit = choices[row["voiceId"], row["unitId"]].audit
                    require(audit["eventIds"] == row["eventIds"] and audit["ticks"] == row["ticks"],
                            "selection changed review timing")
                    row["selectedSymbols"] = list(audit["selectedSymbols"])

        switches = []
        symbols = _review_symbols(mapping.get("timingChanges", ()))
        if symbol_span is not None:
            loop = (self._left, self._right) if looped else None
            mapping["span"] = _review_span(symbol_span, symbols, edges, start_frame, frame_count, loop)
        common = {"voiceId", "kind", "edge", "occurrence", "length"}
        for i, cue in enumerate(cues):
            require(type(cue) is dict and all(type(cue.get(k)) is str for k in
                    ("voiceId", "kind", "edge")), "invalid review cue")
            if cue["kind"] == "selectedSymbol":
                require(set(cue) == common | {"unitId", "noteId", "symbolIndex"}
                        and type(cue["unitId"]) is str and type(cue["noteId"]) is str
                        and type(cue["symbolIndex"]) is int, "invalid review symbol")
                identity = (cue["voiceId"], cue["unitId"], cue["noteId"], cue["symbolIndex"])
                require(identity in symbols, "unknown review symbol or note assignment")
                event, symbol = symbols[identity]
                key = (cue["voiceId"], "selectedPhoneme", event)
                mapping.setdefault("resolvedSymbols", []).append(
                    dict(cueIndex=i, voiceId=cue["voiceId"], unitId=cue["unitId"],
                         noteId=cue["noteId"], symbolIndex=cue["symbolIndex"],
                         symbol=symbol, eventId=event, startFrame=edges[key][0], endFrame=edges[key][1]))
            else:
                require(set(cue) == common | {"id"} and type(cue["id"]) is str, "invalid review cue")
                key = (cue["voiceId"], cue["kind"], cue["id"])
            require(key in edges and cue["edge"] in ("start", "end"), "unknown review edge")
            point = edges[key][cue["edge"] == "end"]
            occurrence = integer(cue["occurrence"], 0, frame_count-1)
            offset = point - start_frame
            if looped and self._left <= point < self._right:
                period = self._right-self._left
                if offset < 0:
                    offset += period
                offset += occurrence*period
            else:
                require(occurrence == 0 and (not looped or point < self._right),
                        "unreachable review occurrence")
            switches.append((offset, cue["length"]))
        if issues is not None:
            offers = _review_offers(mapping["singerReview"])

            def prepare_selection(*, selections):
                with self._lock:
                    held = self._pending
                    if self._latest != revision or held is None or not held._held:
                        return None
                try:
                    require(type(selections) is list and selections, "expected new confirmations")
                    data = _confirmed_selections(snapshot, accepted + selections)
                except ValueError as exc:
                    # Do not present recovery choices for a review closed during validation.
                    data = exc
                with self._lock:
                    if self._latest != revision or self._pending is not held or not held._held:
                        return None
                if isinstance(data, ValueError):
                    raise data
                return data

            mapping["prepareSelection"] = prepare_selection
            if batch is not None:
                def render_selection(*, exchange, patches=False):
                    """Stage one complete offline cast. No publication or playback mutation."""
                    from reuse import render

                    def current():
                        with self._lock:
                            return (self._latest == revision and self._pending is not None
                                    and self._pending._held)

                    def dispatch(voice, request):
                        # Keep the checked request separate from mutable adapter data.
                        return exchange(voice, deepcopy(request))

                    require(callable(exchange), "expected host engine callback")
                    require(type(patches) is bool, "expected boolean patch mode")
                    if patches:
                        from stem_patch import _stem_span
                    stems = {}
                    for voice, inputs in batch.items():
                        if not current():
                            return None
                        job, prior = deepcopy(inputs)
                        request, report, pcm = render(voice, job, prior, dispatch)
                        if patches:
                            shape = report["outputPcm"]
                            require((shape["rateHz"], shape["format"], shape["channels"]) == (48000,"s16le",1)
                                    and shape["startFrame"] == prior[0]["pcm"]["startFrame"]
                                    and len(pcm) == 2*shape["frameCount"] == len(prior[1]),
                                    "incompatible selection patch layout")
                            header, payload = _stem_span(voice, shape["startFrame"], prior[0]["requestId"],
                                                         request["requestId"], prior[1], pcm)
                            stems[voice] = dict(header=header, payload=payload)
                        else:
                            stems[voice] = dict(request=request, report=report, pcm=pcm)
                    if not current():
                        return None
                    return dict(revision=revision, sourceSha256=source_sha256,
                                selectionSha256=selection_sha256, stems=stems)

                mapping["renderSelection"] = render_selection
        read_pcm = self.prepare_review_blocks(
            revision=revision, rate_hz=rate_hz, start_frame=start_frame, frame_count=frame_count,
            voice_ids=ids, looped=looped, peak_limit=peak_limit, switches=switches or None)
        if read_pcm is None:
            return None
        pitch = _review_pitch(jobs, ids, frame)
        lyrics = _review_lyrics(jobs, ids, choices, edges, decisions)
        playback_loop = (self._left, self._right) if looped else None

        def read(*, offset, count, include_pitch=False, include_lyrics=False, include_issues=False):
            require(type(include_pitch) is bool, "invalid pitch request")
            require(type(include_lyrics) is bool, "invalid lyrics request")
            require(type(include_issues) is bool, "invalid issues request")
            require(not include_issues or issues is not None, "diagnostics require singer review")
            block = read_pcm(offset=offset, count=count)
            if block is not None and (selection_payload is not None or previous_selection_payload is not None):
                block["selectionSha256"] = selection_sha256
                block["selectionRendered"] = False
            if (include_pitch or include_lyrics or include_issues) and block is not None:
                block["pitchRuns"] = [
                    dict(offset=pos, startFrame=start, frameCount=size, repeatCount=repeats,
                         pitch=_pitch_window(pitch, ids, start, size))
                    for pos, start, size, repeats in _review_runs(block["startFrame"], count, playback_loop)]
                if include_lyrics:
                    for run in block["pitchRuns"]:
                        run["lyrics"] = _lyric_window(lyrics, ids, run["startFrame"], run["frameCount"])
                if include_issues:
                    for run in block["pitchRuns"]:
                        run["issues"] = _issue_window(issues, run["startFrame"], run["frameCount"])
                        run["offers"] = _visible_offers(offers, run["issues"])
                with self._lock:
                    if self._latest != revision or self._pending is None or not self._pending._held:
                        return None
            return block

        if symbol_span is not None:
            origin, size = mapping["span"]["offset"], mapping["span"]["frameCount"]

            def read_span(*, offset, count, include_pitch=False, include_lyrics=False, include_issues=False):
                integer(offset, 0, size-1)
                integer(count, 1, size-offset)
                block = read(offset=origin+offset, count=count, include_pitch=include_pitch,
                             include_lyrics=include_lyrics, include_issues=include_issues)
                if (include_pitch or include_lyrics or include_issues) and block is not None:
                    # A symbol visit always ends at or before the next wrap.
                    run, = block.pop("pitchRuns")
                    require(run["repeatCount"] == 1, "unexpected symbol wrap")
                    block["pitch"] = run["pitch"]
                    if include_lyrics:
                        block["lyrics"] = run["lyrics"]
                    if include_issues:
                        block["issues"] = run["issues"]
                        block["offers"] = run["offers"]
                return block

            mapping["readSpan"] = read_span
        return dict(sourceSha256=source_sha256, revision=revision, rateHz=rate_hz,
                    switches=tuple(switches), read=read, **mapping)

    def prepare_review_blocks(self, *, revision, rate_hz, start_frame, frame_count,
                              voice_ids=None, looped=False, peak_limit=1.0, switches=None):
        """Match once offline. Optional (offset, length) fades alternate active and held."""
        plan = None
        if switches is not None:
            integer(rate_hz, 1, 96000)
            integer(frame_count, 1, 60 * rate_hz)
            plan = _review_switches(switches, frame_count)
        window = self.review_matched(revision=revision, rate_hz=rate_hz, start_frame=start_frame,
                                     frame_count=frame_count, voice_ids=voice_ids, looped=looped,
                                     peak_limit=peak_limit)
        if window is None:
            return None
        sources = {side: {key: memoryview(buf) for key, buf in window.pop(side).items()}
                   for side in ("active", "held")}

        if plan is not None:
            sources["preview"] = {key: _review_preview(buf, sources["held"][key], plan)
                                  for key, buf in sources["active"].items()}
            with self._lock:
                if self._latest != revision or self._pending is None or not self._pending._held:
                    return None

        def read_block(*, offset, count):
            integer(offset, 0, frame_count - 1)
            integer(count, 1, frame_count - offset)
            end = offset + count
            block = dict(window)
            block.update(offset=offset, frameCount=count, nextOffset=end,
                         startFrame=self._review_frame(start_frame + offset, looped),
                         nextFrame=self._review_frame(start_frame + end, looped))
            for side, stems in sources.items():
                block[side] = {key: view[offset*4:end*4] for key, view in stems.items()}
            with self._lock:
                if self._latest != revision or self._pending is None or not self._pending._held:
                    return None
            return block

        return read_block

    def resolve_review(self, *, revision, approve):
        """Release a held revision for the next wrap, or discard it. Ignore stale decisions."""
        integer(revision, 0, 2**53 - 1)
        require(type(approve) is bool, "expected boolean approval")
        with self._lock:
            if revision != self._latest or self._pending is None or not self._pending._held:
                return False
            if approve:
                self._pending._held = False
            else:
                self._pending = None
            return True

    def _reserve(self, revision, base_revision=None):
        integer(revision, 0, 2**53 - 1)
        with self._lock:
            if base_revision is not None:
                require(base_revision == self._revision, "stale loop edit base")
            require(revision > self._latest, "loop revision must increase")
            self._latest = revision
            self._parts.clear()
            self._pending = None
            self._request = object()
            return self._request

    def queue(self, tracks, *, revision):
        """Return False for old results. Reject incompatible replacements before changing state."""
        integer(revision, 0, 2**53 - 1)
        with self._lock:
            if revision <= self._latest:
                return False
            self._pending = self._compatible(tracks)
            self._parts.clear()
            self._request = None
            self._latest = revision
            return True

    def _compatible(self, tracks):
        candidate = TrackBlocks(tracks)
        current = self._active
        require((candidate._rate, candidate._start, candidate._end) ==
                (current._rate, current._start, current._end)
                and candidate._sources.keys() == current._sources.keys(), "incompatible loop take")
        return candidate

    def cancel(self):
        """Invalidate both queued and in-flight results, retaining the revision limit."""
        with self._lock:
            self._parts.clear()
            self._pending = self._request = None

    def read_into(self, outputs, *, rate_hz, start_frame, frame_count):
        """Return (next frame, revision active at that frame), including exact-end switches."""
        with self._lock:
            return self._read_locked(outputs, rate_hz, start_frame, frame_count)

    def _read_locked(self, outputs, rate_hz, start_frame, frame_count):
        following = self._pending
        if following is None or following._held:
            following = self._active
        cursor = self._active._loop(outputs, rate_hz, start_frame, frame_count,
                                    self._left, self._right, following)
        if following is not self._active and start_frame + frame_count >= self._right:
            self._active, self._revision = following, self._latest
            self._pending = None
        return cursor, self._revision


def _range_copy(ranges):
    if ranges is None:
        return None
    require(type(ranges) in (list, tuple) and 1 <= len(ranges) <= 64, "invalid requested ranges")
    result = []
    cursor = 0
    for row in ranges:
        require(type(row) is dict and row.keys() == {"rateHz", "startFrame", "frameCount"},
                "invalid requested span")
        rate = row["rateHz"]
        require(type(rate) is int and rate in (44100, 48000, 96000)
                and (not result or rate == result[0]["rateHz"]), "invalid requested rate")
        count = integer(row["frameCount"], 1, 60 * rate)
        first = integer(row["startFrame"], cursor, 2147483647 * rate - count)
        result.append(dict(rateHz=rate, startFrame=first, frameCount=count))
        cursor = first + count
    return result


def _pinned_edit(path, digest, publication_id, requested_ranges, scope):
    _check_publication_id(publication_id, scope)
    spans = _range_copy(requested_ranges)
    expected = pinned(path, digest)
    if publication_id is not None:
        require(expected["report"].get("publicationId") == publication_id, f"wrong {scope} publication")
    if spans is not None:
        require(_range_copy(expected["ranges"]) == spans, "requested ranges mismatch")
    return expected


def _selected_parts(expected_path, expected_sha256, directory, voice_ids, bounds=None, *,
                    publication_id=None, requested_ranges=None):
    expected = _pinned_edit(expected_path, expected_sha256, publication_id, requested_ranges, "direct")
    require("receiptSha256" in expected, "direct read requires a pinned receipt")
    require(voice_ids is not None, "explicit voice IDs required")
    order = tuple(row["voiceId"] for row in expected["report"]["voices"])
    selected = _selection(voice_ids, order)
    if bounds is not None:
        rate, first, end = bounds
        for span in expected["ranges"]:
            require(span["rateHz"] == rate and first <= span["startFrame"]
                    and span["startFrame"] + span["frameCount"] <= end, "range outside target")
    groups = _receive(expected, directory, selected, selected_only=True)
    parts = [dict(rateHz=span["rateHz"], startFrame=span["startFrame"],
                  frameCount=span["frameCount"], format="f32le", stems=group)
             for span, group in zip(expected["ranges"], groups, strict=True)]
    return selected, parts


def _receive(expected, directory, selected=None, *, selected_only=False):
    report, ranges = expected["report"], expected["ranges"]
    root = Path(directory)
    raw = read(root / "receipt.json")
    # Older host snapshots only pinned report and ranges. New exports also
    # bind the exact receipt bytes, including per-stem native output hashes.
    if "receiptSha256" in expected:
        require(sha256(raw).hexdigest() == expected["receiptSha256"], "native receipt digest mismatch")
    receipt = parse(raw)
    for key in ("publicationId", "stateSha256", "storedProjectSha256", "intervals"):
        require(receipt[key] == report[key], "delivery mismatch")
    check_ranges(ranges, report["intervals"])
    order = report["voices"]
    require(len(order) in (2, 3) and len({v["voiceId"] for v in order}) == len(order), "bad cast")
    delivered = None
    if "deliveredVoiceIds" in expected or "deliveredVoiceIds" in receipt:
        require("receiptSha256" in expected and selected is not None, "explicit delivery selection required")
        delivered = [v["voiceId"] for v in order if v["voiceId"] in selected]
        require(expected.get("deliveredVoiceIds") == receipt.get("deliveredVoiceIds") == delivered,
                "delivery voice mismatch")
    read_ids = selected if selected_only else delivered
    outputs = []
    for i, (span, part) in enumerate(zip(ranges, receipt["parts"], strict=True)):
        require(part["transport"] == span and part["format"] == "f32le", "wrong native interval")
        stems = {}
        for j, (voice, row) in enumerate(zip(order, part["voices"], strict=True)):
            key = voice["voiceId"]
            require(all(row[k] == voice[k] for k in ("voiceId", "route", "source"))
                    and row["requestId"] == report["requestIds"][key], "wrong voice or job")
            if read_ids is not None and key not in read_ids:
                continue
            size = 4 * span["frameCount"]
            pcm = read(root / f"{i}-{j}.f32le", size)
            require(len(pcm) == size and sha256(pcm).hexdigest() == row["sha256"], "wrong native PCM")
            require(all(math.isfinite(x) for x, in struct.iter_unpack("<f", pcm)), "nonfinite sample")
            stems[key] = pcm
        outputs.append(stems)
    return outputs


def _target_end(rate_hz, start_frame, stems):
    require(type(rate_hz) is int and rate_hz in (44100, 48000, 96000), "unsupported target rate")
    integer(start_frame, 0, 2147483647 * rate_hz)
    require(isinstance(stems, dict) and len(stems) in (2, 3)
            and all(isinstance(key, str) and key for key in stems),
            "target voice mismatch")
    require(all(isinstance(pcm, bytes) for pcm in stems.values()), "expected immutable target PCM")
    size = len(next(iter(stems.values())))
    require(0 < size <= 4 * 60 * rate_hz and size % 4 == 0
            and all(len(pcm) == size for pcm in stems.values()), "target length mismatch")
    end = start_frame + size // 4
    require(end <= 2147483647 * rate_hz, "target outside timeline")
    return end


def _selection(voice_ids, stems):
    if voice_ids is None:
        return tuple(stems)
    require(type(voice_ids) in (list, tuple), "expected voice ID list")
    ids = tuple(voice_ids)
    require(0 < len(ids) <= len(stems)
            and all(type(key) is str and key in stems for key in ids)
            and len(set(ids)) == len(ids), "invalid voice selection")
    return ids


class PlacementTarget:
    """One host-controlled take. Notify edits via replace, replace_voices or cancel."""

    def __init__(self, *, rate_hz, start_frame, stems):
        self._lock = Lock()
        self._revision = 0
        self.replace(rate_hz=rate_hz, start_frame=start_frame, stems=stems)

    def replace(self, *, rate_hz, start_frame, stems):
        """Install a new base, even when undo restores byte-identical samples."""
        require(isinstance(stems, dict), "target voice mismatch")
        base = stems.copy()
        _target_end(rate_hz, start_frame, base)
        with self._lock:
            self._pending = None
            self._rate, self._start, self._stems = rate_hz, start_frame, base
            self._revision += 1

    def replace_voices(self, stems):
        """Apply independent local PCM edits. Any overlap cancels the whole pending job."""
        require(type(stems) is dict, "expected voice edits")
        edits = stems.copy()
        with self._lock:
            ids = _selection(tuple(edits), self._stems)
            merged = {**self._stems, **edits}
            _target_end(self._rate, self._start, merged)
            if self._pending is not None and any(key in self._selected for key in ids):
                self._pending = None
            self._stems = merged
            self._revision += 1

    def snapshot(self):
        with self._lock:
            return dict(revision=self._revision, rate_hz=self._rate, start_frame=self._start,
                        stems=self._stems.copy())

    def cancel(self):
        with self._lock:
            self._pending = None

    def begin(self, *, fade_frames=0, join_adjacent=False, voice_ids=None, publication_id=None,
              requested_ranges=None):
        """Call before dispatch. Keep the returned one-use callback with that job."""
        _check_publication_id(publication_id, "placement")
        spans = _range_copy(requested_ranges)
        integer(fade_frames, 0, 60 * 96000)
        require(type(join_adjacent) is bool, "expected boolean join_adjacent")
        token = object()
        with self._lock:
            selected = _selection(voice_ids, self._stems)
            self._selected = selected
            self._pending = token

        def apply(expected_path, expected_sha256, directory):
            # Claim once. Neither file I/O nor copying PCM holds the target lock.
            claimed = object()
            with self._lock:
                if self._pending is not token:
                    return False
                self._pending = claimed
                rate, start, base = self._rate, self._start, self._stems
            try:
                result = receive_placed(expected_path, expected_sha256, directory,
                                        rate_hz=rate, start_frame=start, stems=base,
                                        fade_frames=fade_frames, join_adjacent=join_adjacent,
                                        voice_ids=selected, publication_id=publication_id,
                                        requested_ranges=spans)
            except Exception:
                with self._lock:
                    if self._pending is claimed:
                        self._pending = None
                raise
            with self._lock:
                if self._pending is not claimed:
                    return False
                self._pending = None
                # Preserve independent edits received during file validation.
                self._stems = {**self._stems, **{key: result[key] for key in selected}}
                self._revision += 1
                return True

        return apply


def _place(updated, offset, incoming, fade):
    """Blend inside both edges, preserving identical sample bits and the full interior."""
    size = len(incoming)
    edge = 4 * fade
    updated[offset + edge:offset + size - edge] = incoming[edge:size - edge]
    for i in range(fade):
        weight = 0.5 - 0.5 * math.cos(math.pi * i / fade)
        for j in (4 * i, size - 4 * (i + 1)):
            pos = offset + j
            old, = struct.unpack_from("<f", updated, pos)
            require(math.isfinite(old), "nonfinite fade source")
            new, = struct.unpack_from("<f", incoming, j)
            if i and old != new:
                struct.pack_into("<f", updated, pos, old + weight * (new - old))


def receive_placed(expected_path, expected_sha256, directory, *, rate_hz, start_frame, stems,
                   fade_frames=0, join_adjacent=False, voice_ids=None, publication_id=None,
                   requested_ranges=None):
    """Overlay verified ranges on a host-owned mono f32le buffer per voice.

    Return new bytes keyed by voice ID. The host chooses and retains the base
    take and commits the complete result only while its edit is still current.
    """
    expected = _pinned_edit(expected_path, expected_sha256, publication_id, requested_ranges, "placement")
    require("receiptSha256" in expected, "placement requires a pinned receipt")
    end = _target_end(rate_hz, start_frame, stems)
    selected = _selection(voice_ids, stems)
    ids = [row["voiceId"] for row in expected["report"]["voices"]]
    require(set(stems) == set(ids), "target voice mismatch")
    runs = _placement_runs(expected["ranges"], rate_hz, start_frame, end, fade_frames, join_adjacent)
    groups = _receive(expected, directory, selected if voice_ids is not None else None)
    return _overlay(stems, selected, groups, runs, start_frame, fade_frames)


def _placement_runs(ranges, rate_hz, start_frame, end, fade_frames, join_adjacent):
    integer(fade_frames, 0, 60 * rate_hz)
    for span in ranges:
        require(span["rateHz"] == rate_hz and start_frame <= span["startFrame"]
                and span["startFrame"] + span["frameCount"] <= end, "range outside target")
    require(type(join_adjacent) is bool, "expected boolean join_adjacent")
    # Only join touching parts, never across an unselected frame.
    runs = []
    for index, span in enumerate(ranges):
        left = span["startFrame"]
        right = left + span["frameCount"]
        if join_adjacent and runs and runs[-1][1] == left:
            first, _, begin, _ = runs[-1]
            runs[-1] = first, right, begin, index + 1
        else:
            runs.append((left, right, index, index + 1))
    for left, right, _, _ in runs:
        require(2 * fade_frames < right - left, "fade exceeds selected range")
    return runs


def _overlay(stems, selected, groups, runs, start_frame, fade_frames):
    return _apply_patches(stems, _patches(selected, groups, runs, start_frame, fade_frames))


def _patches(selected, groups, runs, start_frame, fade_frames):
    for voice_id in selected:
        for left, _, begin, stop in runs:
            incoming = b"".join(groups[i][voice_id] for i in range(begin, stop))
            yield voice_id, 4 * (left - start_frame), incoming, fade_frames


def _apply_patches(stems, patches):
    result = stems.copy()
    for key, offset, incoming, fade in patches:
        if not fade and offset == 0 and len(incoming) == len(result[key]):
            result[key] = incoming
            continue
        if isinstance(result[key], bytes):
            result[key] = bytearray(result[key])
        _place(result[key], offset, incoming, fade)
    return {key: bytes(value) for key, value in result.items()}


if __name__ == "__main__":
    try:
        groups = receive(*sys.argv[1:])
        print(json.dumps([{key: len(pcm)//4 for key, pcm in group.items()} for group in groups]))
    except (OSError, KeyError, ValueError, TypeError, OverflowError) as exc:
        sys.exit(f"published windows: {exc}")
