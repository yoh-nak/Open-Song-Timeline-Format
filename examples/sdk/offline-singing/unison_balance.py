"""Band-limited compensation for an aligned, sustained two-voice unison."""
from itertools import accumulate
import math
from statistics import pstdev

from duet_preview import preview as vowel_preview, vowel_mask


class InsufficientEnergy(ValueError):
    """One of the 40 ms windows cannot support a level comparison."""


def held_span(lead, lower):
    """Single lower vowel against one contiguous, same-pitch lead vowel run."""
    if (lead["sourceSha256"] != lower["sourceSha256"] or lead["pcm"] != lower["pcm"]
            or lead["pcm"]["rateHz"] != 48000):
        raise ValueError("expected aligned stems of one 48 kHz score")
    if len(lower["phonemes"]) != 1:
        return None
    p = lower["phonemes"][0]
    start, stop = p["startFrame"], p["endFrame"]
    origin = lower["pcm"]["startFrame"]
    length = lower["pcm"]["frameCount"]
    if stop-start < 48000:
        return None
    pitches = set()
    for job in (lead, lower):
        mask = vowel_mask(job, length)
        if mask[start-origin:stop-origin].count(1) != stop-start:
            return None
        notes = {n["id"]: n for n in job["notes"]}
        cursor = start
        for phone in job["phonemes"]:
            if phone["endFrame"] <= start or phone["startFrame"] >= stop:
                continue
            note = notes[phone["resolvedNoteId"]]
            if (phone["startFrame"] != cursor or phone["symbol"] != p["symbol"]
                    or note["startFrame"] > cursor or note["endFrame"] < phone["endFrame"]):
                return None
            pitches.add(note["midi"])
            cursor = phone["endFrame"]
        if cursor != stop:
            return None
    if len(pitches) != 1:
        return None
    # Preserve attacks and releases in the output but exclude them from ranking.
    return start-origin+24000, stop-origin-12000


def interference(x, y, span, *, output=None):
    levels, offsets = [], []
    for start in range(span[0], span[1]-1919, 480):
        a = x[start:start+1920]
        b = y[start:start+1920]
        xx = sum(v*v for v in a)
        yy = sum(v*v for v in b)
        if output is None:
            power = sum(((u+v)//2)**2 for u, v in zip(a, b, strict=True))
        else:
            power = sum(v*v for v in output[start:start+1920])
        if min(xx, yy, power) < 1920*100**2:
            raise InsufficientEnergy("insufficient joint energy for a phase comparison")
        levels.append(10*math.log10(power/1920))
        offsets.append(10*math.log10(4*power/(xx+yy)))
    return dict(windows=len(levels), spread=max(levels)-min(levels),
                deviation=pstdev(offsets), minimum=min(offsets))


def band_levels(signal, span):
    """Three broad constant-peak bandpass probes with Q=1 at 48 kHz."""
    start, stop = span
    x = signal[start-960:stop]
    powers = []
    for hz in (500, 1500, 3000):
        omega = math.tau*hz/48000
        alpha = math.sin(omega)/2
        c = alpha/(1+alpha)
        a, b = 2*math.cos(omega)/(1+alpha), (1-alpha)/(1+alpha)
        prev = older = energy = 0.
        for i in range(2, len(x)):
            y = c*(x[i]-x[i-2])+a*prev-b*older
            older, prev = prev, y
            if i >= 960:
                energy += y*y
        powers.append(energy)
    return powers


def band_shift(left, right, span, lead_levels, *, output=None):
    # Compare spectral balance at equal total power. Reference each probe
    # to the sum of stem powers so gain alone cannot improve the score.
    lower = band_levels(right, span)
    mixed = output if output is not None else [(x+y)//2 for x, y in zip(left, right, strict=True)]
    combined = band_levels(mixed, span)
    region = slice(*span)
    ref = sum(x*x+y*y for x, y in zip(left[region], right[region]))
    total = sum(x*x for x in mixed[region])
    return [10*math.log10(max(1., z)*ref/(total*max(1., x+y)))
            for x, y, z in zip(lead_levels, lower, combined)]


def _lowpass(signal):
    # Two 29-frame moving averages give a symmetric 57-tap triangular FIR.
    # Align the kernel's center with the input. Edges never enter the output.
    sums = list(accumulate(signal, initial=0))
    running = list(accumulate((b-a for a, b in zip(sums, sums[29:])), initial=0))
    return [0.]*28+[(b-a)/841 for a, b in zip(running, running[29:])]+[0.]*28


def _powers(signal, span):
    return [sum(v*v for v in signal[slice(*span)])]+band_levels(signal, span)


def _fit(signal, span, reference):
    low = _lowpass(signal)
    p, q = _powers(signal, span), _powers(low, span)
    combined = _powers([a+b for a, b in zip(signal, low)], span)
    # Each probe is linear. Its power after adding g times the lowpass
    # is quadratic, so the search needs only three passes through the bank.
    def score(g):
        energy = [a+g*(c-a-b)+g*g*b for a, b, c in zip(p, q, combined)]
        ratios = [max(1., v)/max(1., ref) for v, ref in zip(energy, reference)]
        shift = max(abs(10*math.log10(v/ratios[0])) for v in ratios[1:])
        return shift, abs(g), g, math.sqrt(p[0]/energy[0])

    _, _, gain, scale = min(score(i/200) for i in range(-30, 37))
    out = list(signal)
    start, stop = span
    # Protect the attack and last 220 ms. Reach full strength before the
    # warm-up used by the probes, then return smoothly to the release.
    for i in range(start-2400, stop+1440):
        t = min(1., (i-start+2400)/1440, (stop+1439-i)/1440)
        wet = .5-.5*math.cos(math.pi*t)
        out[i] = round(signal[i]+wet*(scale*(signal[i]+gain*low[i])-signal[i]))
    return out, gain


def balance(left, right, jobs, preview, *, limits=None):
    """Return a guarded PCM preview and its decision for the supplied take."""
    span = held_span(*jobs)
    dry = [(x+y)//2 for x, y in zip(left, right, strict=True)]
    if span is None:
        return dry, dict(mode="ineligible")
    if len(preview) != len(dry) or len(dry) < jobs[0]["pcm"]["frameCount"]:
        raise ValueError("wrong unison preview length")
    return _balance_region(left, right, dry, preview, span, limits)


def _balance_region(left, right, dry, preview, span, limits=None):
    reference = [a+b for a, b in zip(_powers(left, span), _powers(right, span))]

    def metrics(signal):
        result = interference(left, right, span, output=signal)
        power = _powers(signal, span)
        result["bandsDb"] = [10*math.log10(max(1., v)*reference[0]/(power[0]*max(1., ref)))
                             for v, ref in zip(power[1:], reference[1:])]
        result["maxBandDb"] = max(map(abs, result["bandsDb"]))
        return result

    base = metrics(dry)
    guard = base if limits is None else limits

    def acceptable(row):
        return (row["spread"] < guard["spread"] and row["deviation"] < guard["deviation"]
                and row["minimum"] >= guard["minimum"] and row["maxBandDb"] <= guard["maxBandDb"])

    plain = metrics(preview)
    if acceptable(plain):
        return preview, dict(mode="vowels", before=base, after=plain)
    for amount in (1., .75, .5, .25):
        trial = [round(a+amount*(b-a)) for a, b in zip(dry, preview)]
        out, gain = _fit(trial, span, reference)
        if min(out) < -32768 or max(out) > 32767:
            continue
        result = metrics(out)
        if acceptable(result):
            return out, dict(mode="shelf", amount=amount, gain=gain, before=base, after=result)
    return dry, dict(mode="unchanged", before=base, after=base)


def _sustains(job, *, minimum=48000):
    """Index unbent vowels, joining only explicitly aligned continuations."""
    n = job["pcm"]["frameCount"]
    mask = vowel_mask(job, n)
    origin = job["pcm"]["startFrame"]
    notes = {note["id"]: note for note in job["notes"]}
    bent = {curve["targetNoteId"] for curve in job["pitchCurves"]}
    phones = sorted(job["phonemes"], key=lambda p: p["startFrame"])
    links = set()
    for link in job["alignments"]:
        ids = link["note_ids"]
        if link["voice_id"] == job["voice"]["id"] and len(link["unit_ids"]) == 1:
            links.update((link["unit_ids"][0], a, b) for a, b in zip(ids, ids[1:]))
    repeats = set(job["capabilities"].get("reattackEvents", ()))
    repeats.update(job["capabilities"].get("holdAttackEvents", ()))
    runs = []
    last = origin
    result = {}
    for i, phone in enumerate(phones):
        start, end = phone["startFrame"], phone["endFrame"]
        overlap = start < last or (i+1 < len(phones) and phones[i+1]["startFrame"] < end)
        last = max(last, end)
        if overlap or not mask[start-origin]:
            continue
        note = notes[phone["resolvedNoteId"]]
        if note["id"] in bent or start < note["startFrame"] or end > note["endFrame"]:
            continue
        if runs:
            prev = runs[-1][-1]
            prior = notes[prev["resolvedNoteId"]]
            unit = phone["unit_id"]
            if (unit and unit == prev["unit_id"] and phone["symbol"] == prev["symbol"]
                    and start == prev["endFrame"] == prior["endFrame"] == note["startFrame"]
                    and prior["midi"] == note["midi"] and phone["id"] not in repeats
                    and (unit, prior["id"], note["id"]) in links):
                runs[-1].append(phone)
                continue
        runs.append([phone])
    for run in runs:
        first = run[0]
        start, end = first["startFrame"], run[-1]["endFrame"]
        if end-start >= minimum:
            key = start, end, first["symbol"], notes[first["resolvedNoteId"]]["midi"]
            result[key] = [p["id"] for p in run]
    return result


def _recovery_edge(dry, wet, weights, margin):
    """Choose a smooth, monotone crossfade from the outside of one vowel."""
    # dry and wet include 600 frames of context before the edge. Measure
    # 5 ms steps in 15 ms Hann windows, sampled every millisecond.
    window = [math.sin(math.pi*i/720)**2 for i in range(12, 720, 24)]
    def cost(signal):
        # Half-ms power blocks keep the search bounded at 48 kHz.
        power = [sum(v*v for v in signal[i:i+24]) for i in range(0, len(signal), 24)]
        levels = [10*math.log10(max(1., sum(w*p for w, p in zip(window, power[k:k+30]))))
                  for k in range(0, len(power)-29, 2)]
        step = max(abs(p-q) for p, q in zip(levels, levels[5:]))
        variation = sum(abs(p-q) for p, q in zip(levels, levels[1:]))
        return step, variation

    best = cost(wet)
    shape = 1.
    chosen = wet
    for factor in (.33, .5, .7, 1.4, 2., 3.):
        trial = wet.copy()
        for i in range(144, margin):
            t = (i-144)/(margin-144)
            t /= t+factor*(1-t)
            trial[600+i] = round(dry[600+i]+t*t*(3-2*t)*(weights[i]-dry[600+i]))
        step, variation = cost(trial)
        if step <= best[0] and step+.15*variation < best[0]+.15*best[1]:
            best, shape, chosen = (step, variation), factor, trial
    return shape, chosen[600:600+margin]


def _shape_recovery(left, right, a, b, margin, weight, original):
    """Read neighboring audio for metering only. Never move the two boundaries."""
    result = original.copy()
    shapes = []
    for start, direction in ((a, 1), (b-1, -1)):
        indices = [start+direction*i for i in range(-600, margin+600)]
        dry = [(left[i]+right[i])//2 if 0 <= i < len(left) else 0 for i in indices]
        wet = [original[i-a] if a <= i < b else sample for i, sample in zip(indices, dry)]
        weights = [round(weight*left[i]+(1-weight)*right[i]) for i in indices[600:600+margin]]
        shape, edge = _recovery_edge(dry, wet, weights, margin)
        shapes.append(shape)
        for i, value in enumerate(edge):
            result[start-a+direction*i] = value
    return result, shapes


def recover_unison(left, right, jobs):
    """Reweight only persistent destructive interference in short aligned vowels."""
    from duet_preview import _aligned
    _aligned(left, right, jobs)
    out = [(x+y)//2 for x, y in zip(left, right)]
    origin = jobs[0]["pcm"]["startFrame"]
    first, second = (_sustains(job, minimum=4800) for job in jobs)
    regions = []
    for key in sorted(first.keys() & second.keys()):
        start, stop, symbol, midi = key
        if stop-start >= 14400 or len(first[key]) != 1 or len(second[key]) != 1:
            continue
        a, b = start-origin, stop-origin
        x, y, dry = left[a:b], right[a:b], out[a:b]
        n = len(x)
        row = dict(startFrame=start, endFrame=stop, symbol=symbol, midi=midi,
                   phones=[first[key][0], second[key][0]], mode="unchanged", leadWeight=.5)
        regions.append(row)
        # A single quiet period or a fluctuating beat is not a sustained null.
        ratios = []
        for t in range(0, n-959, 480):
            pairs = list(zip(x[t:t+960], y[t:t+960]))
            power = sum(l*l+r*r for l, r in pairs)
            if power < 960*100**2:
                row["mode"] = "insufficient-energy"
                break
            ratios.append(sum((l+r)**2 for l, r in pairs)/power)
        if row["mode"] == "insufficient-energy":
            continue
        if max(ratios) >= .75 or max(ratios)-min(ratios) > .25:
            continue
        # A deeper null needs a slower crossfade. Preserve the outer
        # 3 ms and measure only the constant-weight interior.
        depth = min(1., max(0., (.4-min(ratios))/.35))
        margin = min(n//3, 960+round(1200*depth))
        span = (margin, n-margin)
        row["marginFrames"] = margin
        lead = band_levels(x, span)
        ref = sum(l*l+r*r for l, r in zip(x[margin:-margin], y[margin:-margin]))
        if not ref or not any(dry[margin:-margin]):
            row["mode"] = "null"
            continue

        def metrics(signal):
            power = sum(v*v for v in signal[margin:-margin])
            if not power:
                return None
            db = 10*math.log10(4*power/ref)
            bands = band_shift(x, y, span, lead, output=signal)
            return db, max(map(abs, bands))

        before, shift = metrics(dry)
        row.update(beforeDb=before, beforeBandDb=shift)
        best = abs(before)+shift
        for percent in (40, 60, 35, 65, 30, 70, 25, 75, 20, 80):
            weight = percent/100
            candidate = dry.copy()
            for i in range(144, n-144):
                t = min(1., (min(i, n-1-i)-144)/(margin-144))
                wet = round(weight*x[i]+(1-weight)*y[i])
                candidate[i] = round(dry[i]+t*t*(3-2*t)*(wet-dry[i]))
            result = metrics(candidate)
            if result is None:
                continue
            db, band = result
            cost = abs(db)+band
            if db <= before or db > 0 or band > shift or cost >= best:
                continue
            best = cost
            out[a:b] = candidate
            row.update(mode="recover", leadWeight=weight, afterDb=db, afterBandDb=band)
        if row["mode"] == "recover":
            tuned, shapes = _shape_recovery(left, right, a, b, margin, row["leadWeight"], out[a:b])
            # The band filters warm up in the leading crossfade.
            _, band = metrics(tuned)
            if band <= shift:
                out[a:b] = tuned
                row.update(edgeShapes=shapes, afterBandDb=band)
    return out, dict(format="unison-recovery-preview/1", regions=regions)


def short_balance(left, right, jobs):
    """Trim constructive overlap in short, isolated, same-pitch vowel pairs."""
    lead, lower = jobs
    shape = lead["pcm"]
    if (shape != lower["pcm"] or shape["rateHz"] != 48000
            or lead["sourceSha256"] != lower["sourceSha256"]
            or len(left) != len(right) or len(left) < shape["frameCount"]):
        raise ValueError("expected aligned 48 kHz stems from one score")
    out = [(x+y)//2 for x, y in zip(left, right)]
    first, second = (_sustains(j, minimum=0) for j in jobs)
    regions = []
    for key in sorted(first.keys() & second.keys()):
        start, stop, symbol, midi = key
        length = stop-start
        if not 1920 < length < 14400 or len(first[key]) != 1 or len(second[key]) != 1:
            continue
        a, b = start-shape["startFrame"], stop-shape["startFrame"]
        power = sum(left[i]**2+right[i]**2 for i in range(a, b))
        combined = sum((left[i]+right[i])**2 for i in range(a, b))
        row = dict(startFrame=start, endFrame=stop, symbol=symbol, midi=midi,
                   phones=[first[key][0], second[key][0]], trimDb=0.)
        regions.append(row)
        if power < (b-a)*100**2:
            row["mode"] = "insufficient-energy"
            continue
        # Measure against incoherent power, before the fixed two-stem divisor.
        ratio = combined/power
        row["powerRatio"] = ratio
        if ratio <= .5:
            row["mode"] = "cancellation"
            continue
        # Fade the correction at the duration limits (40–55 and 240–300 ms).
        room = min(1., (length-1920)/720, (14400-length)/2880)
        depth = room*room*(3-2*room)*min(1.8, max(0., 10*math.log10(ratio)-1.))
        if not depth:
            row["mode"] = "unchanged"
            continue
        row.update(mode="trim", trimDb=depth)
        # Keep the first and last 3 ms dry. Ease over the next 12 ms.
        for i in range(a+144, b-144):
            t = min(1., (min(i-a, b-1-i)-144)/576)
            out[i] = round(out[i]*10**(-depth*t*t*(3-2*t)/20))
    return out, dict(format="short-unison-preview/1", regions=regions)


def _linked_entries(job):
    from duet_preview import _anticipations
    origin = job["pcm"]["startFrame"]
    gates = _anticipations(job, ("m", "n"))
    vowels = {key[0]: key for key in _sustains(job, minimum=3840)}
    phones = sorted(job["phonemes"], key=lambda p: p["startFrame"])
    entries = set()
    for prev, nasal in zip(phones, phones[1:]):
        a, b = nasal["startFrame"], nasal["endFrame"]
        end = prev["endFrame"]
        if (0 < a-end <= 2880 and 1920 <= b-a <= 5760
                and (a-origin, b-origin, nasal["symbol"]) in gates
                and b in vowels and vowels[b][1]-b < 14400):
            entries.add((end, a, nasal["symbol"], *vowels[b]))
    return entries


def _pickup_release(samples, end, limit, depth):
    """Return the trim during a measured fall, without reading the next phone."""
    # Inspect the last 15 ms windows, 2 ms apart. Keep the original long
    # release for a level ending or a dip that recovers before the boundary.
    weights = [1-math.cos(math.tau*i/720) for i in range(720)]
    powers = []
    for offset in range(384, limit+1, 96):
        start = end-offset-360
        powers.append(sum(w*x*x for w, x in zip(weights, samples[start:start+720])))
    peak = max(powers)
    if peak < 720*100**2:
        return limit
    drops = [10*math.log10(peak/max(1., p)) for p in powers]
    # Estimate the length of the final decline only. A smooth threshold
    # avoids jumping by a whole window when a singer's gain changes slightly.
    # Start 4 ms ahead of the decline to ease into it without deepening
    # the trough at the consonant. The nearest window is 8 ms from end.
    duration = 384+192
    lowest = math.inf
    for drop in drops:
        lowest = min(drop, lowest)
        duration += 96*min(1., lowest/.5)
    strength = min(1., max(0., (drops[0]-depth)/.75))
    strength = strength*strength*(3-2*strength)
    return round(limit+strength*(min(limit, max(576, duration))-limit))


def linked_balance(left, right, jobs):
    """Keep a common gain across the nasal and vowel of a reinforced pickup."""
    out, report = sustain_level(left, right, jobs)
    origin = jobs[0]["pcm"]["startFrame"]
    ends = {r["endFrame"] for r in report["regions"] if r["mode"] in ("unchanged", "lift")}
    report.update(format="linked-unison-preview/1", pickups=[])
    first, second = map(_linked_entries, jobs)
    for end, start, nasal, vowel, stop, symbol, midi in sorted(first & second):
        if end not in ends:
            continue
        a, b, c = start-origin, vowel-origin, stop-origin
        row = dict(previousEndFrame=end, startFrame=start, vowelFrame=vowel, endFrame=stop,
                   nasal=nasal, symbol=symbol, midi=midi, trimDb=0., mode="unchanged")
        report["pickups"].append(row)
        # Require constructive overlap throughout both sounds, including the
        # last window. A momentary peak cannot trigger a syllable-wide trim.
        floor = math.inf
        for t in [*range(a, c-1920, 480), c-1920]:
            xx = sum(x*x for x in left[t:t+1920])
            yy = sum(y*y for y in right[t:t+1920])
            mixed = sum(x*x for x in out[t:t+1920])
            if min(xx, yy, mixed) < 1920*100**2:
                row["mode"] = "insufficient-energy"
                break
            floor = min(floor, 10*math.log10(4*mixed/(xx+yy)))
        else:
            row["minimumDb"] = floor
            depth = min(1.5, floor-1.)
            if depth <= 0:
                continue
            release = _pickup_release(out, c, min(2880, (c-b)//2), depth)
            row.update(mode="trim", trimDb=depth, releaseFrames=release)
            for i in range(a, c):
                t = min(1., (i-a)/720, (c-1-i)/release)
                out[i] = round(out[i]*10**(-depth*t*t*(3-2*t)/20))
    return out, report


def held_unison(left, right, jobs):
    """Choose one blend for a beating long vowel that releases into silence."""
    from duet_preview import _aligned
    _aligned(left, right, jobs)
    out = [(x+y)//2 for x, y in zip(left, right)]
    origin = jobs[0]["pcm"]["startFrame"]
    first, second = map(_sustains, jobs)
    regions = []
    for key in sorted(first.keys() & second.keys()):
        start, stop, symbol, midi = key
        a, b = start-origin, stop-origin
        row = dict(startFrame=start, endFrame=stop, symbol=symbol, midi=midi,
                   eventGroups=[first[key], second[key]], mode="unchanged", leadWeight=.5)
        regions.append(row)
        # A constant blend can extend through the release only when both
        # stems actually reach zero before at least 10 ms of written space.
        if (b+480 > len(out) or any(any(stem[b-1:b+480]) for stem in (left, right))
                or any(stop <= p["startFrame"] < stop+480 for job in jobs for p in job["phonemes"])):
            row["mode"] = "no-silent-release"
            continue
        x, y, dry = left[a:b], right[a:b], out[a:b]
        span = (4800, b-a)
        try:
            before = interference(x, y, span, output=dry)
        except InsufficientEnergy:
            row["mode"] = "insufficient-energy"
            continue
        row["before"] = before
        if before["minimum"] > -6 or before["deviation"] < 1:
            continue
        lead = band_levels(x, span)

        def colour(signal):
            return max(map(abs, band_shift(x, y, span, lead, output=signal)))

        initial = colour(dry)
        row["beforeBandDb"] = initial
        best = None
        # Preserve the articulation, then crossfade over 80 ms. Do not
        # chase the vibrato cycle with a moving gain or retime either stem.
        bias = min(.25, .15+(-6-before["minimum"])*.05)
        for weight in (.5-bias, .5+bias):
            wet = dry.copy()
            for i in range(960, len(wet)):
                t = min(1., (i-960)/3840)
                blend = weight*x[i]+(1-weight)*y[i]
                wet[i] = round(dry[i]+t*t*(3-2*t)*(blend-dry[i]))
            try:
                after = interference(x, y, span, output=wet)
            except InsufficientEnergy:
                continue
            if (after["minimum"] < before["minimum"]+2 or after["deviation"] >= before["deviation"]
                    or after["spread"] >= before["spread"]):
                continue
            shift = colour(wet)
            if shift >= initial or (best and shift >= best[0]):
                continue
            best = shift, weight, wet, after
        if best:
            shift, weight, wet, after = best
            out[a:b] = wet
            row.update(mode="blend", leadWeight=weight, afterBandDb=shift, after=after)
    return out, dict(format="held-unison-preview/1", regions=regions)


def _held_attack(signal):
    # Compare adjacent 5 ms steps in overlapping 15 ms Hann windows.
    weights = [math.sin(math.pi*i/720)**2 for i in range(720)]
    levels = []
    for center in range(720, 5281, 48):
        power = sum(w*v*v for w, v in zip(weights, signal[center-360:center+360]))
        levels.append(10*math.log10(max(1., power)))
    return max(abs(p-q) for p, q in zip(levels, levels[5:]))


def held_detail(left, right, jobs):
    """Keep more of both singers' upper harmonics in a recovered long vowel."""
    out, report = held_unison(left, right, jobs)
    report["format"] = "held-detail-preview/1"
    origin = jobs[0]["pcm"]["startFrame"]
    for row in report["regions"]:
        if row["mode"] != "blend":
            continue
        a, b = row["startFrame"]-origin, row["endFrame"]-origin
        x, y, plain = left[a:b], right[a:b], out[a:b]
        bias = row["leadWeight"]-.5
        side = [l-r for l, r in zip(x, y)]
        low = _lowpass(side)
        trial = plain.copy()
        # Keep the original bass balance. Reduce the bias on the residual
        # above the centered FIR. Restore the original release before the
        # kernel reaches the gate, without borrowing any consonant samples.
        for i in range(960, len(trial)-28):
            t = min(1., (i-960)/3840)
            fade = min(1., (len(trial)-29-i)/480)
            residual = (side[i]-low[i])*fade*fade*(3-2*fade)
            target = (x[i]+y[i])*.5+bias*(side[i]-.35*residual)
            dry = (x[i]+y[i])//2
            trial[i] = round(dry+(t*t*(3-2*t))**.65*(target-dry))
        if min(trial) < -32768 or max(trial) > 32767:
            continue
        span = (4800, b-a)
        try:
            result = interference(x, y, span, output=trial)
        except InsufficientEnergy:
            continue
        # Do not trade away more than 0.6 dB of the recovered floor.
        before = row["before"]
        if (result["minimum"] < max(before["minimum"]+2, row["after"]["minimum"]-.6)
                or result["deviation"] >= before["deviation"] or result["spread"] >= before["spread"]):
            continue

        def colour(samples, region):
            return max(map(abs, band_shift(x, y, region, band_levels(x, region), output=samples)))

        shift = colour(trial, span)
        attack = (960, 4800)
        old_band, new_band = (colour(z, attack) for z in (plain, trial))
        old_step, new_step = map(_held_attack, (plain, trial))
        if shift >= row["afterBandDb"] or new_band >= old_band or old_step-new_step < .02:
            continue
        out[a:b] = trial
        row.update(mode="detail", residualLeadWeight=.5+.65*bias,
                   blend=row["after"], blendBandDb=row["afterBandDb"], after=result,
                   afterBandDb=shift, attackStepDb=[old_step, new_step], attackBandDb=[old_band, new_band])
    return out, report


def sustain_level(left, right, jobs):
    """Apply one gain per aligned vowel, keeping the phase and blend fixed."""
    from duet_preview import _aligned
    _aligned(left, right, jobs)
    out = [(x+y)//2 for x, y in zip(left, right)]
    origin = jobs[0]["pcm"]["startFrame"]
    first, second = (_sustains(job, minimum=14400) for job in jobs)
    regions = []
    for key in sorted(first.keys() & second.keys()):
        start, stop, symbol, midi = key
        a, b = start-origin, stop-origin
        row = dict(startFrame=start, endFrame=stop, symbol=symbol, midi=midi,
                   eventGroups=[first[key], second[key]], mode="unchanged", gainDb=0.)
        regions.append(row)
        # Keep the changing attack and breath tail out of the estimate.
        # Require both parts in every window. Never amplify a deep null.
        offsets = []
        for t in range(a+4800, b-4800-1920+1, 480):
            xx = sum(x*x for x in left[t:t+1920])
            yy = sum(y*y for y in right[t:t+1920])
            mixed = sum(v*v for v in out[t:t+1920])
            if min(xx, yy, mixed) < 1920*100**2:
                row["mode"] = "insufficient-energy"
                break
            offsets.append(10*math.log10(4*mixed/(xx+yy)))
        if row["mode"] == "insufficient-energy":
            continue
        offsets.sort()
        upper = offsets[math.ceil(.8*len(offsets))-1]
        row.update(windows=len(offsets), upperDb=upper, minimumDb=offsets[0])
        if offsets[0] < -6:
            row["mode"] = "deep-cancellation"
            continue
        # A passing dip cannot trigger a boost. Taper short gates near
        # 300 ms and leave at least 0.2 dB below the reference at P80.
        room = min(1., (b-a-14400)/4800, (offsets[0]+6)/2)
        peak = max(map(abs, out[a:b]))
        headroom = 20*math.log10(32767/peak)
        gain = room*room*(3-2*room)*min(2., -upper-.2, headroom)
        if gain <= 0:
            continue
        row.update(mode="lift", gainDb=gain)
        for i in range(a+960, b-960):
            t = min(1., (min(i-a, b-1-i)-960)/3840)
            out[i] = round(out[i]*10**(gain*t*t*(3-2*t)/20))
    return out, dict(format="sustain-level-preview/1", regions=regions)


def phrase_balance(left, right, jobs):
    """Apply independent decisions to matching vowels inside a connected duet."""
    lead, lower = jobs
    shape = lead["pcm"]
    if (shape != lower["pcm"] or shape["rateHz"] != 48000
            or lead["sourceSha256"] != lower["sourceSha256"]
            or len(left) != len(right) or len(left) < shape["frameCount"]):
        raise ValueError("expected aligned 48 kHz stems from one score")
    out = [(x+y)//2 for x, y in zip(left, right)]
    first, second = map(_sustains, jobs)
    regions = []
    for key in sorted(first.keys() & second.keys()):
        start, stop, symbol, midi = key
        a, b = start-shape["startFrame"], stop-shape["startFrame"]
        x, y, dry = left[a:b], right[a:b], out[a:b]
        mask = bytearray([1])*(b-a)
        wet = vowel_preview(x, y, masks=(mask, mask))
        # Preserve the first 80 ms of the vowel, then ease in over 20 ms.
        wet[:3840] = dry[:3840]
        for i in range(3840, 4800):
            weight = .5-.5*math.cos(math.pi*(i-3840)/960)
            wet[i] = round(dry[i]+weight*(wet[i]-dry[i]))
        try:
            out[a:b], row = _balance_region(x, y, dry, wet, (24000, b-a-12000))
        except InsufficientEnergy:
            row = dict(mode="insufficient-energy")
        groups = [first[key], second[key]]
        if any(len(group) > 1 for group in groups):
            row["eventGroups"] = groups
        regions.append(dict(row, startFrame=start, endFrame=stop, symbol=symbol,
                            midi=midi, eventIds=[group[0] for group in groups]))
    return out, dict(mode="phrase", regions=regions)
