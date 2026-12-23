# SPDX-License-Identifier: MIT
"""Reference API for a host-owned, staged Core 6.0 arrangement session."""
from collections import Counter
from copy import copy
from hashlib import sha256
import json

import ostf_sdk as sdk
from ostf_sdk._json import _append_validated_array_members, _remove_validated_array_member
from ostf_sdk._validation import _inspect_edition_core
from ostf_sdk.tools import encode_draft_tool_proposal_request
from patterns import perform
from groove import plan, subdivision
from grouped import check_meter_map, free_window, grouped_part
from scoped import LIMIT, PARTS, PITCH, bars, encode, end, require, single

OP = "example.org/staged-arrangement-v1"
TIMED = "example.org/staged-arrangement-v2"
DRUM_GRID = "example.org/staged-arrangement-v3"
INFILL = "example.org/staged-arrangement-v4"
MULTI_INFILL = "example.org/staged-arrangement-v5"
CAPS = dict(revisions=[1], operations=[dict(operation=op, target="core-selection",
                                         requiredHostFeatures=["edit-transaction"]) for op in (OP, TIMED, DRUM_GRID, INFILL, MULTI_INFILL)])
LOCAL = {"id": "local", "version": "1", "sdk": "1.1.27"}


def digest(data):
    return sha256(data).hexdigest()


def selection(score, q):
    a, b = q["start"], q["end"]
    require(type(a) is type(b) is int and 0 <= a < b, "invalid range")
    check_meter_map(score, b)
    groups = q["groups"].copy()
    spans = []
    for at, stop, grid in bars(score, a, b, groups):
        require(len(spans) < 32, "too many bars")
        if grid is None:
            meter = [m for m in q["meters"] if m["at"] <= at][-1]
            count = 2 if meter["denominator"] == 8 else meter["numerator"]
            width, remainder = divmod(stop-at, count)
            require(not remainder, "fractional beat")
            grid = [(i*width, width) for i in range(count)]
        spans.append((at, stop, grid))
    require(not groups, "unused groups")
    return spans


def grid_for(chords, at, stop, grid, role):
    if role == "rhythm":
        return grid, []
    edges = {at + offset for offset, _ in grid} | {stop}
    for chord in chords:
        for tick in (chord["start"], end(chord)):
            if at < tick < stop:
                edges.add(tick)
    require(len(edges) <= 65, "too many attacks")
    edges = sorted(edges)
    spans, roots = [], []
    for left, right in zip(edges, edges[1:]):
        chord = single((c for c in chords if c["start"] < right and end(c) > left), "gap or overlap")
        spans.append((left-at, right-left))
        root = chord["root"]
        roots.append((PITCH[root["step"]] + root["alter"]) % 12)
    return spans, roots


def fit_gap(start, stop, occupied):
    """Longest free interval in a planned gate, earliest on ties."""
    gaps = []
    for a, b in occupied:
        if a >= stop:
            break
        if a > start:
            gaps.append((start, a))
        start = max(start, b)
    if start < stop:
        gaps.append((start, stop))
    return max(gaps, key=lambda pair: pair[1]-pair[0], default=(0, 0))


def retained(clip, ids):
    notes = clip["notes"]
    require(isinstance(ids, list) and 0 < len(ids) <= 64 and ids == [n["id"] for n in notes]
            and len(set(ids)) == len(ids), "stale retained notes")
    return sorted((clip["start"]+n["start"], clip["start"]+end(n)) for n in notes)


def timed_windows(settings, windows, chords, stage):
    """Map each slot to a bar-local (onset, gate) or a rest without moving the grid."""
    require(stage in PARTS, "gates require a part")
    gates = settings["gates"]
    require(isinstance(gates, dict) and set(gates) == {str(w["start"]) for w in windows},
            "one gate list per selected bar")
    result = []
    for window in windows:
        at, spans = window["start"], window["spans"]
        row = gates[str(at)]
        require(isinstance(row, list) and len(row) == len(spans), "one gate per window")
        stop = sum(length for _, length in spans)
        prior_end, events = 0, []
        for (offset, width), gate in zip(spans, row):
            if gate is None:
                events.append(None)
                continue
            require(isinstance(gate, list) and len(gate) == 2 and all(type(x) is int for x in gate),
                    "expected integer delay and duration")
            delay, duration = gate
            start = offset + delay
            require(0 <= delay < width and duration > 0 and prior_end <= start and start+duration <= stop,
                    "gate outside bar or overlapping")
            if stage != "rhythm":
                require(any(c["start"] <= at+start and end(c) >= at+start+duration for c in chords),
                        "gate crosses chord change")
            events.append((start, duration))
            prior_end = start + duration
        result.append(events)
    return result


class Arrangement:
    """One immutable base, a content-addressed candidate store and a selected lineage."""

    def __init__(self, source, context, host=CAPS):
        self._source = bytes(source)
        inspection = _inspect_edition_core(sdk.ByteSequence.capture(self._source, LIMIT))
        require(inspection.version == "6.0.0", "Core 6.0.0 required")
        score = json.loads(self._source)
        q = json.loads(encode(context))
        require(set(q) == {"revision", "sha256", "template", "key", "meters", "groups", "start",
                           "end", "parts", "harmony", "replace", "use"}, "unexpected context")
        require(q["sha256"] == digest(self._source) and isinstance(q["revision"], str) and q["revision"],
                "stale source")
        require(q["key"] == score["song"]["key"] and q["key"]["state"] == "tonal"
                and q["key"]["mode"] in ("major", "minor") and q["key"]["tonic"]["alter"] == 0
                and q["key"]["tonic"]["step"] in PITCH and q["meters"] == score["timeline"]["meterChanges"]
                and not score["timeline"].get("keyChanges") and not score["harmony"]["scales"], "key or meter")
        require(q["harmony"] in ("reuse", "create") and isinstance(q["parts"], list) and q["parts"]
                and set(q["parts"]) <= set(PARTS) and len(set(q["parts"])) == len(q["parts"]), "scope")
        require(q["template"]["id"] and q["template"]["layouts"] and isinstance(q["use"], str)
                and q["use"] and isinstance(q["replace"], dict), "template, use or replacement")
        require(not any(k in score for k in ("generation", "extensions", "clipChoices", "takeGroups")),
                "unsupported score dependencies")
        self._bars = selection(score, q)
        self._q, self._score, self._host = q, score, host
        self._store, self._chosen = {}, {}
        self._order = ["structure", "harmony", *q["parts"]]

    def candidate(self, cid):
        return json.loads(self._store[cid])

    def export_record(self, cid):
        """Exact digest input for a receiver. Keep the trusted ID separately."""
        item = self.candidate(cid)
        return encode(dict(request=item["request"], payload=item["payload"]))

    def _parents(self, stage):
        require(stage in self._order, "unknown stage")
        parents = self._order[:min(self._order.index(stage), 2)]
        require(all(k in self._chosen for k in parents), "select upstream first")
        return {k: self._chosen[k] for k in parents}

    def _request(self, stage, settings, provider):
        parents = self._parents(stage)
        require("drumGrid" not in settings or stage == "rhythm", "rhythm required")
        require(type(settings["seed"]) is int and 0 <= settings["seed"] < 2**32, "seed")
        require(isinstance(provider, dict) and all(isinstance(provider.get(k), str) and provider[k]
                for k in ("id", "version")), "provider identity required")
        require(provider["id"] != "local" or provider == LOCAL, "unknown local version")
        uses = provider.get("allowedUses", [self._q["use"]])
        require(isinstance(uses, list) and all(isinstance(use, str) for use in uses), "usage conditions")
        request = dict(stage=stage, parents=parents, context=self._q, settings=settings, provider=provider,
                       material=dict(sections=self._score["timeline"]["sections"], chords=self._score["harmony"]["chords"],
                                     ppq=self._score["ppq"]),
                       upstream={k: self.candidate(v)["payload"] for k, v in parents.items()})
        if stage in PARTS:
            layout = request["upstream"]["structure"]
            require(any(encode(layout) == encode(x) for x in self._q["template"]["layouts"]),
                    "unapproved material binding")
            binding = layout["roles"][stage]
            track = single((t for t in self._score["tracks"] if t["id"] == binding["track"]), "missing track")
            request["material"]["clips"] = [c for c in track["clips"]
                                            if c["id"] in {binding["clips"][str(at)] for at, _, _ in self._bars}]
            if "keepNoteIds" in binding:
                require(stage in ("melody", "bass") and "gates" in settings
                        and self._q["harmony"] == "reuse", "infill requires timed pitched bars")
                clip = single(request["material"]["clips"], "infill clip")
                require(all(binding["clips"][str(a)] == clip["id"] for a, _, _ in self._bars),
                        "one shared infill clip required")
                require(clip["id"] not in self._q["replace"], "conflicting replacement")
                retained(clip, binding["keepNoteIds"])
            request["windows"] = []
            for at, stop, grid in self._bars:
                spans, _ = grid_for(request["upstream"]["harmony"], at, stop, grid, stage)
                if "drumGrid" in settings:
                    require(stage == "rhythm" and "gates" in settings, "drum grid requires timed rhythm")
                    steps = subdivision(at, grid, self._q["meters"], layout["sections"], settings["drumGrid"])
                    spans = [(pos, width) for pos, width, _ in steps]
                request["windows"].append(dict(start=at, spans=spans))
        op = OP
        if "gates" in settings:
            require(stage in PARTS, "gates require a part")
            timed_windows(settings, request["windows"], request["upstream"]["harmony"], stage)
            op = DRUM_GRID if "drumGrid" in settings else TIMED
            if "keepNoteIds" in binding:
                op = INFILL if len(self._bars) == 1 else MULTI_INFILL
        return encode_draft_tool_proposal_request(self._host, CAPS, "core-selection",
                                                  ["edit-transaction"], op, encode(request))

    def offer_groove(self, role, seed, *, swing=50, fill=True):
        """Offer one meter-aware part after structure and harmony selection."""
        require(role in PARTS and type(seed) is int and 0 <= seed < 2**32, "part and seed required")
        require(type(fill) is bool, "boolean fill required")
        self._parents(role)
        layout, chords = self._payload("structure"), self._payload("harmony")
        windows = [(a,b,p,grid_for(chords,a,b,p,role)[0]) for a,b,p in self._bars]
        groove = dict(swing=swing, fill=fill)
        gates = plan(role, windows, self._q["meters"], layout["sections"], chords, seed, groove)
        binding = layout["roles"][role]
        if role != "rhythm" and (len(windows) == 1 or "keepNoteIds" in binding):
            track = single((t for t in self._score["tracks"] if t["id"] == binding["track"]), "track")
            occupied = []
            if "keepNoteIds" in binding:
                target = binding["clips"][str(windows[0][0])]
                clip = single((c for c in track["clips"] if c["id"] == target), "clip")
                occupied = retained(clip, binding["keepNoteIds"])
            for at, stop, _, spans in windows:
                left, right = free_window(track, binding["clips"][str(at)], at, stop)
                row = gates[str(at)]
                for i, ((offset, _), (delay, length)) in enumerate(zip(spans, row, strict=True)):
                    start = at + offset + delay
                    onset, release = fit_gap(max(start, left), min(start + length, right), occupied)
                    row[i] = [onset-at-offset, release-onset] if onset < release else None
            require(any(any(row) for row in gates.values()), "no playable attacks in available gaps")
        settings = dict(seed=seed, gates=gates)
        if role == "rhythm":
            settings["drumGrid"] = groove
        else:
            settings.update(pattern="motif-v1" if role == "melody" else "root-approach-v1",
                            timingRecipe=dict(version=1, swing=swing))
        return self.offer(role, settings)

    def offer(self, stage, settings, *, provider=None, generate=None):
        """generate(wire: bytes) returns a JSON-compatible stage payload. No transport is implicit."""
        require((generate is None and provider is None) or
                (callable(generate) and provider and provider["id"] != "local"), "provider callback required")
        wire = self._request(stage, settings, LOCAL if generate is None else provider)
        # Capture provider settings and all inputs before handing control to the callback.
        envelope = json.loads(wire)
        payload = self._local(stage, settings) if generate is None else generate(wire)
        return self._retain(envelope, payload)

    def restore(self, item):
        """Import a retained host record after reconstructing its request from this session."""
        require(isinstance(item.get("id"), str) and set(item) == {"id", "request", "payload"}, "invalid record")
        req = item["request"]["input"]
        wire = self._request(req["stage"], req["settings"], req["provider"])
        require(encode(json.loads(wire)) == encode(item["request"]), "request mismatch")
        return self._retain(item["request"], item["payload"], item["id"])

    def _retain(self, envelope, payload, expected=None):
        data = encode(dict(request=envelope, payload=payload))
        require(len(data) <= LIMIT, "candidate too large")
        cid = digest(data)
        require(expected is None or cid == expected, "changed candidate")
        self._store[cid] = encode(dict(id=cid, **json.loads(data)))
        return self.candidate(cid)

    def choose(self, cid):
        item = self.candidate(cid)
        request = item["request"]["input"]
        stage = request["stage"]
        require(request["parents"] == self._parents(stage), "obsolete upstream")
        if self._chosen.get(stage) != cid:
            self._chosen = {k: v for k, v in self._chosen.items()
                            if k == stage or stage not in self.candidate(v)["request"]["input"]["parents"]}
            self._chosen[stage] = cid

    def _payload(self, stage):
        return self.candidate(self._chosen[stage])["payload"]

    def _local(self, stage, settings):
        q, seed = self._q, settings["seed"]
        if "drumGrid" in settings:
            require(set(settings) == {"seed", "gates", "drumGrid"}, "unknown drum settings")
            sections = self._payload("structure")["sections"]
            rows = []
            for i,(at,stop,pulse) in enumerate(self._bars):
                steps = subdivision(at, pulse, q["meters"], sections, settings["drumGrid"])
                rows.append(dict(start=at, velocity=80+(seed+i)%24, indices=[slot for _,_,slot in steps]))
            return rows
        if "pattern" in settings:
            require(stage in PARTS, "patterns require a performance stage")
            chords = self._payload("harmony")
            windows = [(at, stop, *grid_for(chords, at, stop, grid, stage)) for at, stop, grid in self._bars]
            recipe = {k:v for k,v in settings.items() if k not in ("gates", "timingRecipe")}
            return perform(stage, recipe, self._payload("structure"), self._score, chords, windows)
        if stage == "structure":
            layouts = q["template"]["layouts"]
            return layouts[seed % len(layouts)]
        if stage == "harmony":
            if q["harmony"] == "reuse":
                return [c for c in self._score["harmony"]["chords"]
                        if c["start"] < q["end"] and end(c) > q["start"]]
            durations = q["template"]["durations"]
            require(len(self._bars) == len(durations) == 4, "local recipe requires four bars and four durations")
            req = sdk.HarmonyGenerationRequest("stage-"+str(q["start"]), q["start"], q["key"]["tonic"]["step"],
                                               mode=q["key"]["mode"], seed=seed)
            recipe = sdk.generate_harmony(self._source, req, LIMIT)
            result, at = [], q["start"]
            for chord, length in zip(recipe.chords, durations):
                result.append(dict(chord.as_dict(), start=at, duration=length))
                at += length
            return result
        rows = []
        for i, (at, stop, grid) in enumerate(self._bars):
            spans, _ = grid_for(self._payload("harmony"), at, stop, grid, stage)
            pattern = {"melody": [seed % 3, (seed+1) % 3, (seed+2) % 3],
                       "bass": [0, 2], "rhythm": [0, 1]}[stage]
            rows.append(dict(start=at, velocity=80+(seed+i) % 24,
                             indices=[pattern[j % len(pattern)] for j in range(len(spans))]))
        return rows

    def _structure(self, work, layout):
        q = self._q
        require(any(encode(layout) == encode(plan) for plan in q["template"]["layouts"]),
                "layout outside template")
        sections = self._score["timeline"]["sections"]
        active = sorted((s for s in sections if s["start"] < q["end"] and end(s) > q["start"]),
                        key=lambda s: s["start"])
        planned = layout["sections"]
        require(planned and (planned == active or (not active and q["template"].get("addSections") is True)),
                "section scope")
        cursor = q["start"]
        boundaries = {at for at, _, _ in self._bars} | {q["end"]}
        # Only an unchanged, single enclosing section can be read as partial context.
        partial = len(active) == 1 and q["harmony"] == "reuse"
        for section in planned:
            start, stop = section["start"], end(section)
            if partial:
                start, stop = max(start, q["start"]), min(stop, q["end"])
            require(start == cursor and stop > cursor and stop in boundaries, "section boundary")
            cursor = stop
        require(cursor == q["end"], "incomplete structure")
        if not active:
            require(all(set(s) == {"id", "name", "start", "duration"} and type(s["start"]) is int
                        and type(s["duration"]) is int and isinstance(s["id"], str) and s["id"]
                        and isinstance(s["name"], str) and s["name"] for s in planned), "new section shape")
            ids = [s["id"] for s in sections + planned]
            require(len(ids) == len(set(ids)), "duplicate section")
            work = _append_validated_array_members(work, ("timeline", "sections"), planned, LIMIT).copy_bytes()
        roles = layout["roles"]
        require(set(q["parts"]) <= roles.keys() <= set(PARTS)
                and len({binding["track"] for binding in roles.values()}) == len(roles), "role collision")
        return work

    def _harmony(self, work, chords):
        q = self._q
        existing = self._score["harmony"]["chords"]
        ids = [c["id"] for c in existing]
        require(len(ids) == len(set(ids)), "duplicate chord")
        if q["harmony"] == "reuse":
            require(encode(chords) == encode(self._local("harmony", {"seed": 0})), "authored chords changed")
        else:
            require(not any(c["start"] < q["end"] and end(c) > q["start"] for c in existing),
                    "existing harmony protected")
            cursor = q["start"]
            for c in chords:
                require(isinstance(c, dict) and set(c) == {"id", "start", "duration", "label", "intervals", "root"}
                        and isinstance(c["id"], str) and c["id"] and c["id"] not in ids
                        and isinstance(c["label"], str) and c["label"]
                        and type(c["start"]) is int and c["start"] == cursor, "invalid chord")
                ids.append(c["id"])
                cursor = end(c)
            require(cursor == q["end"] and [c["duration"] for c in chords] == q["template"]["durations"],
                    "wrong harmonic rhythm")
            work = _append_validated_array_members(work, ("harmony", "chords"), chords, LIMIT).copy_bytes()
        for c in chords:
            require(type(c["duration"]) is int and c["duration"] > 0 and type(c["start"]) is int, "duration")
            root = c["root"]
            require(root["step"] in PITCH and type(root["alter"]) is int and -2 <= root["alter"] <= 2
                    and c["intervals"] in ([0,3,6], [0,3,7], [0,4,7], [0,4,8])
                    and all(type(x) is int for x in c["intervals"]), "structured triad required")
        grid_for(chords, q["start"], q["end"], [(0, q["end"]-q["start"])], "bass")
        return work

    def preflight_parts(self, source, revision, use, selections):
        """Validate a complete role-to-ID combination without changing the current choices."""
        parts = self._q["parts"]
        require(isinstance(selections, dict) and set(selections) == set(parts), "exact part selection required")
        # Candidate bytes and the source are read-only. Isolate just the active lineage.
        trial = copy(self)
        trial._chosen = self._parents(parts[0])
        for role in parts:
            cid = selections[role]
            require(isinstance(cid, str) and cid in self._store, "unknown part candidate")
            request = self.candidate(cid)["request"]["input"]
            require(request["stage"] == role, "candidate role mismatch")
            trial.choose(cid)
        return trial.preflight(source, revision, use)

    def preflight(self, source, revision, use):
        """Validate only the selected lineage and return detached Core bytes and its audit record."""
        q = self._q
        require(source == self._source and revision == q["revision"] and use == q["use"], "stale or wrong use")
        require(set(self._chosen) == set(self._order), "incomplete selection")
        for stage, cid in self._chosen.items():
            req = self.candidate(cid)["request"]["input"]
            require(req["parents"] == self._parents(stage) and use in req["provider"].get("allowedUses", [use]),
                    "usage or lineage mismatch")
        layout, chords = self._payload("structure"), self._payload("harmony")
        work = self._harmony(self._structure(self._source, layout), chords)
        replacements = q["replace"].copy()
        if replacements:
            # Removing a referenced note could strand lyrics, notation or another authored link.
            def collect(value):
                if isinstance(value, dict):
                    for child in value.values():
                        yield from collect(child)
                elif isinstance(value, list):
                    for child in value:
                        yield from collect(child)
                elif isinstance(value, str):
                    yield value
            counts = Counter(collect(self._score))
            require(all(counts[n] == 1 for ids in replacements.values() for n in ids),
                    "referenced or ambiguous note ID")
        changes = []
        if layout["sections"] and not any(s["start"] < q["end"] and end(s) > q["start"]
                                          for s in self._score["timeline"]["sections"]):
            changes.append(dict(path="/timeline/sections", start=q["start"], end=q["end"]))
        if q["harmony"] == "create":
            changes.append(dict(path="/harmony/chords", start=q["start"], end=q["end"]))
        for role in q["parts"]:
            binding = layout["roles"][role]
            record = self.candidate(self._chosen[role])
            rows = record["payload"]
            request = record["request"]["input"]
            timing = (timed_windows(request["settings"], request["windows"], chords, role)
                      if record["request"]["operation"] in (TIMED, DRUM_GRID, INFILL, MULTI_INFILL) else [None]*len(self._bars))
            require(isinstance(rows, list) and len(rows) == len(self._bars), "part length")
            infill = record["request"]["operation"] in (INFILL, MULTI_INFILL)
            if infill:
                # Compare with the original snapshot once, before appending any bar.
                original = single(request["material"]["clips"], "infill clip")
                busy = retained(original, binding["keepNoteIds"])
                require(any(any(g) for g in timing), "no playable attacks")
            for row, (at, stop, grid), gates in zip(rows, self._bars, timing, strict=True):
                spans, roots = grid_for(chords, at, stop, grid, role)
                if record["request"]["operation"] == DRUM_GRID:
                    steps = subdivision(at, grid, q["meters"], layout["sections"], request["settings"]["drumGrid"])
                    spans = [(pos, width) for pos, width, _ in steps]
                require(isinstance(row, dict) and set(row) == {"start", "velocity", "indices"} and type(row["start"]) is int
                        and row["start"] == at and type(row["velocity"]) is int and 1 <= row["velocity"] <= 127
                        and isinstance(row["indices"], list) and len(row["indices"]) == len(spans)
                        and all(type(x) is int and 0 <= x < 3 for x in row["indices"]), "invalid part events")
                score = json.loads(work)
                ti, track = single(((i,t) for i,t in enumerate(score["tracks"]) if t["id"] == binding["track"]),
                                   "unknown track")
                clip_id = binding["clips"][str(at)]
                ci, clip = single(((i,c) for i,c in enumerate(track["clips"]) if c["id"] == clip_id), "unknown clip")
                if infill:
                    require(all(not g or all(at+g[0]+g[1] <= a or at+g[0] >= b for a,b in busy)
                                               for g in gates), "gate overlaps retained note")
                elif clip["notes"]:
                    expected = replacements.pop(clip_id, None)
                    require(expected == [n["id"] for n in clip["notes"]] and len(expected) <= 64
                            and all(set(n) <= {"id","start","duration","velocity","pitch","soundSlotId"}
                                    and at <= clip["start"] + n["start"] < clip["start"] + end(n) <= stop
                                    for n in clip["notes"]), "unapproved replacement")
                    for index in reversed(range(len(expected))):
                        work = _remove_validated_array_member(work, ("tracks",ti,"clips",ci,"notes"),
                                                             index, LIMIT).copy_bytes()
                args = (f"stage-{role}-{at}", track["id"], clip_id, at)
                if role == "rhythm":
                    require(len(binding["slots"]) == 3, "drum slots")
                    req = sdk.RhythmGenerationRequest(*args, track["drumKitId"], *binding["slots"], row["velocity"])
                else:
                    cls = sdk.MelodyGenerationRequest if role == "melody" else sdk.BassGenerationRequest
                    req = cls(*args, (60 if role == "melody" else 36) + roots[0], row["velocity"])
                work, _ = grouped_part(work, json.loads(work), req, role, stop, spans, roots,
                                       None, LIMIT, indices=row["indices"], gates=gates,
                                       infill=infill, reserve_edges=infill or (
                                           role != "rhythm" and gates is not None and len(self._bars) == 1))
                if infill and not any(gates):
                    continue
                changes.append(dict(role=role, track=track["id"], clip=clip_id, start=at, end=stop))
        require(not replacements, "unused replacement permissions")
        return dict(score=work, resultSha256=digest(work), revision=revision, baseSha256=q["sha256"],
                    selected=self._chosen.copy(), changes=changes)
