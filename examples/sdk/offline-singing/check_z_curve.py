"""Edit the final French bend in a Japanese/French duet and resume the lead."""
from concurrent.futures import ProcessPoolExecutor
import json
import math
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from check_fricative_z import kaza
from check_mapping import EXTENDED
from check_phrase_v7 import (connected_singer, encode, frequency, matched, previous, read_stem,
                             run, samples, voice_choices, wind)
from check_z_opening import resume
from continuous import _pre_note_bend


def score(edit=False, *, z_ticks=96, plain=False):
    data = json.loads(wind())
    perf = data["tracks"][0]["clips"][0]["vocalPerformances"][0]
    vowel, z = perf["phonemeEvents"][27:29]
    vowel["duration"] += z["duration"]-z_ticks
    z.update(start=5760-z_ticks, duration=z_ticks)
    if plain and not edit:
        return encode(data)
    perf["pitchCurves"].append(dict(id="lead.ending", targetNoteId="lead.n17", unit="cents",
        interpolation="linear", points=[dict(at=5760, value=-20 if edit else 35),
                                         dict(at=6048, value=0), dict(at=6624, value=-10)]))
    return encode(data)


def take(args):
    root, swap, label, z_ticks, anticipate, plain = args
    tag = "-swap" if swap else ""
    compact = int(swap)
    source = score(label in ("edit", "fresh"), z_ticks=z_ticks, plain=plain)
    flags = ["--phrase-v7", "--z-entry", "--z-opening", "--vibrato-onset-ms", "160"]
    lead = connected_singer("extended" if swap else "compact")+flags
    if anticipate or label != "old":
        lead += ["--z-curve"]
    if anticipate and label != "old":
        lead += ["--z-anticipation"]
    lower = connected_singer("compact" if swap else "extended")+flags
    lower += ["--vibrato-phase", "-60", "--vibrato-depth", "60"]
    prior = root/("new"+tag) if label == "edit" else None
    voice = ("voice.lead", "voice.lower")[compact]
    reports = run(source, root/(label+tag), lower, routes={"voice.lead": lead},
                  voice_choices={voice: voice_choices(source, compact)}, strict=True, mix=True, reuse=prior)
    print(label+tag, [r["mode"] for r in reports], flush=True)
    assert [r["mode"] for r in reports] == (["partial", "reused"] if prior else ["full", "full"])


def generate(root, z_ticks=96, *, anticipate=False, plain=False):
    root.mkdir(parents=True)
    (root/"wind.ostf").write_bytes(score(z_ticks=z_ticks, plain=plain))
    (root/"edit.ostf").write_bytes(score(True, z_ticks=z_ticks, plain=plain))
    with ProcessPoolExecutor(max_workers=2) as pool:
        for label in ("old", "new", "edit", "fresh"):
            list(pool.map(take, [(root, swap, label, z_ticks, anticipate, plain) for swap in (False, True)]))


def endpoints(job):
    left, right = job["phonemes"][27:29]
    notes = {n["id"]: n for n in job["notes"]}
    curves = {c["targetNoteId"]: c for c in job["pitchCurves"]}
    source = left["resolvedNoteId"]
    cut = right["startFrame"]
    points = [dict(frame=notes[source]["startFrame"], value=10), dict(frame=cut, value=30)]
    for mode, departure in (("step", 10), ("linear", 30)):
        curves[source] = dict(interpolation=mode, points=points)
        assert _pre_note_bend(left, right, notes, curves, {"z"}) == (700+departure-35, 35)
    for duration in (35, 36, 75):
        start = right["endFrame"]-duration*48
        points[-1]["frame"] = start
        result = _pre_note_bend(dict(left, endFrame=start), dict(right, startFrame=start), notes, curves, {"z"})
        assert result == (695, 35)
    curves["lead.n17"] = dict(interpolation="step", points=[dict(frame=196800, value=-500)])
    assert _pre_note_bend(left, right, notes, curves, {"z"}) == (0, 0)


def measure(entry, name, arrival, enabled, *, anticipate=False, plain=False):
    job, pcm, states = entry
    phases = resume(entry, name, 27)
    cut = states[28]["frame"]-187800
    assert resume(entry, name, 28) == phases[cut:]
    if anticipate:
        cut = min(cut, 9000-1152)
    span = 9000-cut
    pitch = [6900+1200*math.log2((phases[i]-phases[i-1])%1*48000/440)
             for i in range(cut-1, 9001)]
    jumps = [abs(pitch[1]-pitch[0]), abs(pitch[-1]-pitch[-2])]
    if enabled:
        assert max(jumps) < 3*abs(700-arrival)/span**2
        assert abs(pitch[1+span//2]-(6900+6200+arrival)/2) < .001
        assert max(abs(a-b) for a, b in zip(pitch, pitch[1:])) <= 1.5*abs(700-arrival)/span
    else:
        assert abs(jumps[0]-700) < .001 and abs(jumps[1]-arrival) < .001
    assert [t["bpm"] for t in job["tempos"]] == [120, 100, 80]
    assert job["pcm"]["startFrame"] == 21600 and len(pcm) == 423360
    assert not job["unsupported"]
    x = samples(pcm)
    hz = 440*2**((62-69)/12)
    # Period fits on the rendered /i/ after the anticipatory consonant.
    # Without a curve, automatic vibrato starts 160 ms into the vowel.
    frames = (198000, 201000, 207000, 210000, 213000, 216000, 219000, 222000) if plain else (198000, 201000, 216000)
    cents = [1200*math.log2(frequency(x, frame-21600, hz)/hz) for frame in frames]
    target = (0, 0) if plain else (arrival*7/9, arrival/2, -4.44)
    assert all(abs(a-b) < 1 for a, b in zip(cents, target)), cents
    return dict(jumpsCents=jumps, vowelCents=cents,
                maxStepCents=max(abs(a-b) for a, b in zip(pitch, pitch[1:])))


def minimal():
    # Exercise the arrival field without nasal or tap curve state.
    data = json.loads(kaza(144))
    clip = data["tracks"][0]["clips"][0]
    note = clip["notes"][1]
    clip["vocalPerformances"][0]["pitchCurves"] = [
        dict(id="bend.z", targetNoteId=note["id"], unit="cents", interpolation="linear",
             points=[dict(at=note["start"], value=25),
                     dict(at=note["start"]+note["duration"], value=-10)])]
    command = EXTENDED+["--glottal", "--fricative-z", "--z-slide", "--z-curve", "--velar-k"]
    with TemporaryDirectory() as temp:
        folder = Path(temp)/"minimal"
        run(encode(data), folder, command, strict=True)
        entry = previous(folder, 0)
        assert entry[0]["capabilities"]["range"]["stateFormat"].endswith("+z-slide/1+z-curve/1")
        resume(entry, "extended", 2)


def verify(root, z_ticks=96, *, anticipate=False, plain=False):
    minimal()
    assert (root/"wind.ostf").read_bytes() == score(z_ticks=z_ticks, plain=plain)
    assert (root/"edit.ostf").read_bytes() == score(True, z_ticks=z_ticks, plain=plain)
    cut = 196800-z_ticks*36000//960
    rows = []
    for tag in ("", "-swap"):
        name = "extended" if tag else "compact"
        dirs = [root/(label+tag) for label in ("old", "new", "edit", "fresh")]
        old, new, edit, fresh = [previous(d, 0) for d in dirs]
        assert edit == fresh
        assert (dirs[2]/"mix.wav").read_bytes() == (dirs[3]/"mix.wav").read_bytes()
        assert {k for k in old[0] if old[0][k] != new[0][k]} == {"capabilities", "requestId"}
        assert {k for k in new[0] if new[0][k] != edit[0][k]} == {"pitchCurves", "sourceSha256", "requestId"}
        for entry in (old, new, edit):
            assert [s["frame"] for s in entry[2][27:30]] == [187800, cut, 196800]
        ramp_start = min(cut, 196800-1152) if anticipate else cut
        before = 2*(ramp_start-21600)
        assert old[1][:before] == new[1][:before] and old[1] != new[1]
        assert new[1] != edit[1] and new[1][:before] == edit[1][:before]
        lower = [previous(d, 1) for d in dirs]
        assert lower[0] == lower[1] and lower[2] == lower[3] and lower[1][1:] == lower[2][1:]
        lead, harmony = [json.loads((dirs[2]/f"{v}.report.json").read_bytes()) for v in (0, 1)]
        assert lead["mode"] == "partial" and harmony["mode"] == "reused"
        start = cut-57600
        assert lead["resumedAt"] == 124800 and lead["verifiedOverlapFrames"] == start-124800
        assert lead["replacedFrames"] == [start, 233280]
        if not plain:
            endpoints(new[0])
        arrival = 0 if plain else 35
        rows.append(dict(singer=name, old=measure(old, name, arrival, anticipate and not plain, plain=plain),
                         new=measure(new, name, arrival, True, anticipate=anticipate, plain=plain),
                         edit=measure(edit, name, -20, True, anticipate=anticipate)))
        if plain:
            a, b = (rows[-1][key]["vowelCents"][2:] for key in ("old", "new"))
            assert min(b) < -5 and max(b) > 5
            assert max(abs(x-y) for x, y in zip(a, b)) < 1
        matched(root/f"wind{tag}-ab.wav", [read_stem(d/"mix.wav") for d in dirs[:2]])
        matched(root/f"lead{tag}-ab.wav", [list(samples(e[1])[124800:]) for e in (old, new)])
    (root/"curve.json").write_bytes(encode(rows))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(root)
    verify(root)
