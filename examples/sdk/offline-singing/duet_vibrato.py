"""Choose one lower-voice vibrato phase for a phrase-v8 duet and pin it across edits."""
from concurrent.futures import ProcessPoolExecutor
import json
import math
from pathlib import Path
from statistics import correlation, mean, pstdev
import sys

from check_phrase_v8 import connected_singer, encode, previous, run, score, take, voice_choices
from check_phrase_v7 import db, frequency, matched, read_stem, samples
from continuous import PROFILES, RATE, _vibrato_cents, _vibrato_window


def windows(job, name):
    """Only ordinary aligned vowel gates, with automatic vibrato and no bend."""
    caps = job["capabilities"]
    if (job["pcm"]["rateHz"] != RATE or not caps.get("evolvingVibrato")
            or any(key in caps for key in ("vibratoRateHz", "vibratoOnsetMs", "vibratoPhaseDegrees",
                                           "vibratoDepthPercent", "holdAttackEvents", "reattackEvents"))
            or "+vibrato-join/" in caps["range"]["stateFormat"]):
        return {}
    notes = {n["id"]: n for n in job["notes"]}
    curves = {c["targetNoteId"] for c in job["pitchCurves"]}
    result = {}
    for event in job["phonemes"]:
        note = notes[event["resolvedNoteId"]]
        if (event["alphabet"] != "ipa" or event["symbol"] not in PROFILES[name]
                or note["id"] in curves or event["startFrame"] != note["startFrame"]
                or event["endFrame"] > note["endFrame"]):
            continue
        motion = _vibrato_window(event, note, None, job["voice"]["id"])
        if motion:
            result[event["startFrame"], event["endFrame"]] = motion
    return result


def choose(jobs, names):
    lead, lower = [windows(j, n) for j, n in zip(jobs, names, strict=True)]
    shared = sorted(lead.keys() & lower.keys())
    if not shared:
        return dict(degrees=0, windows=[])
    # Score in cents over the same interior 10 ms grid used for PCM checks.
    def contour(motion, degrees):
        return [_vibrato_cents(f, *motion, evolving=True, offset=math.radians(degrees))
                for f in range(motion[0]+RATE//100, motion[1]-RATE*60//1000, RATE//100)]

    targets = [contour(lead[k], 0) for k in shared]

    def cost(degrees):
        traces = [contour(lower[k], degrees) for k in shared]
        worst = max(abs(correlation(a, b)) for a, b in zip(targets, traces))
        bias = max(abs(mean(t)) for t in traces)
        return worst+.05*bias, abs(degrees)

    degrees = min(range(-180, 180, 5), key=cost)
    return dict(degrees=degrees, windows=shared)


def edited():
    data = json.loads(score())
    data["tracks"][1]["clips"][0]["notes"][32]["pitch"] += 2
    return encode(data)


def arrange(args):
    root, compact = args
    tag = "-swap" if compact else ""
    names = ["compact" if v == compact else "extended" for v in (0, 1)]
    baseline = root/("new"+tag)
    choice = choose([previous(baseline, v)[0] for v in (0, 1)], names)
    print(tag, choice, flush=True)
    (root/f"phase{tag}.json").write_bytes(encode(choice))
    commands = [connected_singer(n)+["--phrase-v8"] for n in names]
    if choice["degrees"]:
        commands[1] += ["--vibrato-phase", str(choice["degrees"])]
    key = ("voice.lead", "voice.lower")[compact]
    for label, prior in (("chosen", baseline), ("partial", root/("chosen"+tag)), ("fresh", None)):
        source = score() if label == "chosen" else edited()
        reports = run(source, root/(label+tag), commands[1], routes={"voice.lead": commands[0]},
                      voice_choices={key: voice_choices(source, compact)}, strict=True, mix=True, reuse=prior)
        modes = [r["mode"] for r in reports]
        print(label+tag, modes, flush=True)
        assert modes == {"chosen": ["reused", "full" if choice["degrees"] else "reused"], "partial": ["reused", "partial"],
                         "fresh": ["full", "full"]}[label]


def generate(root):
    root.mkdir(parents=True)
    (root/"wind.ostf").write_bytes(score())
    (root/"edit.ostf").write_bytes(edited())
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(take, [(root, "new", v) for v in (0, 1)]))
        list(pool.map(arrange, [(root, v) for v in (0, 1)]))


def measure(entry, start, stop):
    job, pcm, _ = entry
    note = next(n for n in job["notes"] if n["startFrame"] == start)
    target = 440*2**((note["midi"]-69)/12)
    origin = job["pcm"]["startFrame"]
    x = samples(pcm)[start-origin:stop-origin]
    grid = range(270*48, len(x)-60*48, 480)
    cents = [1200*math.log2(frequency(x, i, target)/target) for i in grid]
    levels = [db(x[i:i+960]) for i in grid]
    return cents, levels


def verify(root):
    assert (root/"wind.ostf").read_bytes() == score() and (root/"edit.ostf").read_bytes() == edited()
    rows = []
    for compact, tag in enumerate(("", "-swap")):
        names = ["compact" if v == compact else "extended" for v in (0, 1)]
        old, new, partial, fresh = [root/(label+tag) for label in ("new", "chosen", "partial", "fresh")]
        lead = previous(old, 0)
        assert lead == previous(new, 0)
        before, after = [previous(d, 1) for d in (old, new)]
        jobs = [lead[0], before[0]]
        choice = choose(jobs, names)
        assert (root/f"phase{tag}.json").read_bytes() == encode(choice)
        assert choice["windows"] == [(196800, 229200), (429600, 462000)]
        assert choose([lead[0], after[0]], names)["degrees"] == 0
        for key, value in (("vibratoRateHz", 5.2), ("vibratoDepthPercent", 50), ("vibratoOnsetMs", 180)):
            explicit = dict(jobs[1], capabilities={**jobs[1]["capabilities"], key: value})
            assert not choose([jobs[0], explicit], names)["windows"]
        bent = dict(jobs[0], pitchCurves=jobs[0]["pitchCurves"]+[
            dict(targetNoteId=jobs[0]["notes"][i]["id"]) for i in (17, 35)])
        assert not choose([bent, jobs[1]], names)["windows"]
        assert {k for k in before[0] if before[0][k] != after[0][k]} == {"capabilities", "requestId"}
        assert [s["frame"] for s in before[2]] == [s["frame"] for s in after[2]]
        assert before[1][:2*(196800-21600)] == after[1][:2*(196800-21600)]
        for v in (0, 1):
            assert previous(partial, v) == previous(fresh, v)
            report = json.loads((partial/f"{v}.report.json").read_bytes())
            assert report["mode"] == ("partial" if v else "reused")
        assert (partial/"mix.wav").read_bytes() == (fresh/"mix.wav").read_bytes()
        assert (partial/"mix.wav").read_bytes() != (new/"mix.wav").read_bytes()
        for d in (new, partial, fresh):
            assert previous(d, 1)[0]["capabilities"]["vibratoPhaseDegrees"] == choice["degrees"]
        mixes = [read_stem(d/"mix.wav") for d in (old, new)]
        matched(root/f"duet{tag}-ab.wav", mixes)
        matched(root/f"ending{tag}-ab.wav", [list(m[386400-21600:]) for m in mixes])
        for start, stop in choice["windows"]:
            melody, _ = measure(lead, start, stop)
            (a, x), (b, y) = [measure(entry, start, stop) for entry in (before, after)]
            corr = [correlation(melody, t) for t in (a, b)]
            row = dict(lower=names[1], startFrame=start, correlation=corr,
                       meanCents=[mean(a), mean(b)], pitchSdCents=[pstdev(a), pstdev(b)],
                       meanDbfs=[mean(x), mean(y)], levelSdDb=[pstdev(x), pstdev(y)])
            print(row, flush=True)
            assert corr[0] > .9 and abs(corr[1]) < .25
            assert abs(mean(b)) < 2 and abs(pstdev(a)-pstdev(b)) < 1
            assert abs(mean(x)-mean(y)) < .2
            rows.append(row)
    (root/"measurements.json").write_bytes(encode(rows))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(root)
    verify(root)
