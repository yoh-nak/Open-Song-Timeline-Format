"""Choose a whole lower take for two aligned, offline voices at octaves or alternating thirds and fifths."""
import json
import math
from pathlib import Path
import struct
import sys
import wave

from check_palatal_flow import compare, samples
from check_pulse_phase import measure
from duet_preview import VOWELS, _anticipations, vowel_mask
from reuse import previous
from stereo_preview import save_stereo
from unison_balance import band_levels, band_shift
from unison_mix import settings


def signature(job):
    return {k: v for k, v in job.items() if k not in ("requestId", "capabilities")}


def vowel_bands(job, lead, lower, mix):
    """Equal-power comparison inside vowels, with 20 ms filter warm-up."""
    rows = []
    origin = job["pcm"]["startFrame"]
    for phone in job["phonemes"]:
        if (phone["alphabet"] != "ipa" or phone.get("namespace") is not None
                or phone["symbol"] not in VOWELS):
            continue
        a, b = phone["startFrame"]-origin+960, phone["endFrame"]-origin-960
        if b-a < 1920:
            continue
        # Silence or a null must not look like a well-balanced candidate.
        if any(sum(v*v for v in x[a:b]) <= (b-a)*100**2 for x in (lead, lower, mix)):
            return None
        shifts = band_shift(lead, lower, (a, b), band_levels(lead, (a, b)), output=mix)
        rows.append(dict(phonemeId=phone["id"], shiftDb=shifts))
    if not rows:
        return None
    levels = [abs(v) for row in rows for v in row["shiftDb"]]
    return dict(centersHz=[500, 1500, 3000], meanAbsDb=sum(levels)/len(levels),
                maxAbsDb=max(levels), vowels=rows)


def bands_ok(base, candidate):
    return (base is not None and candidate is not None
            and candidate["meanAbsDb"] <= base["meanAbsDb"]
            and candidate["maxAbsDb"] <= base["maxAbsDb"])


def interval_windows(lead, lower):
    """Keep the same 40 ms analysis grid as the whole-phrase comparison."""
    a, b = lead[0], lower[0]
    origin = a["pcm"]["startFrame"]
    intervals = {(x["id"], y["id"]): x["midi"]-y["midi"]
                 for x, y in zip(a["notes"], b["notes"], strict=True)}
    rows = []
    for x, y in zip(a["phonemes"], b["phonemes"], strict=True):
        if (x["resolvedNoteId"], y["resolvedNoteId"]) not in intervals:
            raise ValueError("phonemes refer to different note positions")
        if x["symbol"] not in VOWELS:
            continue
        span = (x["startFrame"]-origin, x["endFrame"]-origin)
        stats = measure(lead, lower, span)
        rows.append(dict(phonemeId=x["id"], semitones=intervals[x["resolvedNoteId"], y["resolvedNoteId"]],
                         **stats))
    return rows


def select(base, candidate, *, harmony=False):
    lead, low = [previous(base, k) for k in range(2)]
    other, shifted = [previous(candidate, k) for k in range(2)]
    a, b, c = lead[0], low[0], shifted[0]
    if (lead != other or signature(b) != signature(c) or settings(b) != settings(c)
            or a["unsupported"] or b["unsupported"] or a["pitchCurves"] or b["pitchCurves"]):
        raise ValueError("expected the same lead and only a lower pulse-phase change, without bends")
    allowed = (3, 4, 7) if harmony else (12,)
    notes = a["notes"]
    if not notes or len(notes) != len(b["notes"]) or any(
            x["midi"]-y["midi"] not in allowed or x["startFrame"] != y["startFrame"]
            or x["endFrame"] != y["endFrame"] for x, y in zip(notes, b["notes"])):
        raise ValueError(f"expected simultaneous notes separated by {allowed} semitones")
    gates = [[(p["startFrame"], p["endFrame"], p["symbol"]) for p in j["phonemes"]]
             for j in (a, b)]
    if not gates[0] or gates[0] != gates[1] or gates[0][-1][2] not in VOWELS:
        raise ValueError("expected matching phonemes ending on a shared vowel")
    start, end, _ = gates[0][-1]
    origin = a["pcm"]["startFrame"]
    span = (max(start, end-9600)-origin, end-origin)
    rows = []
    mixes = []
    for take in (low, shifted):
        rows.append(dict(requestId=take[0]["requestId"],
                         phase=take[0]["capabilities"].get("pulsePhaseCycles", 0),
                         phrase=measure(lead, take), release=measure(lead, take, span)))
        mixes.append([(x+y)//2 for x, y in zip(samples(lead[1]), samples(take[1]), strict=True)])
    # Keep one phase for the whole phrase. Do not trade a worse ending for
    # a better average, or mask cancellation with excess reinforcement.
    for row, take, mix in zip(rows, (low, shifted), mixes, strict=True):
        row["bands"] = vowel_bands(a, samples(lead[1]), samples(take[1]), mix)
    use = bands_ok(rows[0]["bands"], rows[1]["bands"])
    for region in ("phrase", "release"):
        x, y = [row[region] for row in rows]
        use &= (x["windows"] == y["windows"] and y["worstDb"] >= x["worstDb"]
                and y["bestDb"] <= max(1., x["bestDb"]) and y["rmsDb"] <= x["rmsDb"])
    use &= rows[1]["phrase"]["rmsDb"] < rows[0]["phrase"]["rmsDb"]
    if harmony:
        for take, row in zip((low, shifted), rows, strict=True):
            row["intervals"] = interval_windows(lead, take)
        for x, y in zip(rows[0]["intervals"], rows[1]["intervals"], strict=True):
            use &= (x["windows"] == y["windows"] and y["worstDb"] >= min(-1., x["worstDb"])
                    and y["rmsDb"] <= max(.5, x["rmsDb"]))
    return mixes, dict(selected=int(use), sourceSha256=a["sourceSha256"], lead=a["requestId"],
                       startFrame=origin, frameCount=len(mixes[0]), rateHz=48000, takes=rows)


def search(base, render_lower):
    """Try three offsets, then bisect opposing gain and release constraints."""
    trials = []

    def attempt(phase):
        folder = render_lower(len(trials), phase)
        report = select(base, folder)[1]
        old, new = report["takes"]
        if new["phase"] != phase:
            raise ValueError("candidate does not use the requested phase")
        excess = new["phrase"]["bestDb"] > max(1., old["phrase"]["bestDb"])
        release = new["release"]["rmsDb"] > old["release"]["rmsDb"]
        trials.append(dict(phase=phase, excess=excess, release=release, selected=report["selected"]))
        return folder, report["selected"]

    for phase in (.125, .1, .09375):
        folder, accepted = attempt(phase)
        if accepted:
            return folder, trials
    # A pulse phase is cyclic. Only refine a local bracket and remeasure
    # both regions each time. There is no global monotonicity assumption.
    pairs = [(x, y) for x in trials for y in trials
             if x["excess"] and not x["release"] and y["release"] and not y["excess"]]
    if pairs:
        left, right = min(pairs, key=lambda pair: abs(pair[0]["phase"]-pair[1]["phase"]))
        lo, hi = left["phase"], right["phase"]
        for _ in range(6):
            mid = (lo+hi)/2
            folder, accepted = attempt(mid)
            if accepted or trials[-1]["excess"] == trials[-1]["release"]:
                break
            if trials[-1]["excess"]:
                lo = mid
            else:
                hi = mid
    return folder, trials


def relative_db(lead, lower, start, stop):
    powers = [sum(v*v for v in x[start:stop]) for x in (lead, lower)]
    if min(powers) < (stop-start)*100**2:
        return None
    return 10*math.log10(powers[1]/powers[0])


def _entry_steps(lead, low):
    """Peak adjacent RMS step in the lower voice and in the actual mono sum."""
    mix = [(x+y)//2 for x, y in zip(lead, low, strict=True)]
    for size in (240, 48):
        for pcm in (low, mix):
            levels = [10*math.log10(max(1., sum(x*x for x in pcm[i:i+size])/size))
                      for i in range(0, len(pcm), size)]
            yield max(abs(a-b) for a, b in zip(levels, levels[1:]))


def focus(jobs, lead, lower, *, nasals=False):
    """Optional lead-forward monitor mix. Never edit either source stem."""
    def ease(t):
        u = min(1., max(0., t))
        return u*u*(3-2*u)

    origin = jobs[0]["pcm"]["startFrame"]
    masks = [vowel_mask(job, len(lead)) for job in jobs]
    adjusted = list(lower)
    rows = []
    nasal_starts = {}
    if nasals:
        shared = [_anticipations(job, ("m", "n")) for job in jobs]
        nasal_starts = {end: start for start, end, _ in shared[0] & shared[1]
                        if end-start >= 1680}
    phones = jobs[0]["phonemes"]
    for k, p in enumerate(phones):
        a, b = p["startFrame"]-origin, p["endFrame"]-origin
        if b-a < 4800 or any(mask.find(b"\0", a, b) >= 0 for mask in masks):
            continue
        # Preserve the release into a rest and the final breath. Keep at
        # least 40 ms of reference away from the onset and release.
        final = k+1 == len(phones) or phones[k+1]["startFrame"] > p["endFrame"]
        stop = b-(2160 if final else 960)
        start = a+960
        if stop-start < 1920:
            continue
        body = relative_db(lead, lower, start, stop)
        head = relative_db(lead, lower, a, start)
        if body is None or head is None or body <= .75:
            continue
        # No gain chasing within the vowel. One static trim with an optional
        # extra onset reduction, both limited to 3 dB together.
        trim = min(3., body)*ease((body-.75)/.75)
        onset = min(3., max(0., head-.5)*.85)*ease((body-.75)/.75)
        first, blend = a+96, 0.
        if a in nasal_starts and onset:
            # Share the fade across the matched pre-note nasal and vowel.
            # Do not pull an already quiet consonant behind the lead.
            nasal = relative_db(lead, lower, a-960, a)
            if nasal is not None:
                blend = ease((nasal-onset-.25)/.75)*ease((a-nasal_starts[a]-1680)/480)
                if blend:
                    first = a-1680
        for i in range(a+96, stop):
            depth = onset+(trim-onset)*ease((i-a-576)/960)
            depth *= ease((i-a-96)/480)*ease((stop-1-i)/1200)
            adjusted[i] = round(lower[i]*10**(-depth/20))
        if blend:
            # Check the actual mixed PCM, since two notes can beat even if
            # each isolated envelope is smooth. Only the first 12 ms differ.
            region = slice(a-240, a+1920)
            baseline = list(_entry_steps(lead[region], adjusted[region]))
            for span in (1920, 2256, 1680):
                candidate = []
                for i in range(first, a+576):
                    dry = ease((i-a-96)/480)
                    amount = dry+blend*(ease((i-first)/span)-dry)
                    candidate.append(round(lower[i]*10**(-onset*amount/20)))
                probe = candidate[a-240-first:]+adjusted[a+576:a+1920]
                steps = _entry_steps(lead[region], probe)
                # No increase at 5 ms. Allow 0.1 dB at 1 ms for cycle variation.
                if all(x <= y+tol for x, y, tol in zip(steps, baseline, (0, 0, .1, .1))):
                    adjusted[first:a+576] = candidate
                    break
            else:
                first = a+96
        rows.append(dict(phonemeId=p["id"], startFrame=first+origin, endFrame=stop+origin,
                         bodyDb=body, afterDb=relative_db(lead, adjusted, start, stop),
                         headDb=head, afterHeadDb=relative_db(lead, adjusted, a, start),
                         trimDb=trim, onsetTrimDb=onset))
    return adjusted, rows


def write_mix(path, x):
    with wave.open(str(path), "wb") as stream:
        stream.setparams((1, 2, 48000, 0, "NONE", "NONE"))
        stream.writeframes(struct.pack(f"<{len(x)}h", *x))


def save(base, candidate, output, *, harmony=False, lead_focus=False, nasal_focus=False,
         stereo_width=None):
    if stereo_width is not None and not 0 <= stereo_width <= 1:
        raise ValueError("stereo width must be between zero and one")
    mixes, report = select(base, candidate, harmony=harmony)
    output.mkdir(parents=True, exist_ok=False)
    x = mixes[report["selected"]]
    write_mix(output/"selected.wav", x)
    if lead_focus or nasal_focus or stereo_width is not None:
        folder = candidate if report["selected"] else base
        a, b = [previous(folder, k) for k in range(2)]
        if (a[0]["requestId"] != report["lead"]
                or b[0]["requestId"] != report["takes"][report["selected"]]["requestId"]):
            raise ValueError("stems changed after phase selection")
        lead, low = samples(a[1]), samples(b[1])
    if lead_focus or nasal_focus:
        low, report["leadFocus"] = focus((a[0], b[0]), lead, samples(b[1]))
        focused = [(u+v)//2 for u, v in zip(lead, low, strict=True)]
        write_mix(output/"focused.wav", focused)
        compare(output/"focus-compare.wav", (x, focused))
        if nasal_focus:
            low, report["nasalFocus"] = focus((a[0], b[0]), lead, samples(b[1]), nasals=True)
            linked = [(u+v)//2 for u, v in zip(lead, low, strict=True)]
            write_mix(output/"nasal.wav", linked)
            compare(output/"nasal-compare.wav", (focused, linked))
    if stereo_width is not None:
        mono = "nasal.wav" if nasal_focus else "focused.wav" if lead_focus else "selected.wav"
        report["stereo"] = save_stereo(output, lead, low, stereo_width, mono, report["startFrame"])
    compare(output/"compare.wav", mixes)
    (output/"selection.json").write_text(json.dumps(report, indent=2), encoding="utf8")
    return report


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--thirds-fifths", action="store_true",
                        help="accept aligned minor/major thirds and perfect fifths instead of octaves")
    parser.add_argument("--lead-focus", action="store_true",
                        help="also preview gentle lower-voice attenuation on dominant vowels")
    parser.add_argument("--nasal-focus", action="store_true",
                        help="include lead focus and a second mix fading from shared loud m/n entries")
    parser.add_argument("--stereo-width", type=float,
                        help="also write a mono-compatible stereo mix, 0 centered to 1 separated")
    for key in ("base", "candidate", "output"):
        parser.add_argument(key, type=Path)
    args = parser.parse_args()
    save(args.base, args.candidate, args.output, harmony=args.thirds_fifths,
         lead_focus=args.lead_focus, nasal_focus=args.nasal_focus,
         stereo_width=args.stereo_width)
