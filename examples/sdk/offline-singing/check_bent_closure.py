"""Verify curved nasal approaches and level balance on the same lead clock."""
import base64
from copy import deepcopy
import json
from math import log10, log2
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from check_front_join import span
from check_front_step import pair
from check_join import rms
from check_mixed_nasal import FULL, command
from check_nasal_support import source_phases
from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from check_upper_n import high_phrase, whole
from check_voice_choices import encode
from continuous import PROFILES, render
from mixed_entries import mapping
from negotiate import run
from reuse import previous


def bent(cents=-35):
    song = json.loads(high_phrase())
    clip = song["tracks"][0]["clips"][0]
    note = clip["notes"][-1]
    note["pitch"] = 80
    start = note["start"]
    clip["vocalPerformances"][0]["pitchCurves"].append(dict(
        id="bend.n", targetNoteId=note["id"], unit="cents", interpolation="linear",
        points=[dict(at=start, value=cents), dict(at=start+100, value=0)]))
    return encode(song)


def fastest(x, edge):
    levels = [20*log10(rms(x[i-192:i+192])) for i in range(edge-576, edge+577, 96)]
    return max(abs(a-b) for a, b in zip(levels, levels[1:]))


def sweep(job, states, name):
    part = deepcopy(suffix(job, states[6], 6))
    part["phonemes"][-1]["endFrame"] = 49200
    part["pcm"]["frameCount"] = 8700
    caps = job["capabilities"]
    profile = PROFILES[name]
    point = part["pitchCurves"][0]["points"][0]
    point["value"] = 0
    flat = render(part, caps, profile)
    plain = render(dict(part, pitchCurves=[]), caps, profile)
    assert flat["audio"] == plain["audio"] and flat["checkpoints"] == plain["checkpoints"]
    # A zero curve on the departing note must also leave the sound alone.
    left = part["notes"][-2]
    departing = dict(part["pitchCurves"][0], id="bend.left", targetNoteId=left["id"],
                     points=[dict(point, at=720, frame=left["startFrame"])])
    control = render(dict(part, pitchCurves=[departing]), caps, profile)
    assert control["audio"] == plain["audio"] and control["checkpoints"] == plain["checkpoints"]
    rows = []
    for midi in (74, 76, 78, 80):
        for step in (-4, -2, 2, 4):
            part["notes"][-2]["midi"] = midi
            part["notes"][-1]["midi"] = midi+step
            point["value"] = 35 if step < 0 else -35
            old, new = pair(part, caps, profile, "curvedClosure")
            rows.append([f(x, 3600) for f in (span, fastest) for x in (old, new)]
                        + [whole(x, 3600, 6300) for x in (old, new)])
    means = [sum(col)/len(rows) for col in zip(*rows)]
    print(name, means, "faster changes reduced", sum(r[3] < r[2] for r in rows),
          "max whole increase", max(r[5]-r[4] for r in rows), flush=True)
    assert all(r[3] < r[2] and r[5]-r[4] < .1 for r in rows)
    assert means[1] < means[0] and means[3] < .85*means[2] and means[5] < means[4]


def check(output, root):
    data = bent()
    (output/"bend.ostf").write_bytes(data)
    for name in ("extended", "compact"):
        cmd = command(name, True)+["--nasal-register"]
        policy = mapping(cmd)[1] if name == "compact" else None

        def save(source, label, prior=None):
            return run(source, root/label, FULL, routes={"voice.lead": cmd}, strict=True,
                       mix=True, ipa_map=policy, reuse=root/prior if prior else None)

        reports = save(data, name, "extended" if name == "compact" else None)
        if name == "compact":
            assert [r["mode"] for r in reports] == ["full", "reused"]
            assert previous(root/name, 1)[1] == previous(root/"extended", 1)[1]
        job, pcm, states = previous(root/name, 0)
        caps = job["capabilities"]
        assert caps["curvedClosure"]
        control = dict(job, capabilities=dict(caps, curvedClosure=False))
        raw = base64.b64decode(render(control, control["capabilities"], PROFILES[name])["audio"])
        phases = source_phases(job, name, pcm)
        assert phases == source_phases(control, name, raw)
        origin = job["pcm"]["startFrame"]
        assert origin == 22600 and len(phases) == 46280
        assert [s["frame"] for s in states[8:10]] == [44100, 46800]
        # Infer oscillator pitch directly from phase, independent of the tract.
        for frame, expected in ((44100, 78), (45450, 78.825), (46800, 79.65), (48300, 79.825)):
            i = frame-origin
            pitch = 69+12*log2(((phases[i+1]-phases[i]) % 1)*48000/440)
            print(name, frame, pitch, flush=True)
            assert abs(pitch-expected) < .005
        x, y = samples(raw), samples(pcm)
        compare(output/f"{name}.wav", (x, y))
        edge = 44100-origin
        print(name, "onset", span(x, edge), span(y, edge), fastest(x, edge), fastest(y, edge), flush=True)
        assert fastest(y, edge) < fastest(x, edge)
        for k in (8, 9):
            tail = render(suffix(job, states[k], k), caps, PROFILES[name])
            assert tail["checkpoints"] == states[k:]
            assert base64.b64decode(tail["audio"]) == pcm[2*(states[k]["frame"]-origin):]
        sweep(job, states, name)
        edit = bent(35)
        modes = save(edit, name+"-edit", name)
        print(name, [r["mode"] for r in modes], flush=True)
        save(edit, name+"-fresh")
        assert [r["mode"] for r in modes] == ["partial", "reused"]
        assert previous(root/(name+"-edit"), 0)[1] != pcm
        assert previous(root/(name+"-edit"), 0) == previous(root/(name+"-fresh"), 0)
        assert (root/(name+"-edit")/"mix.wav").read_bytes() == (root/(name+"-fresh")/"mix.wav").read_bytes()


if __name__ == "__main__":
    output = Path(sys.argv[1])
    output.mkdir(parents=True, exist_ok=False)
    with TemporaryDirectory() as temp:
        check(output, Path(temp))
