"""Choose a whole lower take for two aligned, octave-doubled offline voices."""
import json
from pathlib import Path
import struct
import sys
import wave

from check_palatal_flow import compare, samples
from check_pulse_phase import measure
from duet_preview import VOWELS
from reuse import previous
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


def select(base, candidate):
    lead, low = [previous(base, k) for k in range(2)]
    other, shifted = [previous(candidate, k) for k in range(2)]
    a, b, c = lead[0], low[0], shifted[0]
    if (lead != other or signature(b) != signature(c) or settings(b) != settings(c)
            or a["unsupported"] or b["unsupported"] or a["pitchCurves"] or b["pitchCurves"]):
        raise ValueError("expected the same lead and only a lower pulse-phase change, without bends")
    notes = a["notes"]
    if not notes or len(notes) != len(b["notes"]) or any(
            x["midi"]-y["midi"] != 12 or x["startFrame"] != y["startFrame"]
            or x["endFrame"] != y["endFrame"] for x, y in zip(notes, b["notes"])):
        raise ValueError("expected simultaneous octave notes")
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


def save(base, candidate, output):
    mixes, report = select(base, candidate)
    output.mkdir(parents=True, exist_ok=False)
    x = mixes[report["selected"]]
    with wave.open(str(output/"selected.wav"), "wb") as stream:
        stream.setparams((1, 2, 48000, 0, "NONE", "NONE"))
        stream.writeframes(struct.pack(f"<{len(x)}h", *x))
    compare(output/"compare.wav", mixes)
    (output/"selection.json").write_text(json.dumps(report, indent=2), encoding="utf8")
    return report


if __name__ == "__main__":
    save(*map(Path, sys.argv[1:]))
