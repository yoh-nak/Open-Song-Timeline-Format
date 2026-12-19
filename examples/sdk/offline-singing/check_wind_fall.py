"""Check a long bilingual phrase through two falling /m/ onsets."""
import base64
from copy import deepcopy
import json
from math import log10
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from check_front_step import pair
from check_join import rms
from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from check_upper_n import whole
from continuous import PROFILES, render
from negotiate import run
from reuse import previous
from wind_song import connected_singer, encode, lead_choices, supported_lead, wind


def melody(last=76):
    song = json.loads(wind())
    notes = song["tracks"][0]["clips"][0]["notes"]
    for note, midi in zip(notes[14:17], (80, 78, last), strict=True):
        note["pitch"] = midi
    return encode(song)


def slope(x, edge):
    # Include the entire closure, not just the phoneme boundary.
    levels = [20*log10(rms(x[i-192:i+192])) for i in range(edge-1680, edge+577, 96)]
    return max(abs(a-b) for a, b in zip(levels, levels[1:]))


def sweep(job, states, name):
    caps = job["capabilities"]
    rows = []
    for ms in (15, 30, 50, 75, 110, 160):
        part = deepcopy(suffix(job, states[25], 25))
        part["phonemes"] = part["phonemes"][:3]
        left, nasal, right = part["phonemes"]
        cut = left["endFrame"] = nasal["startFrame"] = right["startFrame"]-ms*48
        right["endFrame"] = right["startFrame"]+2400
        part["pcm"]["frameCount"] = right["endFrame"]-left["startFrame"]
        edge = cut-left["startFrame"]
        a, b = pair(part, caps, PROFILES[name], "longClosure")
        assert a[:edge-1152] == b[:edge-1152]
        row = [slope(x, edge) for x in (a, b)]
        row.extend(whole(x, edge, edge+ms*48) for x in (a, b))
        rows.append(row)
        print(name, ms, [round(z, 3) for z in row], flush=True)
        for pitch, target in ((69, 67), (78, 80)):
            part["notes"][15]["midi"], part["notes"][16]["midi"] = pitch, target
            x, y = pair(part, caps, PROFILES[name], "longClosure")
            assert x == y
    print(name, [sum(col)/len(rows) for col in zip(*rows)], flush=True)
    assert all(r[1] < r[0] for r in rows)


def check(output, root):
    data = melody()
    (output/"wind-fall.ostf").write_bytes(data)
    (output/"lead.json").write_bytes(lead_choices(data))
    for name in ("extended", "compact"):
        command = supported_lead(name)+["--nasal-slide", "--nasal-curve", "--nasal-register"]

        def save(score, label, prior=None):
            return run(score, root/label, connected_singer("compact-wide"),
                       routes={"voice.lead": command}, voice_choices={"voice.lead": lead_choices(score)},
                       strict=True, mix=True, reuse=root/prior if prior else None)

        modes = save(data, name, "extended" if name == "compact" else None)
        if name == "compact":
            assert [r["mode"] for r in modes] == ["full", "reused"]
            assert previous(root/name, 1)[1] == previous(root/"extended", 1)[1]
        job, pcm, states = previous(root/name, 0)
        caps = job["capabilities"]
        assert caps["longClosure"] and len(job["notes"]) == 18
        origin = job["pcm"]["startFrame"]
        before = samples(base64.b64decode(render(job, dict(caps, longClosure=False), PROFILES[name])["audio"]))
        after = samples(pcm)
        edge = 184200-origin
        assert len(before) == len(after) and before[:edge-1152] == after[:edge-1152]
        print(name, origin, len(after), [slope(x, edge) for x in (before, after)],
              [whole(x, edge, edge+3600) for x in (before, after)], flush=True)
        assert slope(after, edge) < slope(before, edge)
        compare(output/f"{name}.wav", (before, after))
        for k, frame in ((25, 169800), (26, 184200), (27, 187800)):
            assert states[k]["frame"] == frame
            tail = render(suffix(job, states[k], k), caps, PROFILES[name])
            assert tail["checkpoints"] == states[k:]
            assert base64.b64decode(tail["audio"]) == pcm[2*(frame-origin):]
        sweep(job, states, name)
        edit = melody(75)
        modes = save(edit, name+"-edit", name)
        print(name, [r["mode"] for r in modes], flush=True)
        assert [r["mode"] for r in modes] == ["partial", "reused"]
        save(edit, name+"-fresh")
        assert previous(root/(name+"-edit"), 0)[1] != pcm
        assert previous(root/(name+"-edit"), 0) == previous(root/(name+"-fresh"), 0)
        assert (root/(name+"-edit")/"mix.wav").read_bytes() == (root/(name+"-fresh")/"mix.wav").read_bytes()


if __name__ == "__main__":
    output = Path(sys.argv[1])
    output.mkdir(parents=True, exist_ok=False)
    with TemporaryDirectory() as temp:
        check(output, Path(temp))
