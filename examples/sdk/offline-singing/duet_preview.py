"""Optional two-stem listening preview for aligned 48 kHz mono s16 WAVs."""
import argparse
import json
import math
from pathlib import Path
import struct
import wave

RATE = 48000


def read_stem(path):
    with wave.open(str(path), "rb") as stream:
        if stream.getparams()[:3] != (1, 2, RATE):
            raise ValueError("expected 48 kHz mono PCM16")
        n = stream.getnframes()
        return struct.unpack(f"<{n}h", stream.readframes(n))


VOWELS = frozenset("aiueoɯɑyɛ")


def vowel_mask(job, size):
    """Mark only explicit supported IPA vowels. Any overlapping other phone vetoes."""
    mask = bytearray(size)
    origin = job["pcm"]["startFrame"]
    allowed = VOWELS.intersection(job["capabilities"]["supportedIPA"])
    for value in (1, 0):
        for phone in job["phonemes"]:
            vowel = (phone["alphabet"] == "ipa" and phone.get("namespace") is None
                     and phone["symbol"] in allowed)
            if vowel != value:
                continue
            a = phone["startFrame"]-origin
            b = phone["endFrame"]-origin
            if not 0 <= a < b <= job["pcm"]["frameCount"] <= size:
                raise ValueError("invalid phoneme range")
            mask[a:b] = bytes([value])*(b-a)
    return mask


def protect_rests(job, mask):
    """Reserve the release before each internal gap, independently per voice."""
    origin = job["pcm"]["startFrame"]
    end = origin
    releases = []
    phrase_start = origin
    for phone in sorted(job["phonemes"], key=lambda p: p["startFrame"]):
        gap = phone["startFrame"]-end
        if end > origin and gap > 0:
            # Leave at least the final 40 ms dry. Longer spaces allow a
            # gentler release, up to 120 ms. Never extend the note itself.
            span = min(RATE*120//1000, max(RATE*40//1000, gap+RATE*30//1000))
            stop = end-origin
            start = max(phrase_start-origin, stop-span)
            mask[start:stop] = bytes(stop-start)
            releases.append(start)
        if gap > 0:
            phrase_start = phone["startFrame"]
        end = max(end, phone["endFrame"])
    return releases


def preview(left, right, *, masks=None, releases=()):
    if not left or len(left) != len(right):
        raise ValueError("expected two nonempty aligned stems of equal length")
    # Estimate interference in a centred 40 ms window every 5 ms. The
    # reference is the sum of stem powers, so a shared fade stays a fade.
    hop = RATE//200
    n = len(left)
    if masks is not None and (len(masks) != 2 or any(len(mask) != n for mask in masks)):
        raise ValueError("expected one aligned vowel mask per stem")
    # Leave the end of each voice untouched. Fade the correction out
    # over 100 ms before the last 220 ms of its final vowel.
    release = n
    if masks is not None:
        release = min(mask.rfind(b"\1")+1 for mask in masks)
    # Ease out over 80 ms before the protected region. Overlapping
    # releases use the earliest fade without multiplying attenuation.
    tapers = {}
    fade_frames = RATE*80//1000
    for stop in releases:
        for k in range(max(0, (stop-fade_frames)//hop-1), stop//hop+1):
            tapers[k] = min(tapers.get(k, 1.), max(0., (stop-k*hop-hop)/fade_frames))
    gains = []
    valid = []
    for center in range(0, n+hop, hop):
        a, b = max(0, center-4*hop), min(n, center+4*hop)
        # A gain control point reaches one hop in either direction, less
        # than its analysis window. Never let consonants drive that point.
        if masks is not None and any(mask.find(b"\0", a, b) >= 0 for mask in masks):
            valid.append(False)
            gains.append(0.)
            continue
        cross = power = 0
        for i in range(a, b):
            x, y = left[i], right[i]
            cross += 2*x*y
            power += x*x+y*y
        ratio = cross/power if power > (b-a)*100**2 else 0.
        # Ignore weak interference. Limit recovery of a null and never
        # synthesize new signal where the two stems cancel completely.
        amount = min(1., max(0., (abs(ratio)-.18)/.25))
        db = -10*math.log10(max(.01, 1+ratio))
        gain = max(-1.8, min(3.5, db)) * amount**2*(3-2*amount)
        gains.append(gain)
        valid.append(power > (b-a)*100**2 and center < release-hop-RATE*.22)
    if masks is not None:
        # Counter fluctuating interference, not a stable level difference.
        # Centre each run in dB so a constant offset cannot lift a whole vowel.
        first = 0
        while first < len(gains):
            if not valid[first]:
                gains[first] = 0.
                first += 1
                continue
            end = first+1
            while end < len(gains) and valid[end]:
                end += 1
            mean = sum(gains[first:end])/(end-first)
            for k in range(first, end):
                fade = min(tapers.get(k, 1.), (k-first)/4, (end-1-k)/4,
                           (release-k*hop-hop-RATE*.22)/(RATE*.1))
                gains[k] = max(-1.8, min(3.5, gains[k]-mean))*fade**2*(3-2*fade)
            first = end
    out = []
    for i, (x, y) in enumerate(zip(left, right)):
        k, j = divmod(i, hop)
        t = j/hop
        db = gains[k]+(gains[k+1]-gains[k])*t
        out.append(((x+y)//2)*10**(db/20))
    if masks is not None:
        # Reduce only the added correction if boosting would clip. A global
        # normalization would change protected consonants and tails.
        wet = 1.
        for x, y, v in zip(left, right, out):
            dry = (x+y)//2
            if v > 32767 or v < -32768:
                limit = 32767 if v > 0 else -32768
                wet = min(wet, (limit-dry)/(v-dry))
        if wet < 1:
            for i, (x, y) in enumerate(zip(left, right)):
                dry = (x+y)//2
                out[i] = dry+wet*(out[i]-dry)
        return list(map(round, out))
    scale = 32767/max(32767, max(map(abs, out)))
    return [round(v*scale) for v in out]


def _anticipations(job, symbols=("k", "t")):
    notes = {note["id"]: note["startFrame"] for note in job["notes"]}
    supported = job["capabilities"]["supportedIPA"]
    origin = job["pcm"]["startFrame"]
    phones = sorted(job["phonemes"], key=lambda p: p["startFrame"])
    gates = set()
    last = origin
    for i, p in enumerate(phones):
        a, b = p["startFrame"], p["endFrame"]
        if (a >= last and i+1 < len(phones) and phones[i+1]["startFrame"] == b
                and p["alphabet"] == "ipa" and p.get("namespace") is None
                and p["symbol"] in symbols and p["symbol"] in supported
                and notes.get(p["resolvedNoteId"]) == b
                and phones[i+1]["resolvedNoteId"] == p["resolvedNoteId"]
                and phones[i+1]["alphabet"] == "ipa" and phones[i+1].get("namespace") is None
                and phones[i+1]["symbol"] in VOWELS.intersection(supported)):
            gates.add((a-origin, b-origin, p["symbol"]))
        last = max(last, b)
    return gates


def _aligned(left, right, jobs):
    first, second = jobs
    if (first["pcm"] != second["pcm"] or first["sourceSha256"] != second["sourceSha256"]
            or first["pcm"]["rateHz"] != RATE or len(left) != len(right)
            or first["pcm"]["frameCount"] > len(left)):
        raise ValueError("expected aligned 48 kHz stems from one score")


def nasal_preview(left, right, jobs, *, include_stops=False):
    """Ease losses inside simultaneous pre-note nasals without shifting either voice."""
    _aligned(left, right, jobs)
    first, second = jobs
    out = (stop_preview(left, right, jobs)[0] if include_stops else
           [(x+y)//2 for x, y in zip(left, right)])
    nasals = ("m", "n")
    changes = []
    for a, b, symbol in sorted(_anticipations(first, nasals) & _anticipations(second, nasals)):
        if not 0 <= a < b <= first["pcm"]["frameCount"]:
            raise ValueError("invalid nasal gate")
        if b-a < 960:
            continue
        # Estimate interference in full 20 ms windows. Keep the first and
        # last estimates to the edges, with a separate 5 ms cosine taper.
        centers = list(range(a+480, b-480, 240)) + [b-480]
        gains = []
        for center in centers:
            block = slice(center-480, center+480)
            xx = sum(x*x for x in left[block])
            yy = sum(y*y for y in right[block])
            mixed = sum(v*v for v in out[block])
            if min(xx, yy) < 960*100**2 or not mixed:
                gains.append(0.)
                continue
            loss = 10*math.log10((xx+yy)/(4*mixed))
            gains.append(min(3., max(0., loss-.5)))
        peak = max(map(abs, out[a:b]))
        if max(gains) < .5 or not 0 < peak < 32767:
            continue
        limit = 20*math.log10(32767/peak)
        # Interpolate in dB and keep a single headroom bound per phone.
        points = [(a, gains[0]), *zip(centers, gains), (b, gains[-1])]
        for (start, g0), (end, g1) in zip(points, points[1:]):
            for i in range(start, end):
                t = (i-start)/(end-start)
                gain = min(limit, g0+(g1-g0)*t)
                edge = min(1., (i-a)/240, (b-1-i)/240)
                gain *= .5-.5*math.cos(math.pi*edge)
                out[i] = round(out[i]*10**(gain/20))
        changes.append((symbol, a, b, min(limit, max(gains))))
    return out, changes


def stop_preview(left, right, jobs):
    """Recover only destructive interference at coincident stop releases."""
    _aligned(left, right, jobs)
    first, second = jobs
    out = [(x+y)//2 for x, y in zip(left, right)]
    changes = []
    for a, b, symbol in sorted(_anticipations(first) & _anticipations(second)):
        if not 0 <= a < b <= first["pcm"]["frameCount"]:
            raise ValueError("invalid burst gate")
        # Detect the release from PCM, not a renderer-specific stop duration.
        starts = []
        for x in (left, right):
            quiet = 0
            for i in range(a, b-383):
                if abs(x[i]) <= 64:
                    quiet += 1
                elif quiet >= 240:
                    starts.append(i)
                    break
                else:
                    quiet = 0
        if len(starts) != 2 or abs(starts[0]-starts[1]) > 24:
            continue
        start = min(starts)
        x, y = left[start:start+240], right[start:start+240]
        xx, yy = sum(v*v for v in x), sum(v*v for v in y)
        dry = out[start:start+384]
        power = sum(v*v for v in dry[:240])
        target = (xx+yy)/4
        if min(xx, yy) < 240*100**2 or not 0 < power < target*10**(-.05):
            continue
        # Solve for the gain of a tapered correction over the first 5 ms.
        # Fade back over 3 ms, preserving the closure, vowel and all clocks.
        weights = [.5-.5*math.cos(math.pi*min(1., i/24, (383-i)/144)) for i in range(384)]
        linear = sum(v*v*w for v, w in zip(dry[:240], weights))
        square = sum(v*v*w*w for v, w in zip(dry[:240], weights))
        if not square:
            continue
        lift = (target-power)/(linear+math.sqrt(linear**2+square*(target-power)))
        headroom = 32767/max(map(abs, dry))-1
        lift = min(lift, 10**.1-1, headroom)
        if lift <= 0:
            continue
        out[start:start+384] = [round(v*(1+lift*w)) for v, w in zip(dry, weights)]
        changes.append((symbol, start, 20*math.log10(1+lift)))
    return out, changes


def _steps(signal, width, *, rises=False):
    # Worst change in either direction over 5 ms, testing each 1 ms offset.
    power = [0]
    for v in signal:
        power.append(power[-1]+v*v)
    levels = [10*math.log10(max(1, power[i+width]-power[i]))
              for i in range(0, len(signal)-width+1, 48)]
    if rises:
        # Match both analysis lengths to the same last start, 5 ms after onset.
        aligned = levels[:41:5]
        return max(y-x for x, y in zip(aligned, aligned[1:]))
    return max(abs(x-y) for x, y in zip(levels, levels[5:]))


def nasal_motion(left, right, jobs, *, entries=False, stops=False):
    """Reduce rapid changes in interference inside shared nasal releases."""
    _aligned(left, right, jobs)
    if entries:
        out, _ = nasal_preview(left, right, jobs, include_stops=stops)
    elif stops:
        out, _ = stop_preview(left, right, jobs)
    else:
        out = [(x+y)//2 for x, y in zip(left, right)]
    gates = [_anticipations(job, ("m", "n")) for job in jobs]
    vowels = [vowel_mask(job, len(left)) for job in jobs]
    changes = []
    for a, b, symbol in sorted(gates[0] & gates[1]):
        if not 0 <= a < b <= jobs[0]["pcm"]["frameCount"]:
            raise ValueError("invalid nasal gate")
        if b-a < 1680 or any(mask[b:b+1200].count(1) != 1200 for mask in vowels):
            continue
        # Keep analysis and correction in the last 35 ms of the consonant.
        a = b-1680
        powers = [(0, 0, 0)]
        for x, y in zip(left[a:b], right[a:b]):
            xx, yy, total = powers[-1]
            powers.append((xx+x*x, yy+y*y, total+(x+y)**2))

        def loss(center, half):
            lo, hi = max(0, center-half), min(1680, center+half)
            xx, yy, total = (v-u for u, v in zip(powers[lo], powers[hi]))
            if min(xx, yy, total) < (hi-lo)*100**2:
                return None
            return 10*math.log10((xx+yy)/total)

        gains = []
        for t in range(0, 1681, 48):
            short, broad = loss(t, 96), loss(t, 480)
            if short is None or broad is None:
                break
            gains.append(max(-1.6, min(1.6, .7*(short-broad))))
        if len(gains) != 36:
            continue
        dry = out[a:b]
        wet = []
        for i, v in enumerate(dry):
            k, frac = divmod(i, 48)
            g = gains[k]+(gains[k+1]-gains[k])*frac/48
            edge = min(1., i/240, (1679-i)/144)
            wet.append(round(v*10**(g*(.5-.5*math.cos(math.pi*edge))/20)))
        if max(map(abs, wet)) > 32767:
            continue
        # Include the unchanged first 25 ms of the vowel in the note-on rise check.
        tail = out[b:b+1200]
        if (_steps(dry, 240)-_steps(wet, 240) >= .2
                and _steps(wet, 960) <= _steps(dry, 960)
                and all(_steps(wet+tail, n, rises=True) <= _steps(dry+tail, n, rises=True)
                        for n in (240, 960))):
            out[a:b] = wet
            changes.append((symbol, a, b))
    return out, changes


def save(folder, *, vowels_only=False, phrase_ends=False, stop_bursts=False, nasal_entries=False,
         smooth_nasals=False, balanced_hold=False, phrase_unison=False, short_unison=False,
         recover_unison=False, sustain_level=False, linked_unison=False, held_unison=False, held_detail=False):
    if held_detail and held_unison:
        raise ValueError("choose one held preview")
    held_unison = held_unison or held_detail
    if held_unison and any((vowels_only, phrase_ends, stop_bursts, nasal_entries, smooth_nasals,
                            balanced_hold, phrase_unison, short_unison, recover_unison, sustain_level,
                            linked_unison)):
        raise ValueError("choose held unison alone")
    if linked_unison and sustain_level:
        raise ValueError("linked unison already includes sustain level")
    sustain_level = sustain_level or linked_unison
    plan = json.loads((folder / "mix.json").read_bytes())
    n = plan["pcm"]["frameCount"]
    if (plan["format"] != "offline-mix/1" or plan["divisor"] != 2
            or [(s["file"], s["frameCount"]) for s in plan["stems"]] != [("0.wav", n), ("1.wav", n)]
            or plan["pcm"]["rateHz"] != RATE or plan["pcm"]["channels"] != 1
            or plan["pcm"]["format"] != "s16le"):
        raise ValueError("expected an aligned two-voice offline-mix/1")
    masks = None
    releases = []
    if sustain_level and (recover_unison or short_unison or phrase_unison or balanced_hold
                          or vowels_only or phrase_ends or stop_bursts or nasal_entries or smooth_nasals):
        raise ValueError("choose sustain level alone")
    if recover_unison and (short_unison or phrase_unison or balanced_hold or vowels_only or phrase_ends
                           or stop_bursts or nasal_entries or smooth_nasals):
        raise ValueError("choose unison recovery alone")
    if short_unison and (phrase_unison or balanced_hold or vowels_only or phrase_ends or stop_bursts
                         or nasal_entries or smooth_nasals):
        raise ValueError("choose short unison alone")
    if phrase_unison and (balanced_hold or vowels_only or phrase_ends or stop_bursts or nasal_entries or smooth_nasals):
        raise ValueError("choose phrase unison alone")
    if balanced_hold and (vowels_only or phrase_ends or stop_bursts or nasal_entries or smooth_nasals):
        raise ValueError("choose balanced hold alone")
    if (stop_bursts or nasal_entries or smooth_nasals) and (vowels_only or phrase_ends):
        raise ValueError("choose consonants or a vowel preview")
    jobs = []
    if (vowels_only or phrase_ends or stop_bursts or nasal_entries or smooth_nasals
            or balanced_hold or phrase_unison or short_unison or recover_unison or sustain_level or held_unison):
        from reuse import previous
        stems, masks = [], []
        for i, stem in enumerate(plan["stems"]):
            job, pcm, _ = previous(folder, i)
            if (job["requestId"] != stem["requestId"] or job["voice"]["id"] != stem["voiceId"]
                    or job["capabilities"]["engineId"] != stem["engineId"]
                    or job["sourceSha256"] != plan["sourceSha256"]
                    or job["pcm"] != dict(plan["pcm"], frameCount=plan["bodyFrameCount"])
                    or len(pcm) != 2*n):
                raise ValueError("preview stem does not match mix plan")
            stems.append(struct.unpack(f"<{n}h", pcm))
            jobs.append(job)
            mask = vowel_mask(job, n)
            if phrase_ends:
                releases.extend(protect_rests(job, mask))
            masks.append(mask)
        left, right = stems
    else:
        left, right = [read_stem(folder / f"{i}.wav") for i in range(2)]
    if len(left) != n or len(right) != n:
        raise ValueError("stem length differs from mix plan")
    if held_unison:
        from unison_balance import held_detail as detail, held_unison as blend
        adjust = detail if held_detail else blend
        result, report = adjust(left, right, jobs)
        name = "held-detail.wav" if held_detail else "held-unison.wav"
    elif linked_unison:
        from unison_balance import linked_balance
        result, report = linked_balance(left, right, jobs)
        name = "linked-unison.wav"
    elif sustain_level:
        from unison_balance import sustain_level as adjust
        result, report = adjust(left, right, jobs)
        name = "sustain-level.wav"
    elif recover_unison:
        from unison_balance import recover_unison as recover
        result, report = recover(left, right, jobs)
        name = "unison-recovery.wav"
    elif short_unison:
        from unison_balance import short_balance
        result, report = short_balance(left, right, jobs)
        name = "short-unison.wav"
    elif phrase_unison:
        from unison_balance import phrase_balance
        result, report = phrase_balance(left, right, jobs)
        name = "phrase-unison.wav"
    elif smooth_nasals:
        result, _ = nasal_motion(left, right, jobs, entries=nasal_entries, stops=stop_bursts)
        name = "motion"+("-entries" if nasal_entries else "")+("-stops" if stop_bursts else "")+".wav"
    elif nasal_entries:
        result, _ = nasal_preview(left, right, jobs, include_stops=stop_bursts)
        name = "consonants.wav" if stop_bursts else "nasals.wav"
    elif stop_bursts:
        result, _ = stop_preview(left, right, jobs)
        name = "bursts.wav"
    else:
        result = preview(left, right, masks=masks, releases=releases)
        name = "vowels.wav" if vowels_only else "preview.wav"
        if balanced_hold:
            from unison_balance import balance
            result, report = balance(left, right, jobs, result)
            name = "balanced-hold.wav"
    if phrase_ends:
        name = "phrases.wav"
    with wave.open(str(folder / name), "wb") as stream:
        stream.setparams((1, 2, RATE, 0, "NONE", "NONE"))
        stream.writeframes(struct.pack(f"<{len(result)}h", *result))
    if balanced_hold or phrase_unison or short_unison or recover_unison or sustain_level or held_unison:
        report.update(pcm=plan["pcm"], requestIds=[job["requestId"] for job in jobs])
        (folder / name).with_suffix(".json").write_text(json.dumps(report, indent=2), encoding="utf8")
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("folder", type=Path)
    parser.add_argument("--vowels-only", action="store_true",
                        help="protect consonants using both verified render receipts")
    parser.add_argument("--phrase-ends", action="store_true",
                        help="include vowel protection and preserve releases before internal rests")
    parser.add_argument("--stop-bursts", action="store_true",
                        help="recover coincident IPA k/t releases using verified stems")
    parser.add_argument("--nasal-entries", action="store_true",
                        help="ease cancellation inside matched IPA m/n anticipations")
    parser.add_argument("--smooth-nasals", action="store_true",
                        help="limit short interference changes at matched nasal releases")
    parser.add_argument("--balanced-hold", action="store_true",
                        help="protect band balance while reducing sustained unison beats")
    parser.add_argument("--short-unison", action="store_true",
                        help="trim constructive overlap on short matched vowels")
    parser.add_argument("--sustain-level", action="store_true",
                        help="lift persistent moderate cancellation on aligned sustained vowels")
    parser.add_argument("--linked-unison", action="store_true",
                        help="include sustain level and soften reinforced nasal pickups after short rests")
    parser.add_argument("--recover-unison", action="store_true",
                        help="rebalance persistent cancellation in short aligned vowels")
    parser.add_argument("--phrase-unison", action="store_true",
                        help="balance matched held vowels within connected vocals")
    parser.add_argument("--held-unison", action="store_true",
                        help="rebalance beating long vowels that end in silence")
    parser.add_argument("--held-detail", action="store_true",
                        help="retain both singers' upper harmonics in held unison recovery")
    args = parser.parse_args()
    save(args.folder, vowels_only=args.vowels_only, phrase_ends=args.phrase_ends,
         stop_bursts=args.stop_bursts, nasal_entries=args.nasal_entries, smooth_nasals=args.smooth_nasals,
         balanced_hold=args.balanced_hold, phrase_unison=args.phrase_unison, short_unison=args.short_unison,
         recover_unison=args.recover_unison, sustain_level=args.sustain_level, linked_unison=args.linked_unison,
         held_unison=args.held_unison, held_detail=args.held_detail)
