"""Measure 48 kHz mono region PCM without using the score to choose a period."""
import math
import struct

from ostf_sdk._offline_singing import _HOLD_VOWELS

HALF = 1440


def _period(x, tracking=False, *, short=False):
    # 60 ms centred window. Estimate a lag on averaged 16 kHz samples.
    # Compare centred pairs, so a gliding pitch is sampled near the query.
    if max(x) == min(x):
        return dict(status="flat")
    coarse = [sum(x[i:i+3]) for i in range(0, len(x), 3)]

    def cost(data, lag, width):
        first = (len(data)-width-lag)//2
        return sum((data[i]-data[i+lag])**2 for i in range(first, first+width))

    # Cumulative mean normalized difference. Use the first convincing
    # trough and report ambiguity rather than snapping to a score pitch.
    total = 0
    curve = [1.]
    for lag in range(1, 55 if short else 203):
        value = cost(coarse, lag, 112 if short else 752)
        total += value
        curve.append(value*lag/total if total else 1.)
        if lag > 2 and curve[-2] < .15 and curve[-3] > curve[-2] <= curve[-1]:
            period = lag-1
            break
    else:
        return dict(status="uncertain", reason="weak-periodicity")
    if period < 16 or period > (52 if short else 200):
        return dict(status="uncertain", reason="period-outside-band")
    center = period*3
    # Keep the broad confidence test. A shorter centred refinement avoids
    # averaging away rapid pitch motion while retaining several cycles.
    width = max(960, min(2256, 4*center)) if tracking else 2256
    if short:
        width = 336  # 7 ms in a 12 ms high-register transition window.
    errors = {i: cost(x, i, width) for i in range(center-4, center+5)}
    best = min(errors, key=errors.get)
    if abs(best-center)==4:
        return dict(status="uncertain", reason="unstable-minimum")
    a,b,c = (errors[i] for i in (best-1,best,best+1))
    if a+c <= 2*b:
        return dict(status="uncertain", reason="ambiguous-minimum")
    lag = best+.5*(a-c)/(a-2*b+c)
    hz = 48000/lag
    if not (310 if short else 80) <= hz <= 1000:
        return dict(status="uncertain", reason="period-outside-band")
    return dict(status="estimated", measuredHz=hz, normalizedDifference=curve[period])


def measure_region_pitch(region, voice, frames):
    """Return one observation per absolute frame on an event_plan=True stem."""
    return _measure(region, voice, frames, tracking=False)


def _measure(region, voice, frames, tracking):
    pcm = region["pcm"]
    start, count = pcm["startFrame"], pcm["frameCount"]
    if (pcm["channels"], pcm["rateHz"], pcm["format"]) != (1, 48000, "s16le"):
        raise ValueError("expected mono 48 kHz s16le")
    if voice not in region["stems"] or "events" not in region["stems"][voice]:
        raise ValueError("expected an event plan for this voice")
    stem = region["stems"][voice]
    if len(stem["audio"]) != 2*count:
        raise ValueError("region length mismatch")
    if not 1 <= len(frames) <= 64 or any(type(f) is not int or not start <= f < start+count for f in frames):
        raise ValueError("expected 1 to 64 absolute frames within region")
    rows = []
    for frame in frames:
        row = dict(frame=frame, status="no-event")
        rows.append(row)
        event = next((e for e in stem["events"] if e["startFrame"] <= frame < e["endFrame"]), None)
        if event is None:
            continue
        row.update(eventId=event["eventId"], unitId=event["unitId"], ipa=event["requestedIPA"])
        if event["requestedIPA"] not in _HOLD_VOWELS:
            row.update(status="non-vowel")
            continue
        segment = next((s for s in event["scorePitchSegments"] if s["startFrame"] <= frame < s["endFrame"]), None)
        if segment is None:
            row.update(status="outside-note")
            continue
        left, right = segment["startFrame"], segment["endFrame"]
        cents = segment["firstCents"] + (segment["lastCents"]-segment["firstCents"])*(frame-left)/max(1,right-left-1)
        target = 440*2**((event["noteMidi"]-69+cents/100)/12)
        row.update(targetHz=target)
        if frame-HALF < max(left,start) or frame+HALF > min(right,start+count):
            row.update(status="window-crosses-boundary")
            continue
        samples = struct.unpack_from("<2880h",stem["audio"],2*(frame-start-HALF))
        row.update(_period(samples, tracking))
        if row["status"]=="estimated":
            row["errorCents"] = 1200*math.log2(row["measuredHz"]/target)
    return rows


def _modulation(rows):
    """Fit a constant plus a sinusoid to deviations from authored pitch."""
    valid = [r for r in rows if r["status"]=="estimated"]
    if len(valid) != len(rows):
        return dict(status="incomplete", estimatedCount=len(valid))
    if len({r["eventId"] for r in rows}) != 1:
        return dict(status="multiple-events")
    times = [(r["frame"]-rows[0]["frame"])/48000 for r in rows]
    mean = sum(r["errorCents"] for r in rows)/len(rows)
    y = [r["errorCents"]-mean for r in rows]
    power = sum(v*v for v in y)
    if power < len(rows)*.5**2:
        return dict(status="below-threshold")
    best = None
    for k in range(150, 401):
        rate = k/50
        phase = [math.tau*rate*t for t in times]
        def centered(fn):
            values = [fn(p) for p in phase]
            avg = sum(values)/len(values)
            return [v-avg for v in values]
        c, s = centered(math.cos), centered(math.sin)
        cc, ss = sum(v*v for v in c), sum(v*v for v in s)
        cs = sum(a*b for a,b in zip(c,s))
        cy = sum(a*b for a,b in zip(c,y))
        sy = sum(a*b for a,b in zip(s,y))
        det = cc*ss-cs*cs
        a, b = (ss*cy-cs*sy)/det, (cc*sy-cs*cy)/det
        residual = sum((v-a*x-b*z)**2 for v,x,z in zip(y,c,s))
        if best is None or residual < best[0]:
            best = residual, rate, math.hypot(a,b)
    residual, rate, depth = best
    if rate in (3.,8.) or residual > .2*power:
        return dict(status="uncertain")
    return dict(status="estimated", rateHz=rate, observedPeakCents=depth,
                explainedFraction=1-residual/power)


def measure_region_vibrato(region, voice, first_frame, count=64):
    """Measure residual periodic pitch motion on one vowel, every 20 ms."""
    if type(first_frame) is not int or type(count) is not int or not 41 <= count <= 64:
        raise ValueError("expected an integer first frame and 41 to 64 observations")
    rows = _measure(region, voice, [first_frame+i*960 for i in range(count)], tracking=True)
    return dict(_modulation(rows), observations=rows)


def measure_held_vibrato(region, voice, event_ids, first_frame, count=64):
    """Measure a host-confirmed, same-pitch vowel across contiguous note gates."""
    if (not isinstance(event_ids, (list, tuple)) or not 2 <= len(event_ids) <= 64
            or any(not isinstance(e, str) or not e for e in event_ids)
            or len(set(event_ids)) != len(event_ids)):
        raise ValueError("expected 2 to 64 distinct event IDs")
    stem = region["stems"].get(voice, {})
    events = stem.get("events", [])
    index = next((i for i, e in enumerate(events) if e["eventId"] == event_ids[0]), None)
    if index is None:
        raise ValueError("missing held event")
    group = events[index:index+len(event_ids)]
    if [e["eventId"] for e in group] != list(event_ids):
        raise ValueError("expected ordered adjacent events")
    first = group[0]
    if first["requestedIPA"] not in _HOLD_VOWELS:
        raise ValueError("expected vowel")
    keys = ("unitId", "requestedIPA", "noteMidi", "language")
    previous = first["startFrame"]
    for event in group:
        if (any(event[k] != first[k] for k in keys) or event["startFrame"] != previous
                or event["endFrame"] <= previous or event["noteOffsetFrames"] != 0
                or event["noteEndFrame"] != event["endFrame"] or event["curveId"] is not None):
            raise ValueError("incompatible held event")
        previous = event["endFrame"]
        segments = event["scorePitchSegments"]
        if (len(segments) != 1 or segments[0]["startFrame"] != event["startFrame"]
                or segments[0]["endFrame"] != previous
                or segments[0]["firstCents"] != 0 or segments[0]["lastCents"] != 0):
            raise ValueError("expected complete unbent gates")
    if len({e["resolvedNoteId"] for e in group}) != len(group):
        raise ValueError("expected separate notes")
    # Only the analysis view spans the boundaries. Restore event ownership
    # for each observation and keep the original PCM and plan untouched.
    joined = dict(first, endFrame=previous, scorePitchSegments=[
        dict(first["scorePitchSegments"][0], endFrame=previous)])
    view = dict(region, stems={voice:dict(stem, events=[joined])})
    result = measure_region_vibrato(view, voice, first_frame, count)
    for row in result["observations"]:
        if "eventId" in row:
            owner = next(e for e in group if e["startFrame"] <= row["frame"] < e["endFrame"])
            row.update(eventId=owner["eventId"], noteId=owner["resolvedNoteId"])
    return result


def compare_slide_pitch(reference, performed, voice, left_id, right_id):
    """Compare two (region, audit) takes differing only in vibrato settings.

    Probe a host-confirmed sustained vowel every 5 ms, from -60 to +30 ms.
    The reference must be rendered without vibrato by the caller.
    """
    dry, a = reference
    wet, b = performed
    if (dry["pcm"] != wet["pcm"] or not a.get("sourceSha256")
            or a["sourceSha256"] != b.get("sourceSha256")
            or voice not in a.get("singerBindings", {})
            or a["singerBindings"][voice] != b.get("singerBindings", {}).get(voice)):
        raise ValueError("different score, singer or region")
    shape = dry["pcm"]
    if (shape["rateHz"], shape["channels"], shape["format"]) != (48000, 1, "s16le"):
        raise ValueError("expected mono 48 kHz s16le")
    parts = [r["stems"][voice] for r in (dry,wet)]
    events = parts[0].get("events")
    if not events or events != parts[1].get("events") or any(
            len(p["audio"]) != 2*shape["frameCount"] for p in parts):
        raise ValueError("different phoneme plan or invalid PCM")
    pair = next(((l,r) for l,r in zip(events,events[1:])
                 if l["eventId"]==left_id and r["eventId"]==right_id), None)
    if pair is None:
        raise ValueError("expected adjacent events")
    left,right = pair
    edge = left["endFrame"]
    if (left["requestedIPA"] not in _HOLD_VOWELS or right["startFrame"] != edge
            or any(left[k] != right[k] for k in ("unitId","language","requestedIPA"))
            or left["resolvedNoteId"] == right["resolvedNoteId"]
            or not 1 <= abs(left["noteMidi"]-right["noteMidi"]) <= 4
            or any(e["curveId"] is not None or e["noteOffsetFrames"] != 0
                   or e["endFrame"] != e["noteEndFrame"]
                   or not 65 <= e["noteMidi"] <= 81 for e in pair)):
        raise ValueError("expected an unbent high-register vowel slide")
    origin = shape["startFrame"]
    if (edge-3168 < max(origin,left["startFrame"])
            or edge+1728 > min(origin+shape["frameCount"],right["endFrame"])):
        raise ValueError("insufficient slide context")
    rows = []
    for frame in range(edge-2880,edge+1441,240):
        readings = [_period(struct.unpack_from("<576h", p["audio"], 2*(frame-origin-288)),
                            tracking=True, short=True) for p in parts]
        row = dict(frame=frame, reference=readings[0], performed=readings[1])
        if all(r["status"]=="estimated" for r in readings):
            row["differenceCents"] = 1200*math.log2(readings[1]["measuredHz"]/readings[0]["measuredHz"])
        rows.append(row)
    return dict(boundaryFrame=edge, observations=rows)
