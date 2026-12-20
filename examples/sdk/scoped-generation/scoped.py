# SPDX-License-Identifier: MIT
"""Draft host adapter for offline, append-only Core 6.0 generation."""
from hashlib import sha256
import json
from itertools import islice

import ostf_sdk as sdk
from grouped import check_meter_map, group_spans, grouped_part
from ostf_sdk.tools import encode_draft_tool_proposal_request, parse_draft_tool_proposal_request

LIMIT = 262144
OP = "example.org/scoped-generation-v1"
GROUPED = "example.org/scoped-generation-v2"
BOUND = "example.org/scoped-generation-v3"
TARGET = "core-selection"
CAPS = dict(revisions=[1], operations=[dict(operation=op, target=TARGET, requiredHostFeatures=["edit-transaction"])
                                     for op in (OP, GROUPED, BOUND)])
PITCH = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)
PARTS = ("melody", "bass", "rhythm")


def encode(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def operation(context):
    if "chordIds" in context:
        return BOUND
    return GROUPED if "groups" in context else OP


def request(context, host=CAPS):
    op = operation(context)
    return encode_draft_tool_proposal_request(host, CAPS, TARGET, ["edit-transaction"], op, encode(context))


def single(rows, reason):
    found = list(rows)
    require(len(found) == 1, reason)
    return found[0]


def end(row):
    return row["start"] + row["duration"]


def bars(score, start, stop, groups=None):
    cursor = start
    meters = score["timeline"]["meterChanges"]
    while cursor < stop:
        meter = [m for m in meters if m["at"] <= cursor][-1]
        pair = meter["numerator"], meter["denominator"]
        if pair in ((5, 4), (7, 8)) and groups is not None:
            spans = group_spans(score["ppq"], *pair, groups.pop(str(cursor), None))
        else:
            require(pair in ((3, 4), (4, 4), (6, 8)), "unsupported meter")
            spans = None
        width, remainder = divmod(4 * score["ppq"] * pair[0], pair[1])
        require(not remainder and width > 0 and (cursor - meter["at"]) % width == 0
                and cursor + width <= stop and not any(cursor < m["at"] < cursor + width for m in meters),
                "whole bars required")
        yield cursor, cursor + width, spans
        cursor += width


def neighbor(track, tick, before):
    pitches = [n["pitch"] for clip in track["clips"] for n in clip["notes"]
               if clip["start"] + (end(n) if before else n["start"]) == tick]
    return pitches[0] if len(pitches) == 1 else None


def melody_provider(seed, previous, following):
    def choose(ctx):
        count = ctx.beats_per_bar or 4
        choices = [(seed + i) % 3 for i in range(count)]
        for i, pitch in ((0, previous), (-1, following)):
            if pitch is not None:
                tones = ctx.group_triads[i] if hasattr(ctx, "group_triads") else ctx.chord_pitches
                choices[i] = min(range(3), key=lambda j: abs(tones[j] - pitch))
        return sdk.MelodyProviderResult("example.scoped", "1", tuple(choices))
    return choose


def propose(source, revision, wire):
    require(len(source) <= LIMIT, "score too large")
    envelope = parse_draft_tool_proposal_request(wire)
    q = json.loads(wire)["input"]
    require(isinstance(q, dict), "expected operation input")
    op = operation(q)
    bindings = {}
    if op == BOUND:
        require(isinstance(q["chordIds"], dict) and q["chordIds"]
                and any(r in q.get("parts", []) for r in ("melody", "bass")), "pitched groups required")
        bindings = q["chordIds"].copy()
    groups = None
    if op in (GROUPED, BOUND):
        require(isinstance(q.get("groups"), dict) and q["groups"] and q.get("parts") != ["chords"],
                "grouped part selection required")
        groups = q["groups"].copy()
    require(envelope == dict(revision=1, operation=op, target=TARGET, input=q), "wrong operation")
    require(set(q) - {"groups", "chordIds"} == {"revision", "sha256", "section", "key", "meters", "chords", "roles",
                       "start", "end", "parts", "seed"}, "unexpected request fields")
    require(isinstance(revision, str) and revision and revision == q["revision"]
            and sha256(source).hexdigest() == q["sha256"], "stale base")
    score = json.loads(source)
    require(type(score["ppq"]) is int and score["ppq"] > 0, "integer PPQ required")
    if op == BOUND:
        ids = [c.get("id") for c in score["harmony"]["chords"]]
        require(all(isinstance(cid, str) and cid for cid in ids) and len(set(ids)) == len(ids),
                "unique chord IDs required")
    timeline = score["timeline"]
    start, stop, seed = q["start"], q["end"], q["seed"]
    require(all(type(x) is int for x in (start, stop, seed)) and 0 <= start < stop
            and 0 <= seed < 2**32, "invalid ticks or seed")
    section = single((s for s in timeline["sections"] if s["start"] < stop and end(s) > start),
                     "ambiguous section")
    require(section == q["section"] and section["start"] <= start < stop <= end(section), "section bounds")
    require(q["meters"] == timeline["meterChanges"] and q["chords"] == score["harmony"]["chords"],
            "stale meter or harmony")
    key = q["key"]
    require(key == score["song"].get("key") and isinstance(key, dict) and key["state"] == "tonal" and key["mode"] in ("major", "minor")
            and key["tonic"]["alter"] == 0 and key["tonic"]["step"] in PITCH
            and not timeline.get("keyChanges") and not score["harmony"]["scales"], "fixed natural tonic required")
    parts, roles = q["parts"], q["roles"]
    require(isinstance(parts, list) and parts and len(set(parts)) == len(parts)
            and (parts == ["chords"] or set(parts) <= set(PARTS)), "invalid selection")
    work = source
    changes = []
    if parts == ["chords"]:
        spans = list(islice(bars(score, start, stop), 5))
        require(len(spans) == 4, "harmony needs four bars")
        req = sdk.HarmonyGenerationRequest(f"h-{start}", start, key["tonic"]["step"], mode=key["mode"], seed=seed)
        proposal = sdk.generate_harmony(work, req, LIMIT)
        require(end(proposal.chords[-1].as_dict()) == stop, "harmony exceeds range")
        work = sdk.materialize_harmony_candidate(work, req, proposal, LIMIT).output.copy_bytes()
        changes.append(dict(path="/harmony/chords", start=start, end=stop))
    else:
        require(set(parts) <= roles.keys() and set(roles) <= set(PARTS)
                and len({r["track"] for r in roles.values()}) == len(roles), "invalid role mapping")
        if groups is not None:
            check_meter_map(score, stop)
        previous = None
        for index, (at, until, spans) in enumerate(bars(score, start, stop, groups)):
            require(index < 32, "selection too long")
            requests = {}
            roots = []
            if "melody" in parts or "bass" in parts:
                windows = spans if spans and op == BOUND else [(0, until-at)]
                for offset, length in windows:
                    left, right = at + offset, at + offset + length
                    chord = single((c for c in score["harmony"]["chords"]
                                    if c["start"] < right and end(c) > left), "ambiguous chord")
                    require(chord["start"] <= left and end(chord) >= right, "chord must cover window")
                    if spans and op == BOUND:
                        cid = bindings.pop(str(left), None)
                        require(isinstance(cid, str) and cid and cid == chord["id"], "wrong group chord")
                    root = chord["root"]
                    roots.append((PITCH[root["step"]] + root["alter"]) % 12)
            for role in parts:
                binding = roles[role]
                track = single((t for t in score["tracks"] if t["id"] == binding["track"]), "unknown track")
                clip = single((c for c in track["clips"] if c["id"] == binding["clips"][str(at)]), "unknown clip")
                args = (f"g-{role}-{at}", track["id"], clip["id"], at)
                velocity = 80 + ((seed + index) % 24)
                if role == "rhythm":
                    require(isinstance(binding["slots"], list) and len(binding["slots"]) == 3, "three drum slots required")
                    requests[role] = sdk.RhythmGenerationRequest(*args, track["drumKitId"], *binding["slots"],
                                                                velocity=velocity)
                else:
                    pc = roots[0]
                    if role == "melody":
                        if index == 0:
                            previous = neighbor(track, at, True)
                        following = neighbor(track, until, False) if until == stop else None
                        offset = PITCH[key["tonic"]["step"]] + int(key["mode"] == "minor")
                        provider = melody_provider(seed + offset + index, previous, following)
                        requests[role] = sdk.MelodyGenerationRequest(*args, 60 + pc, velocity)
                    else:
                        requests[role] = sdk.BassGenerationRequest(*args, 36 + pc, velocity)
                changes.append(dict(track=track["id"], clip=clip["id"], role=role, start=at, end=until))
            if spans is not None:
                for role, req in requests.items():
                    work, last = grouped_part(work, json.loads(work), req, role, until, spans, roots,
                                              provider if role == "melody" else None, LIMIT)
                    if role == "melody":
                        previous = last
            elif len(parts) == 3:
                req = sdk.PhraseGenerationRequest(f"phrase-{at}", **requests)
                candidate = sdk.generate_phrase(work, req, LIMIT, sdk.PhraseProviders(melody=provider))
                work = sdk.materialize_phrase_candidate(work, req, candidate, LIMIT).output.copy_bytes()
                previous = candidate.melody.notes[-1].pitch
            else:
                for role, req in requests.items():
                    generate = getattr(sdk, "generate_" + role)
                    materialize = getattr(sdk, "materialize_" + role + "_candidate")
                    candidate = generate(work, req, LIMIT, provider if role == "melody" else None)
                    work = materialize(work, req, candidate, LIMIT).output.copy_bytes()
                    if role == "melody":
                        previous = candidate.notes[-1].pitch
    require(not bindings, "unused group chord")
    require(not groups, "unused group declarations")
    return dict(request=envelope, changes=changes, resultSha256=sha256(work).hexdigest(),
                score=work.decode("utf8"))
