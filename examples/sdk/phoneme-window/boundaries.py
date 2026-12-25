"""Move shared boundaries and isolated lead-ins on a copy of an offline host score."""
import hashlib
import json

from ostf_sdk._offline_singing import _project_score


def adjust_boundaries(raw, changes):
    """Move shared boundaries (v1) isolated onsets (v2) or pre-rest ends (v3) in song ticks."""
    if not isinstance(changes, dict) or type(changes.get("version")) is not int:
        raise ValueError("invalid boundary edits")
    version = changes["version"]
    fields = {"version","sourceSha256","moves"}
    if version >= 2:
        fields.add("startFrame")
        if type(changes.get("startFrame")) is not int:
            raise ValueError("expected fixed PCM origin")
    if (version not in (1,2,3) or set(changes) != fields
            or not isinstance(changes["moves"], list) or not changes["moves"]):
        raise ValueError("invalid boundary edits")
    origin = changes.get("startFrame")
    if changes["sourceSha256"] != hashlib.sha256(raw).hexdigest():
        raise ValueError("stale boundary source")
    score = json.loads(raw)
    before, _ = _project_score(raw, (), origin)
    pairs, originals, lead_ins, releases = {}, {}, {}, {}
    for job in before:
        voice = job["voice"]["id"]
        for event in job["phonemes"]:
            key = voice, event["id"]
            if key in originals:
                raise ValueError("ambiguous event")
            originals[key] = event
        if version >= 2:
            # Require a free onset and an adjacent vowel anchored to this note.
            notes = {note["id"]: note["startTick"] for note in job["notes"]}
            previous = None
            for onset, vowel in zip(job["phonemes"], job["phonemes"][1:]):
                owner = onset["resolvedNoteId"]
                if ((previous is None or previous["end_tick"] < onset["start_tick"])
                        and onset["end_tick"] == vowel["start_tick"] == notes[owner]
                        and vowel["resolvedNoteId"] == owner and onset["unit_id"] == vowel["unit_id"]
                        and all(e["alphabet"] == "ipa" and e["namespace"] is None
                                for e in (onset,vowel))):
                    lead_ins[voice,onset["id"]] = previous
                previous = onset
        if version == 3:
            stops = {n["id"]: n["endTick"] for n in job["notes"]}
            for event, following in zip(job["phonemes"], job["phonemes"][1:]):
                owner = event["resolvedNoteId"]
                if (event["alphabet"] == "ipa" and event["namespace"] is None
                        and event["start_tick"] == notes[owner]
                        and event["end_tick"] <= stops[owner]
                        and owner != following["resolvedNoteId"]
                        and event["end_tick"] < following["start_tick"]):
                    releases[voice,event["id"]] = stops[owner], following["id"]
        for left, right in zip(job["phonemes"], job["phonemes"][1:]):
            if left["end_tick"] == right["start_tick"]:
                pairs[voice,left["id"],right["id"]] = left["end_tick"]
    starts, ends, moved_ends = {}, {}, set()
    for row in changes["moves"]:
        if version == 3 and isinstance(row,dict) and "releaseId" in row:
            if (set(row) != {"voiceId","releaseId","fromTick","toTick"}
                    or any(not isinstance(row[k],str) for k in ("voiceId","releaseId"))
                    or any(type(row[k]) is not int for k in ("fromTick","toTick"))):
                raise ValueError("invalid release move")
            key = row["voiceId"], row["releaseId"]
            if (key not in releases or key in ends
                    or originals[key]["end_tick"] != row["fromTick"]
                    or row["toTick"] > releases[key][0]):
                raise ValueError("missing, stale, duplicate or out-of-note release")
            ends[key] = row["toTick"]
            moved_ends.add(key)
            continue
        if version >= 2 and isinstance(row,dict) and "eventId" in row:
            if (set(row) != {"voiceId","eventId","fromTick","toTick"}
                    or any(not isinstance(row[k],str) for k in ("voiceId","eventId"))
                    or any(type(row[k]) is not int for k in ("fromTick","toTick"))):
                raise ValueError("invalid onset move")
            key = row["voiceId"], row["eventId"]
            if (key not in lead_ins or key in starts
                    or originals[key]["start_tick"] != row["fromTick"]
                    or row["toTick"] < 0):
                raise ValueError("missing, stale, overlapping or duplicate lead-in")
            starts[key] = row["toTick"]
            continue
        if (not isinstance(row,dict) or set(row) != {"voiceId","left","right","fromTick","toTick"}
                or any(not isinstance(row[k],str) for k in ("voiceId","left","right"))
                or any(type(row[k]) is not int for k in ("fromTick","toTick"))):
            raise ValueError("invalid boundary move")
        voice, left, right = row["voiceId"], row["left"], row["right"]
        if pairs.get((voice,left,right)) != row["fromTick"] or (voice,left) in ends:
            raise ValueError("missing, stale or duplicate boundary")
        ends[voice,left] = starts[voice,right] = row["toTick"]

    if any(key in ends for key in starts if key in lead_ins):
        raise ValueError("cannot move the vowel anchor of a lead-in edit")

    # A release and the following pickup may both move past the old release.
    # Check their final positions together, regardless of the order of the moves.
    for key, tick in starts.items():
        previous = lead_ins.get(key)
        if previous is not None and tick <= ends.get((key[0],previous["id"]),previous["end_tick"]):
            raise ValueError("lead-in overlaps or closes rest")
    for key in moved_ends:
        following = key[0], releases[key][1]
        if key in starts or ends[key] >= starts.get(following, originals[following]["start_tick"]):
            raise ValueError("changed vowel anchor or closed rest")

    # Compute all lengths against the original endpoints, independent of edit order.
    for track in score["tracks"]:
        for clip in track["clips"]:
            for perf in clip.get("vocalPerformances", []):
                for event in perf.get("phonemeEvents", []):
                    key = perf["voiceId"], event["id"]
                    if key not in starts and key not in ends:
                        continue
                    original = originals[key]
                    a = starts.get(key, original["start_tick"])
                    b = ends.get(key, original["end_tick"])
                    if b <= a:
                        raise ValueError("collapsed phoneme")
                    event.update(start=a-clip["start"], duration=b-a)
    result = json.dumps(score, ensure_ascii=False, allow_nan=False, separators=(",",":")).encode()
    after, _ = _project_score(result, (), origin)
    report = []
    for old, new in zip(before, after, strict=True):
        if any(old[k] != new[k] for k in ("voice","notes","pitchCurves","alignments","pcm")):
            raise ValueError("changed note or placement")
        voice = old["voice"]["id"]
        for index,(a,b) in enumerate(zip(old["phonemes"],new["phonemes"],strict=True)):
            key = voice, a["id"]
            if (key in starts and key in lead_ins and index
                    and new["phonemes"][index-1]["endFrame"] >= b["startFrame"]):
                raise ValueError("rest collapsed at PCM rate")
            if (a["id"] != b["id"] or a["resolvedNoteId"] != b["resolvedNoteId"]
                    or b["start_tick"] != starts.get(key,a["start_tick"])
                    or b["end_tick"] != ends.get(key,a["end_tick"])
                    or b["startFrame"] >= b["endFrame"]):
                raise ValueError("changed assignment or invalid PCM interval")
            if key in starts:
                report.append(dict(voiceId=voice, eventId=a["id"], fromTick=a["start_tick"],
                                   toTick=b["start_tick"], fromFrame=a["startFrame"],
                                   toFrame=b["startFrame"]))
                if version >= 2:
                    report[-1].update(pcm=new["pcm"])
            if key in moved_ends:
                following = key[0], releases[key][1]
                next_tick = starts.get(following, originals[following]["start_tick"])
                next_frame = next(e["startFrame"] for e in new["phonemes"] if e["id"] == following[1])
                if b["endFrame"] >= next_frame:
                    raise ValueError("rest collapsed at PCM rate")
                report.append(dict(voiceId=voice, releaseId=a["id"], fromTick=a["end_tick"],
                                   toTick=b["end_tick"], fromFrame=a["endFrame"], toFrame=b["endFrame"],
                                   gapTicks=next_tick-b["end_tick"], gapFrames=next_frame-b["endFrame"],
                                   pcm=new["pcm"]))
    if len(report) != len(starts)+len(moved_ends):
        raise ValueError("unresolved boundary")
    return result, report


def frame_boundaries(raw, request, *, tolerance_frames=0):
    """Translate 48 kHz song frames to shared edges, isolated starts or pre-rest releases."""
    from ostf_sdk._offline_singing import _clock
    from xsampa_host import prepare

    fields = {"sourceSha256", "rateHz", "moves"}
    if (not isinstance(request, dict) or set(request) not in (fields, fields | {"startFrame"})
            or ("startFrame" in request and (type(request["startFrame"]) is not int
                                             or request["startFrame"] < 0))
            or type(request["rateHz"]) is not int or request["rateHz"] != 48000
            or not isinstance(request["moves"], list) or not request["moves"]
            or type(tolerance_frames) is not int or tolerance_frames < 0):
        raise ValueError("invalid frame boundary request")
    digest = hashlib.sha256(raw).hexdigest()
    if request["sourceSha256"] != digest:
        raise ValueError("stale frame boundary source")
    data, audit = prepare(raw)
    if data is None:
        raise ValueError("unmapped boundary input: " + audit["diagnostics"][0]["code"])
    score = json.loads(data)
    frame = _clock(score, rate=48000)
    last = score["timeline"].get("duration")
    if type(last) is not int or not 0 < last < 2**53:
        raise ValueError("expected explicit timeline duration")
    origin = request.get("startFrame")
    version = 1 if origin is None else 2
    jobs, _ = _project_score(data, (), origin)
    edges, endpoints = {}, {}
    for job in jobs:
        for event in job["phonemes"]:
            key = job["voice"]["id"], event["id"]
            if key in endpoints:
                raise ValueError("ambiguous frame event")
            endpoints[key] = event
        for left, right in zip(job["phonemes"], job["phonemes"][1:]):
            if left["end_tick"] == right["start_tick"]:
                key = (job["voice"]["id"], left["id"], right["id"])
                if key in edges:
                    raise ValueError("ambiguous boundary pair")
                edges[key] = right["start_tick"]

    def nearest(target):
        if target < 0 or target > frame(last):
            raise ValueError("frame outside timeline")
        lo, hi = 0, last
        while lo < hi:
            mid = (lo+hi)//2
            if frame(mid) < target:
                lo = mid+1
            else:
                hi = mid
        if lo and target-frame(lo-1) < frame(lo)-target:
            lo -= 1
        error = frame(lo)-target
        if abs(error) > tolerance_frames:
            raise ValueError("boundary outside frame tolerance")
        # Never guess between equidistant ticks or ticks sharing a sample.
        if any(0 <= t <= last and abs(frame(t)-target) == abs(error) for t in (lo-1,lo+1)):
            raise ValueError("ambiguous boundary tick")
        return lo, error

    moves, offsets = [], []
    for item in request["moves"]:
        if not isinstance(item, dict):
            raise ValueError("invalid frame boundary move")
        keys = ("left","right")
        if "eventId" in item or "releaseId" in item:
            if origin is None:
                raise ValueError("isolated frame edits require startFrame")
            keys = ("eventId",) if "eventId" in item else ("releaseId",)
        if (set(item) != {"voiceId","fromFrame","toFrame",*keys}
                or any(not isinstance(item[k],str) or not item[k] for k in ("voiceId",*keys))
                or any(type(item[k]) is not int for k in ("fromFrame","toFrame"))):
            raise ValueError("invalid frame boundary move")
        identifiers = {k:item[k] for k in ("voiceId",*keys)}
        if len(keys) == 2:
            tick = edges.get((item["voiceId"], item["left"], item["right"]))
        else:
            release = "releaseId" in item
            if release:
                version = 3
            event = endpoints.get((item["voiceId"], item[keys[0]]), {})
            tick = event.get("end_tick" if release else "start_tick")
        if tick is None or frame(tick) != item["fromFrame"]:
            raise ValueError("missing or stale frame boundary")
        dest, error = nearest(item["toFrame"])
        if dest == tick:
            raise ValueError("unchanged frame boundary")
        moves.append(dict(identifiers, fromTick=tick, toTick=dest))
        offsets.append(dict(item, fromTick=tick, toTick=dest, actualFrame=frame(dest), errorFrames=error))
    # Validate the whole group on the projected IPA copy, including note ownership.
    changes = dict(version=version, sourceSha256=digest, moves=moves)
    if origin is not None:
        changes["startFrame"] = origin
    adjust_boundaries(data, dict(changes, sourceSha256=hashlib.sha256(data).hexdigest()))
    return changes, offsets
