"""Select one sustained unison take without changing either vibrato clock."""
import json
import math
from pathlib import Path
from statistics import pstdev
import struct
import sys

from check_evolving_vibrato import COMPACT, EVOLVE, EXTENDED, POLICY
from check_palatal_flow import compare, samples
from check_pulse_phase import pulse_positions
from check_vibrato_duet import duet, measure, mix
from check_voice_choices import encode
from duet_preview import save, vowel_mask
from negotiate import run
from reuse import previous


def render_take(root, label, source, rate, phase, prior=None, *, choices=None):
    options = [] if rate == "auto" else ["--vibrato-rate", rate]
    if phase:
        options += ["--pulse-phase", str(phase)]
    if choices is None:
        choices = (root / "mi.json").read_bytes()
    reports = run(source, root / label, COMPACT+EVOLVE+options,
                  routes={"voice.lead": EXTENDED+EVOLVE}, strict=True, mix=True,
                  ipa_choices=choices, reuse=prior)
    modes = [r["mode"] for r in reports]
    print(label, modes, flush=True)
    return modes


def prepare(root):
    root.mkdir(parents=True, exist_ok=False)
    policy = json.loads(POLICY)
    policy["choices"][0].update(sourceSymbols=["m", "i", "i", "i"], symbols=["m", "i"])
    (root / "mi.json").write_bytes(encode(policy))
    source = duet(67)
    (root / "unison.ostf").write_bytes(source)
    control = duet(64)
    (root / "third.ostf").write_bytes(control)
    render_take(root, "third", control, "auto", 0)
    for rate in ("auto", "4.9", "5.75"):
        for k in range(4):
            prior = root / "auto-0" if k or rate != "auto" else None
            modes = render_take(root, f"{rate}-{k}", source, rate, k/4, prior)
            assert modes == ["reused" if prior else "full", "full"]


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
            raise ValueError("insufficient joint energy for a phase comparison")
        levels.append(10*math.log10(power/1920))
        offsets.append(10*math.log10(4*power/(xx+yy)))
    return dict(windows=len(levels), spread=max(levels)-min(levels),
                deviation=pstdev(offsets), minimum=min(offsets))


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


def edit_test(root):
    folders = [root / f"5.75-{k}" for k in range(4)]
    i, rows = select(folders)
    edit = duet(67, 69)
    (root / "edit.ostf").write_bytes(edit)
    for label, prior in (("partial", folders[i]), ("fresh", None)):
        modes = render_take(root, label, edit, "5.75", rows[i]["phase"], prior)
        assert modes == (["partial", "reused"] if prior else ["full", "full"])


def verify(root):
    assert select([root / "third"]) == (0, [])
    assert select([root / "partial"]) == (0, [])
    try:
        select([root / "auto-0", root / "4.9-2"])
    except ValueError as error:
        assert "incompatible" in str(error)
    else:
        raise AssertionError("mixed vibrato settings")
    results = {}
    for rate in ("auto", "4.9", "5.75"):
        folders = [root / f"{rate}-{k}" for k in range(4)]
        i, scores = select(folders)
        assert i == 2 and scores[i]["windows"] == 197
        assert scores[i]["spread"] < scores[0]["spread"]-3
        assert scores[i]["deviation"] < .6*scores[0]["deviation"]
        pair = [folders[0], folders[i]]
        original, chosen = [measure(f, 67) for f in pair]
        for key, limit in (("rates", .01), ("tuning", .05), ("pitchSD", .05)):
            assert abs(original[key][1]-chosen[key][1]) < limit
        assert max(map(abs, chosen["tuning"])) < 1
        positions = []
        for f in pair:
            assert previous(f, 0) == previous(folders[0], 0)
            job, raw, _ = previous(f, 1)
            assert [t["bpm"] for t in job["tempos"]] == [120, 60]
            positions.append(pulse_positions(job, raw, "compact"))
        assert len(positions[0]) == 132480
        assert positions[1] == [(v+scores[i]["phase"]) % 1 for v in positions[0]]
        before, after = [mix(f) for f in pair]
        protected = save(pair[1], vowels_only=True)
        assert tuple(protected[:3000]) == after[:3000]
        assert tuple(protected[-11040:]) == after[-11040:]
        lead = samples(previous(pair[1], 0)[1])
        low = samples(previous(pair[1], 1)[1])
        assert after == tuple((x+y)//2 for x, y in zip(lead, low, strict=True))
        levels = [20*math.log10(sum(v*v for v in protected[a:a+1920])**.5)
                  for a in range(27000, 121081, 480)]
        spread = max(levels)-min(levels)
        assert spread < scores[i]["spread"]
        compare(root / (rate+".wav"), [before, after])
        compare(root / (rate+"-preview.wav"), [after, protected])
        print(rate, scores[0]["spread"], scores[i]["spread"], spread, flush=True)
        results[rate] = dict(folder=folders[i].name, candidates=scores, previewSpread=spread,
                             original=original, selected=chosen)
    for i in range(2):
        assert previous(root / "partial", i) == previous(root / "fresh", i)
    assert mix(root / "partial") == mix(root / "fresh")
    assert save(root / "partial", vowels_only=True) == save(root / "fresh", vowels_only=True)
    (root / "selection.json").write_bytes(encode(results))


if __name__ == "__main__":
    selectors = ("--select", "--select-balanced")
    if len(sys.argv) >= 3 and sys.argv[1] in selectors:
        folders = list(map(Path, sys.argv[2:]))
        index, scores = select(folders, protect_bands=sys.argv[1] == "--select-balanced")
        print(json.dumps(dict(index=index, eligible=bool(scores), candidates=scores)))
    elif len(sys.argv) == 2 and sys.argv[1] not in selectors:
        destination = Path(sys.argv[1])
        prepare(destination)
        edit_test(destination)
        verify(destination)
    else:
        sys.exit("expected OUTPUT_DIRECTORY or (--select | --select-balanced) BASE_DIRECTORY [CANDIDATE_DIRECTORY ...]")
