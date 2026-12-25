"""Live checks on the same 960 PPQ clock. No conversion between Core editions."""
import argparse
from dataclasses import asdict
import json

import capability_routes as cr
import check_route_timing as lite
from compare_route_timing import delayed_reader
from route_priorities import observations, order_queue, witness

NOTES = "org.ostf.sdk.core-note-window.v1"
MIDI = "org.ostf.sdk.core-midi-event-window.v1"
LINK = "local.explicit-midi-target/1"
FIXTURE = cr.ROOT / "sdk/fixtures/core-midi-event-window.json"


def expected(clip, window):
    """Independent projection for the authored single-clip cases only."""
    left, right = window
    base = clip["start"]
    notes, points = [], []
    for note in clip["notes"]:
        start = base + note["start"]
        end = start + note["duration"]
        if max(start, left) < min(end, right):
            notes.append([note["id"], start, end, note["pitch"], note.get("velocity")])
    for event in clip["midiEvents"]:
        tick = base + event["start"]
        if left <= tick < right:
            points.append(dict(event, startTick=tick))
    points.sort(key=lambda e: (e["startTick"], e.get("order", 0)))
    return notes, points


def message(row):
    data = {k: v for k, v in asdict(row).items() if v is not None}
    data["startTick"] = data.pop("start_tick")
    data["start"] = data.pop("clip_offset_tick")
    if "target_note_id" in data:
        data["targetNoteId"] = data.pop("target_note_id")
    return data


def targets(notes, points):
    # These fixture targets are active within the selected window. No inference by pitch.
    by_id = {row[0]: row[1:3] for row in notes}
    return [[p["id"], p["targetNoteId"], by_id.get(p["targetNoteId"])]
            for p in points if "targetNoteId" in p]


def compare_rows(feature, wanted, actual):
    for index in range(max(len(wanted), len(actual))):
        before = wanted[index] if index < len(wanted) else None
        after = actual[index] if index < len(actual) else None
        if json.dumps(before, sort_keys=True) != json.dumps(after, sort_keys=True):
            row = before if before is not None else after
            issue = "count" if len(wanted) != len(actual) else "gate-or-target"
            if feature == MIDI and issue != "count":
                issue = next(k for k in sorted(before.keys() | after.keys())
                             if json.dumps(before.get(k)) != json.dumps(after.get(k)))
            return dict(feature=feature, phase="difference", issue=issue, index=index,
                        id=row["id"] if feature == MIDI else row[0], expected=before, observed=after)


def core_audit(inject=False):
    fixture = json.loads(FIXTURE.read_bytes())
    source = (cr.ROOT / fixture["source"]).read_bytes()
    score = json.loads(source)
    if (score["format"], score["version"], score["ppq"]) != ("OSTF", "6.0.0", 960):
        raise ValueError("unsupported clock or edition")
    track_id, clip_id = fixture["trackId"], fixture["clipId"]
    track, = [t for t in score["tracks"] if t["id"] == track_id]
    clip, = [c for c in track["clips"] if c["id"] == clip_id]
    original = clip["midiEvents"]
    cases = []
    expected_links = 0
    for case in fixture["windows"]:
        clip["midiEvents"] = case.get("events", original)
        data = json.dumps(score).encode() if "events" in case else source
        window = case["range"]
        notes, points = expected(clip, window)
        if [[e["id"], e["startTick"]] for e in points] != case["points"]:
            raise ValueError("oracle disagrees with authored MIDI points")
        links = targets(notes, points)
        expected_links += len(links)
        if any(gate is None for _, _, gate in links):
            raise ValueError("fixture target outside supported scope")
        findings = []
        got_notes = got_points = None
        try:
            rows = cr.sdk.read_core_note_window(data, *window, len(data), 2000, track_id, clip_id)
            got_notes = [[r.id, r.start_tick, r.end_tick, r.pitch, r.velocity] for r in rows]
        except cr.sdk.SdkError as exc:
            findings.append(dict(feature=NOTES, phase="execute", issue=exc.diagnostic.code, id=None))
        try:
            got_points = [message(r) for r in cr.sdk.read_core_midi_event_window(
                data, track_id, clip_id, *window, len(data), 2000)]
        except cr.sdk.SdkError as exc:
            findings.append(dict(feature=MIDI, phase="execute", issue=exc.diagnostic.code, id=None))
        if inject and got_points:
            for event in got_points:
                event["startTick"] += 1
        got_links = targets(got_notes, got_points) if got_notes is not None and got_points is not None else None
        for feature, wanted, actual in ((NOTES, notes, got_notes), (MIDI, points, got_points),
                                         (LINK, links, got_links)):
            if actual is not None:
                mismatch = compare_rows(feature, wanted, actual)
                if mismatch:
                    findings.append(mismatch)
        cases.append(dict(name=case["name"], window=window, inputSha256=cr.digest(data),
                          messages=None if got_points is None else len(got_points),
                          notes=None if got_notes is None else len(got_notes),
                          links=None if got_links is None else len(got_links), findings=findings))
    if not expected_links:
        raise ValueError("missing cross-check cases")
    return dict(file=fixture["source"], sha256=cr.digest(source), cases=cases,
                passed=not any(c["findings"] for c in cases))


def audit(inject=False):
    core = core_audit(inject)
    timing = lite.audit(overrides={cr.LOCAL[-1].feature: delayed_reader} if inject else None)
    groups = {}
    for kind, example in observations(timing):
        groups.setdefault(kind, {}).setdefault(witness(example), example)
    for case in core["cases"]:
        for finding in case["findings"]:
            kind = (finding["feature"], finding["phase"], finding["issue"])
            groups.setdefault(kind, {}).setdefault((core["sha256"], case["inputSha256"], finding["id"]),
                                                    dict(case=case["name"], window=case["window"],
                                                         inputSha256=case["inputSha256"], finding=finding))
    queue = []
    for (feature, phase, issue), evidence in groups.items():
        queue.append(dict(feature=feature, phase=phase, issue=issue,
                          variant="synthetic" if inject else "sdk",
                          distinctScores=len({key[0] for key in evidence}),
                          distinctFirstEvents=sum(k[2] is not None for k in evidence),
                          examples=list(evidence.values())))
    order_queue(queue)
    return dict(contract="local-cross-check/1", synthetic=inject, reviewOnly=True,
                core=core, liteCheckpoints=timing["checkpoints"], candidateReview=queue,
                implementation=timing["implementation"], profileSha256=timing["profileSha256"],
                passed=core["passed"] and timing["passed"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inject", action="store_true", help="simulate a late Lite onset and MIDI message")
    report = audit(parser.parse_args().inject)
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["passed"] else 1)
