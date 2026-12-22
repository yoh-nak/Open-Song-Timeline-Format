"""Source-tree recognition review 0.2 and opt-in 0.3/0.4/0.5. An engine proposes, a host approves."""
from hashlib import sha256
import re
import sys

import bridge
from bridge import dump, fields, number, parse, read, require

PROFILE = "ostf.score-recognition/0.2"
PAIR_PROFILE = "ostf.score-recognition/0.3"
REST_PROFILE = "ostf.score-recognition/0.4"
MIXED_PROFILE = "ostf.score-recognition/0.5"
SIGNATURES = {"electronic-pdf": b"%PDF-", "scan-pdf": b"%PDF-",
              "scan-png": b"\x89PNG\r\n\x1a\n"}
HEADER = {"layout": "single-system", "meter": "4/4", "key": "0"}
PER_BAR = {"measure": "complete", "voice": "single", "beam": "none", "repeat": "none"}


def rhythm_choice(value, path):
    if type(value) is dict and value.get("kind") == "eighthPair":
        fields(value, "kind notes", path)
        require(type(value["notes"]) is list and len(value["notes"]) == 2, path)
        for note in value["notes"]:
            bridge.choice(note, path)
            require(note["kind"] == "note", path)
    else:
        bridge.choice(value, path)


def rest_choice(value, path):
    if type(value) is dict and value.get("kind") == "longRest":
        fields(value, "kind value startBeat", path)
        start = value["startBeat"]
        require(type(start) is int and ((value["value"] == "half" and start in (1,3))
                or (value["value"] == "whole" and start == 1)), path)
        return
    rhythm_choice(value, path)


def mixed_choice(value, path):
    if type(value) is dict and value.get("kind") == "mixedEighths":
        fields(value, "kind notes", path)
        notes = value["notes"]
        require(type(notes) is list and len(notes) == 2, path)
        for event in notes:
            bridge.choice(event, path)
        require({event["kind"] for event in notes} == {"note","rest"}, path)
        return
    rest_choice(value, path)


def rest_conflicts(items, diagnostics, bars):
    by_id = {item["id"]:item for item in items}
    for n in range(1,bars+1):
        beats = [by_id[f"m{n}b{i}"] for i in range(1,5)]
        conflicts = set()
        for index, beat in enumerate(beats):
            value = beat["effective"]
            if not value or value["kind"] != "longRest":
                continue
            start = value["startBeat"]-1
            covered = range(start,start+(2 if value["value"]=="half" else 4))
            if index not in covered:
                conflicts.add(index)
            else:
                conflicts.update(j for j in covered if beats[j]["effective"] != value)
        for index in sorted(conflicts):
            item = beats[index]
            if not item["needsReview"]:
                item["needsReview"] = True
                diagnostics.append(dict(id=item["id"],page=1,box=item["box"],category="event",
                                        code="event.rest-conflict",blocking=True,supported=None))


def request(source, kind, bars, *, pairs=False, long_rests=False, mixed=False):
    require(kind in SIGNATURES and type(source) is bytes and len(source) <= 16 << 20
            and source.startswith(SIGNATURES[kind]), "source type")
    require(type(bars) is int and 1 <= bars <= 16, "bars")
    profile = MIXED_PROFILE if mixed else REST_PROFILE if long_rests else PAIR_PROFILE if pairs else PROFILE
    return dict(profile=profile, sourceType=kind, sha256=sha256(source).hexdigest(),
                page=1, bars=bars)


def structure(bars):
    yield from HEADER.items()
    for i in range(1, bars+1):
        for category, supported in PER_BAR.items():
            yield f"m{i}.{category}", supported


def review(req, raw, fixes=None):
    result = parse(raw)
    fields(result, "request engine version cells marks", "result")
    require(dump(result["request"]) == dump(req), "stale source")
    bars = req["bars"]
    mixed = req["profile"] == MIXED_PROFILE
    long_rests = mixed or req["profile"] == REST_PROFILE
    pairs = long_rests or req["profile"] == PAIR_PROFILE
    check = mixed_choice if mixed else rest_choice if long_rests else rhythm_choice if pairs else bridge.choice
    bridge._validate_cells(bars, result, check)
    marks = result["marks"]
    expected = dict(structure(bars))
    require(type(marks) is dict and marks.keys() == expected.keys(), "structural coverage")
    digest = sha256(raw).hexdigest()
    edits = {}
    if fixes is not None:
        fields(fixes, "resultSha256 edits", "fixes")
        require(fixes["resultSha256"] == digest, "stale fixes")
        edits = fixes["edits"]
    ids = set(marks) | {c["id"] for c in result["cells"]}
    require(type(edits) is dict and edits.keys() <= ids, "edit IDs")
    diagnostics, items, events = [], [], {}

    def assess(key, item, supported=None):
        options = item["choices"]
        category = key.split(".")[-1] if supported else "event"
        if supported:
            fields(item, "page box confidence choices", key)
            box = item["box"]
            require(type(item["page"]) is int and item["page"] == 1
                    and type(box) is list and len(box) == 4 and all(map(number, box))
                    and box[0] < box[2] and box[1] < box[3]
                    and number(item["confidence"]), key + ".location")
            require(type(options) is list and len(options) <= 8
                    and all(type(x) is str and re.fullmatch(r"[A-Za-z0-9/+.:-]{1,48}", x)
                            for x in options) and len(set(options)) == len(options), key)
        value = options[0] if len(options) == 1 else None
        reason = None
        if key in edits:
            value = edits[key]
            if supported:
                require(type(value) is str and re.fullmatch(r"[A-Za-z0-9/+.:-]{1,48}", value), key)
            else:
                check(value, key)
        elif not options:
            reason = "unread"
        elif len(options) > 1:
            reason = "ambiguous"
        elif item["confidence"] < .8:
            reason = "low-confidence"
        pair_beam = pairs and category == "beam" and value in ("pair-b1","pair-b2","pair-b3","pair-b4")
        if supported and value is not None and value != supported and not pair_beam:
            reason = "unsupported"
        location = dict(id=key, category=category, page=item["page"], box=item["box"])
        items.append(dict(**location, choices=options, confidence=item["confidence"],
                          effective=value, corrected=key in edits, needsReview=bool(reason)))
        if reason:
            diagnostics.append(dict(**location, code=category+"."+reason,
                                    blocking=True, supported=supported))
        elif not supported and key in edits:
            events[key] = value

    for key, supported in expected.items():
        require(type(marks[key]) is dict and "choices" in marks[key], key)
        assess(key, marks[key], supported)
    for cell in result["cells"]:
        assess(cell["id"], cell)
    if pairs:
        by_id = {item["id"]:item for item in items}
        for n in range(1, bars+1):
            beam = by_id[f"m{n}.beam"]
            beats = [by_id[f"m{n}b{i}"] for i in range(1,5)]
            if beam["needsReview"] or any(b["needsReview"] for b in beats):
                continue
            found = [f"pair-b{i}" for i,b in enumerate(beats,1)
                     if b["effective"]["kind"] == "eighthPair"]
            expected_pairs = [] if beam["effective"] == "none" else [beam["effective"]]
            if found != expected_pairs:
                beam["needsReview"] = True
                diagnostics.append(dict(id=beam["id"], page=1, box=beam["box"], category="beam",
                                        code="beam.rhythm-conflict", blocking=True, supported=None))
    if long_rests:
        rest_conflicts(items, diagnostics, bars)
    report = dict(request=req, engine=result["engine"], version=result["version"],
                  resultSha256=digest, items=items, diagnostics=diagnostics,
                  canStage=not diagnostics, candidate=None)
    data = None
    if not diagnostics:
        pending = [c["id"] for c in result["cells"] if len(c["choices"]) != 1]
        summary, data = bridge._convert(bars, raw, result, pending, events, check)
        report["candidate"] = {k: summary[k] for k in ("rows", "candidateSha256", "bpmDefault", "omitted")}
    return report, data


def main(op, path, kind, bars, *files, pairs=False, long_rests=False, mixed=False):
    require(op in ("request", "inspect", "correct", "stage")
            and len(files) == ("request", "inspect", "correct", "stage").index(op), "arguments")
    req = request(read(path, 16 << 20), kind, int(bars), pairs=pairs, long_rests=long_rests, mixed=mixed)
    if op == "request":
        print(dump(req))
        return
    report, data = review(req, read(files[0]), parse(read(files[1])) if len(files)>1 else None)
    if op == "stage":
        require(data is not None, "blocked review")
        require(dump(report) == dump(parse(read(files[2]))), "stale approval")
        sys.stdout.buffer.write(data)
    else:
        print(dump(report))


if __name__ == "__main__":
    try:
        require(len(sys.argv) >= 5, "operation source sourceType bars [result [fixes [approval]]]")
        use_pairs = sys.argv[1] == "--eighth-pairs"
        use_rests = sys.argv[1] == "--long-rests"
        use_mixed = sys.argv[1] == "--mixed-eighths"
        require(not (use_pairs or use_rests or use_mixed) or len(sys.argv) >= 6, "missing arguments")
        main(*sys.argv[2 if use_pairs or use_rests or use_mixed else 1:], pairs=use_pairs, long_rests=use_rests, mixed=use_mixed)
    except (ValueError, OSError, RecursionError) as exc:
        sys.exit(str(exc))
