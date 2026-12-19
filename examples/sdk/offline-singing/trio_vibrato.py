"""Select both harmony phases together for three simultaneous sustained vowels."""
from concurrent.futures import ProcessPoolExecutor
from copy import deepcopy
from itertools import combinations, product
import json
import math
from pathlib import Path
from statistics import correlation, mean
import sys

from check_phrase_phase import flags
from check_staggered_vibrato import staggered
from duet_vibrato import (choose_phrases, connected_singer, encode, matched, measure, previous,
                          read_stem, run, voice_choices, windows)
from continuous import RATE, _vibrato_cents

VOICES = ("voice.lead", "voice.lower", "voice.middle")
PAIRS = tuple(combinations(range(3), 2))


def trio(edit=False):
    data = json.loads(staggered())
    middle = deepcopy(data["tracks"][0])
    middle.update(id="middle", name="middle")
    clip = middle["clips"][0]
    clip["id"] = "clip.middle"
    pitches = (57, 62, 60, 62, 65, 62, 65, 67, 65, 64, 62, 60, 62, 64, 65, 69, 65, 57)
    for n, midi in zip(clip["notes"], pitches*2, strict=True):
        n.update(id=n["id"].replace("lead.", "middle."), pitch=midi)
    if edit:
        clip["notes"][32]["pitch"] += 2
    perf = clip["vocalPerformances"][0]
    perf.update(id="perf.middle", voiceId=VOICES[2])
    for item in perf["phonemeEvents"]:
        for key in ("id", "noteId"):
            item[key] = item[key].replace("lead.", "middle.")
    for curve in perf["pitchCurves"]:
        for key in ("id", "targetNoteId"):
            curve[key] = curve[key].replace("lead.", "middle.")
    data["tracks"].append(middle)
    lyrics = data["lyrics"]
    lyrics["voices"].append(dict(lyrics["voices"][0], id=VOICES[2], trackId="middle"))
    lyrics["alignments"] += [
        dict(a, id=a["id"].replace("lead.", "middle."), voiceId=VOICES[2],
             noteIds=[n.replace("lead.", "middle.") for n in a["noteIds"]])
        for a in lyrics["alignments"] if a["voiceId"] == VOICES[0]]
    return encode(data)


def cast(compact):
    return ["compact" if v == compact else "extended" for v in range(3)]


def render(root, compact, label, choices=None, prior=None):
    tag = "-swap" if compact else ""
    source = (root/("edit.ostf" if label in ("partial", "fresh") else "wind.ostf")).read_bytes()
    commands = [connected_singer(name)+["--phrase-v8"] for name in cast(compact)]
    if choices:
        for v in (1, 2):
            commands[v] += flags(choices[VOICES[v]])
    reports = run(source, root/(label+tag), commands[0], routes=dict(zip(VOICES[1:], commands[1:])),
                  voice_choices={VOICES[compact]: voice_choices(source, compact)}, strict=True,
                  mix=True, reuse=root/(prior+tag) if prior else None)
    modes = {r["voiceId"]: r["mode"] for r in reports}
    print(label+tag, modes, flush=True)
    return modes


def baseline(args):
    root, compact = args
    render(root, compact, "base")


def shared_gates(jobs, names):
    """Intersect three monophonic vowel timelines in the same lyric phrase."""
    if len(jobs) != 3 or len(names) != 3:
        raise ValueError("expected three monophonic voices")
    streams = []
    for job, name in zip(jobs, names, strict=True):
        units = {u["id"]: u.get("phraseId") for u in job["units"]}
        phrases = {(e["startFrame"], e["endFrame"]): units.get(e["unit_id"]) for e in job["phonemes"]}
        gates = [(a, b, motion, phrases[a, b]) for (a, b), motion in sorted(windows(job, name).items())]
        streams.append(iter(gates))
    active = [next(s, None) for s in streams]
    while all(active):
        start = max(a for a, _, _, _ in active)
        stop = min(b for _, b, _, _ in active)
        phrase = active[0][3]
        if phrase and all(item[3] == phrase for item in active) and stop-start >= RATE*530//1000:
            yield phrase, (start, stop), [item[2] for item in active]
        for v, item in enumerate(active):
            if item[1] == stop:
                active[v] = next(streams[v], None)


def select(gates):
    offsets = range(-180, 180, 5)
    options = [(0,), offsets, offsets]
    costs = {}
    for (start, stop), motions in gates:
        grid = range(start+RATE*270//1000, stop-RATE*60//1000, RATE//100)
        traces, biases = [], []
        for motion, angles in zip(motions, options, strict=True):
            voice, bias = {}, {}
            for angle in angles:
                x = [_vibrato_cents(f, *motion, evolving=True, offset=math.radians(angle)) for f in grid]
                center = mean(x)
                norm = math.hypot(*(a-center for a in x))
                voice[angle] = [(a-center)/norm for a in x]
                bias[angle] = abs(center)
            traces.append(voice)
            biases.append(bias)
        for angles in product(*options):
            curves = [t[a] for t, a in zip(traces, angles)]
            worst = max(abs(sum(x*y for x, y in zip(curves[i], curves[j]))) for i, j in PAIRS)
            drift = max(biases[v][angles[v]] for v in (1, 2))
            costs[angles] = max(costs.get(angles, 0.), worst+.05*drift)
    return min(costs, key=lambda a: (costs[a], sum(map(abs, a))))


def joint(jobs, names):
    groups = {}
    for phrase, gate, motions in shared_gates(jobs, names):
        groups.setdefault(phrase, []).append((gate, motions))
    choices = {key: {} for key in VOICES[1:]}
    for phrase, gates in groups.items():
        angles = select(gates)
        for v in (1, 2):
            choices[VOICES[v]][phrase] = dict(degrees=angles[v], windows=[gate for gate, _ in gates])
    return choices


def arrange(args):
    root, compact = args
    tag = "-swap" if compact else ""
    jobs = [previous(root/("base"+tag), i)[0] for i in range(3)]
    assert [j["voice"]["id"] for j in jobs] == list(VOICES)
    names = cast(compact)
    separate = {VOICES[v]: choose_phrases([jobs[0], jobs[v]], [names[0], names[v]]) for v in (1, 2)}
    together = joint(jobs, names)
    (root/f"settings{tag}.json").write_bytes(encode(dict(separate=separate, together=together)))
    render(root, compact, "separate", separate, "base")
    render(root, compact, "together", together, "base")
    modes = render(root, compact, "partial", together, "together")
    assert modes == dict(zip(VOICES, ("reused", "reused", "partial")))
    render(root, compact, "fresh", together)


def metrics(entries, gate):
    observations = [measure(t, *gate) for t in entries]
    correlations = [correlation(observations[i][0], observations[j][0]) for i, j in PAIRS]
    return dict(correlations=correlations, peak=max(map(abs, correlations)),
                meanCents=[mean(pitch) for pitch, _ in observations],
                meanDbfs=[mean(level) for _, level in observations])


def verify(root):
    assert (root/"wind.ostf").read_bytes() == trio() and (root/"edit.ostf").read_bytes() == trio(True)
    rows = []
    for compact, tag in enumerate(("", "-swap")):
        base, separate, together, partial, fresh = [root/(label+tag) for label in
                                                   ("base", "separate", "together", "partial", "fresh")]
        jobs = [previous(base, v)[0] for v in range(3)]
        names = cast(compact)
        settings = json.loads((root/f"settings{tag}.json").read_bytes())
        assert encode(settings["together"]) == encode(joint(jobs, names))
        assert not joint([dict(j, capabilities=dict(j["capabilities"], vibratoRateHz=5.2))
                          if v == 2 else j for v, j in enumerate(jobs)], names)[VOICES[1]]
        before, after = [[previous(d, v) for v in range(3)] for d in (separate, together)]
        assert before[0] == after[0] == previous(base, 0)
        for d in (separate, together, partial, fresh):
            plan = json.loads((d/"mix.json").read_bytes())
            assert plan["divisor"] == 3 and plan["pcm"]["startFrame"] == 21600
            assert plan["pcm"]["frameCount"] == 444480 and plan["bodyFrameCount"] == 444000
            assert tuple(s["voiceId"] for s in plan["stems"]) == VOICES
        for v, key in enumerate(VOICES):
            a, b = before[v], after[v]
            assert a[0]["phonemes"] == b[0]["phonemes"] and not b[0]["unsupported"]
            assert [s["frame"] for s in a[2]] == [s["frame"] for s in b[2]]
            assert [t["bpm"] for t in b[0]["tempos"]] == [120, 100, 80]*2
            if v:
                for entry, label in ((a, "separate"), (b, "together")):
                    expected = {k: x["degrees"] for k, x in settings[label][key].items()}
                    assert entry[0]["capabilities"]["phraseVibratoDegrees"] == expected
            edited = previous(partial, v)
            assert edited == previous(fresh, v)
            assert (edited[1] == b[1]) == (v != 2)
            report = json.loads((partial/f"{v}.report.json").read_bytes())
            assert report["mode"] == ("partial" if v == 2 else "reused")
        assert (partial/"mix.wav").read_bytes() == (fresh/"mix.wav").read_bytes()
        assert (partial/"mix.wav").read_bytes() != (together/"mix.wav").read_bytes()
        mixes = [read_stem(d/"mix.wav") for d in (separate, together)]
        matched(root/f"trio{tag}-ab.wav", mixes)
        matched(root/f"ending{tag}-ab.wav", [list(m[386400-21600:]) for m in mixes])
        gates = list(shared_gates(jobs, names))
        assert [gate for _, gate, _ in gates] == [(197400, 228600), (429600, 462000)]
        for phrase, gate, _ in gates:
            a, b = [metrics(t, gate) for t in (before, after)]
            print(tag, phrase, a, b, flush=True)
            assert b["peak"] < a["peak"] and max(map(abs, b["meanCents"])) < 2
            assert max(abs(x-y) for x, y in zip(a["meanDbfs"], b["meanDbfs"])) < .2
            rows.append(dict(swap=bool(tag), phrase=phrase, gate=gate, separate=a, together=b))
    (root/"measurements.json").write_bytes(encode(rows))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        root.mkdir(parents=True)
        for edit, filename in enumerate(("wind.ostf", "edit.ostf")):
            (root/filename).write_bytes(trio(edit))
        with ProcessPoolExecutor(max_workers=2) as pool:
            list(pool.map(baseline, [(root, v) for v in (0, 1)]))
            list(pool.map(arrange, [(root, v) for v in (0, 1)]))
    verify(root)
