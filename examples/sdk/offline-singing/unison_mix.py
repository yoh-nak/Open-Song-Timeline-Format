"""Render one guarded unison preview from local offline singing receipts."""
import argparse
import json
from pathlib import Path
import struct
import wave

from duet_preview import VOWELS, preview, vowel_mask
from reuse import previous
from unison_balance import balance, band_levels, band_shift, held_span, interference, short_balance


def samples(raw):
    return struct.unpack(f"<{len(raw)//2}h", raw)


def settings(job):
    # The renderer encodes the exact phase in the cache ID. Compare everything else.
    caps = job["capabilities"].copy()
    phase = caps.pop("pulsePhaseCycles", 0)
    if phase:
        token = "-pulse"+struct.pack(">d", phase).hex()
        if not 0 < phase < 1 or caps["engineId"].count(token) != 1:
            raise ValueError("inconsistent pulse phase identity")
        caps["engineId"] = caps["engineId"].replace(token, "")
    return caps


def select(folders, *, protect_bands=False):
    lead, raw, _ = previous(folders[0], 0)
    lower, _, _ = previous(folders[0], 1)
    span = held_span(lead, lower)
    if span is None:
        return 0, []
    left = samples(raw)
    levels = band_levels(left, span) if protect_bands else None
    scores = []
    for folder in folders:
        job, pcm, _ = previous(folder, 1)
        if (previous(folder, 0)[:2] != (lead, raw) or len(pcm) != len(raw)
                or settings(job) != settings(lower) or held_span(lead, job) != span
                or any(job[key] != lower[key] for key in ("notes", "phonemes", "pitchCurves"))):
            raise ValueError("incompatible unison take")
        right = samples(pcm)
        row = dict(phase=job["capabilities"].get("pulsePhaseCycles", 0),
                   requestId=job["requestId"], **interference(left, right, span))
        if protect_bands:
            row["bandsDb"] = band_shift(left, right, span, levels)
            row["maxBandDb"] = max(map(abs, row["bandsDb"]))
        scores.append(row)
    base = scores[0]
    eligible = [i for i, row in enumerate(scores) if row["spread"] <= base["spread"]
                and row["minimum"] >= base["minimum"]]
    if protect_bands:
        eligible = [i for i in eligible if scores[i]["maxBandDb"] <= base["maxBandDb"]]
    return min(eligible, key=lambda i: scores[i]["deviation"]), scores


def _pair(folder):
    (a, raw, _), (b, pcm, _) = [previous(folder, i) for i in range(2)]
    x, y = samples(raw), samples(pcm)
    if a["pcm"] != b["pcm"] or a["sourceSha256"] != b["sourceSha256"] or len(x) != len(y):
        raise ValueError("unaligned unison receipts")
    return (a, b), x, y


def _wet(jobs, x, y):
    return preview(x, y, masks=[vowel_mask(job, len(x)) for job in jobs])


def choose(folders):
    """Keep a phase-first control and audition the other phases after processing."""
    index, scores = select(folders, protect_bands=True)
    jobs, x, y = _pair(folders[index])
    dry = [(u+v)//2 for u, v in zip(x, y)]
    report = dict(pcm=dict(jobs[0]["pcm"], frameCount=len(x)),
                  sourceSha256=jobs[0]["sourceSha256"], leadRequestId=jobs[0]["requestId"],
                  lowerRequestId=jobs[1]["requestId"], index=index, mode="ineligible")
    if not scores:
        return dry, report
    span = held_span(*jobs)
    base, raw = scores[0], scores[index]
    wet = _wet(jobs, x, y)
    plain = interference(x, y, span, output=wet)
    plain["bandsDb"] = band_shift(x, y, span, band_levels(x, span), output=wet)
    plain["maxBandDb"] = max(map(abs, plain["bandsDb"]))
    use = (plain["spread"] < raw["spread"] and plain["deviation"] < raw["deviation"]
           and plain["minimum"] >= base["minimum"] and plain["maxBandDb"] <= base["maxBandDb"])
    control = plain if use else raw
    result = wet if use else dry
    limit = dict(base, spread=control["spread"], deviation=control["deviation"])
    report.update(index=index, phase=raw["phase"], mode="vowels" if use else "dry",
                  controlIndex=index, control=control, after=control, candidates=[])
    identity = {k: v for k, v in jobs[1].items() if k not in ("capabilities", "requestId")}
    for i, folder in enumerate(folders):
        pair, left, right = _pair(folder)
        if (pair[0] != jobs[0] or pair[1]["requestId"] != scores[i]["requestId"]
                or {k: v for k, v in pair[1].items() if k not in ("capabilities", "requestId")} != identity):
            raise ValueError("mismatched unison inputs")
        candidate, row = balance(left, right, pair, _wet(pair, left, right), limits=limit)
        report["candidates"].append(dict(row, phase=scores[i]["phase"], requestId=scores[i]["requestId"]))
        # Even if the filtered take is rejected, its dry version can qualify.
        options = [(row["after"], row["mode"], candidate)]
        if row["mode"] != "unchanged":
            options.append((row["before"], "dry", None))
        for metrics, mode, signal in options:
            if (metrics["spread"] >= limit["spread"] or metrics["deviation"] >= limit["deviation"]
                    or metrics["minimum"] < base["minimum"] or metrics["maxBandDb"] > base["maxBandDb"]
                    or metrics["spread"] >= report["after"]["spread"]):
                continue
            result = signal if signal is not None else [(u+v)//2 for u, v in zip(left, right)]
            report.update(index=i, phase=scores[i]["phase"], mode="dry" if mode == "unchanged" else mode,
                          lowerRequestId=pair[1]["requestId"], after=metrics)
    return result, report


def _short_signature(job):
    return {k: v for k, v in job.items() if k not in ("capabilities", "requestId")}, settings(job)


def _short_scores(jobs, left, right, signal, regions, *, mixed=False):
    # Compare the actual preview after its fixed divisor and vowel trims.
    # Reject partial matches: a phase change also affects the rest of the take.
    def layout(job):
        notes = {n["id"]: n for n in job["notes"]}
        return [(p["startFrame"], p["endFrame"], p["symbol"], notes[p["resolvedNoteId"]]["midi"])
                for p in job["phonemes"]]

    first, second = jobs
    phones = layout(first)
    other = layout(second)
    if (not regions or len(phones) != len(other)
            or any(a[:3] != b[:3] for a, b in zip(phones, other))
            or (not mixed and (phones != other or first["pitchCurves"] or second["pitchCurves"]))
            or any(p["alphabet"] != "ipa" or p.get("namespace") is not None
                   or p["symbol"] not in job["capabilities"]["supportedIPA"]
                   for job in jobs for p in job["phonemes"])):
        return []
    matched = {(r["startFrame"], r["endFrame"]) for r in regions}
    origin = first["pcm"]["startFrame"]
    scores = []
    previous_end = origin
    bent = [{c["targetNoteId"] for c in j["pitchCurves"]} for j in jobs]
    for i, (start, end, symbol, midi) in enumerate(phones):
        protected = mixed and (midi != other[i][3] or any(
            j["phonemes"][i]["resolvedNoteId"] in curves for j, curves in zip(jobs, bent)))
        if start < previous_end or (not protected and symbol in VOWELS and (start, end) not in matched):
            return []
        previous_end = end
        a, b = start-origin, end-origin
        power = sum(left[i]**2+right[i]**2 for i in range(a, b))
        if power < (b-a)*100**2:
            return []
        energy = sum(v*v for v in signal[a:b])
        row = dict(startFrame=start, endFrame=end, symbol=symbol, midi=midi,
                   vowel=symbol in VOWELS, powerRatio=4*energy/power)
        if mixed:
            row.update(lowerMidi=other[i][3], protected=protected, mixEnergy=energy)
        scores.append(row)
    return scores


def _protected_match(baseline, scores):
    # A phase change must keep each harmony or bent phone within 1 dB.
    # Exact silence can only be replaced by exact silence.
    limit = 10**.1
    return len(baseline) == len(scores) and all(
        a["mixEnergy"]/limit <= b["mixEnergy"] <= a["mixEnergy"]*limit
        for a, b in zip(baseline, scores) if a["protected"])


def choose_short(folders, *, mixed=False):
    """Choose a single lower take only when it removes a cancellation."""
    if not folders:
        raise ValueError("expected a baseline folder")
    rows = []
    best = 0
    for index, folder in enumerate(folders):
        jobs, left, right = _pair(folder)
        lead, lower = jobs
        if not index:
            original, fixed, signature = lead, left, _short_signature(lower)
        elif lead != original or fixed != left or _short_signature(lower) != signature:
            raise ValueError("incompatible short unison take")
        wet, info = short_balance(left, right, jobs)
        scores = _short_scores(jobs, left, right, wet, info["regions"], mixed=mixed)
        losses = {i for i, r in enumerate(scores) if r["powerRatio"] <= .5}
        floor = min((r["powerRatio"] for r in scores), default=0.)
        row = dict(requestId=lower["requestId"], phase=lower["capabilities"].get("pulsePhaseCycles", 0),
                   phones=scores, cancellations=sorted(losses), minimumRatio=floor)
        if mixed:
            row["protectedMatch"] = not index or _protected_match(rows[0]["phones"], scores)
        rows.append(row)
        if not index:
            base_losses, minimum, result = losses, floor, wet
        elif (scores and row.get("protectedMatch", True) and losses < base_losses and floor >= minimum
              and (len(losses), -floor) < (len(rows[best]["cancellations"]), -rows[best]["minimumRatio"])):
            best, result = index, wet
    mode = "selected" if best else ("baseline" if rows[0]["phones"] else "ineligible")
    label = "mixed-unison-selection/1" if mixed else "short-unison-selection/1"
    return result, dict(format=label, mode=mode, index=best,
                        pcm=dict(original["pcm"], frameCount=len(result)), sourceSha256=original["sourceSha256"],
                        leadRequestId=original["requestId"], lowerRequestId=rows[best]["requestId"],
                        candidates=rows)


def write_mix(destination, folders, *, short=False, mixed=False):
    if short and mixed:
        raise ValueError("choose one unison mode")
    signal, report = choose_short(folders, mixed=mixed) if short or mixed else choose(folders)
    destination.mkdir(parents=True, exist_ok=False)
    with wave.open(str(destination / "unison.wav"), "wb") as stream:
        stream.setparams((1, 2, 48000, 0, "NONE", "NONE"))
        stream.writeframes(struct.pack(f"<{len(signal)}h", *signal))
    (destination / "unison.json").write_text(json.dumps(report, indent=2), encoding="utf8")
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    parser.add_argument("folders", type=Path, nargs="+")
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--mixed", action="store_true",
                       help="protect harmony and pitch curves between short unison syllables")
    modes.add_argument("--short", action="store_true",
                        help="select a whole take for aligned short unison syllables")
    args = parser.parse_args()
    write_mix(args.destination, args.folders, short=args.short, mixed=args.mixed)
