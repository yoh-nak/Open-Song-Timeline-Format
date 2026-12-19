"""Compare high /n/ onset and release on mixed lyrics at two vocal settings."""
import base64
from copy import deepcopy
import json
from math import log10
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from check_brief_closure import brief
from check_front_join import span
from check_front_step import center_error, pair
from check_join import rms
from check_mixed_nasal import FULL, command
from check_nasal_flow import verify_edits
from check_nasal_support import source_phases
from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from check_voice_choices import encode
from continuous import PROFILES, render
from mixed_entries import mapping
from negotiate import run
from reuse import previous


def high_phrase():
    song = json.loads(brief())
    for note in song["tracks"][0]["clips"][0]["notes"][-2:]:
        note["pitch"] = 78
    return encode(song)


def whole(x, start, stop):
    # Cover the trough inside /n/ as well as both phoneme boundaries.
    levels = [20*log10(rms(x[i-192:i+192])) for i in range(start-576, stop+577, 96)]
    return max(levels)-min(levels)


def sweep(job, states, name):
    caps = job["capabilities"]
    part = deepcopy(suffix(job, states[6], 6))
    # Keep the preceding /m/ and the first 50 ms of the last vowel.
    part["phonemes"][-1]["endFrame"] = 49200
    part["pcm"]["frameCount"] = 49200-states[6]["frame"]
    rows = []
    for vowel in (part["phonemes"][1]["symbol"], "a"):
        part["phonemes"][1]["symbol"] = vowel
        for midi in (52, 60, 64, 69, 72, 74, 76, 78, 79, 80, 81):
            for note in part["notes"][-2:]:
                note["midi"] = midi
            old, new = pair(part, caps, PROFILES[name], "upperNasalN")
            if midi <= 72 or midi == 81:
                assert old == new
                continue
            row = [span(x, pos) for pos in (3600, 6300) for x in (old, new)]
            row.extend(whole(x, 3600, 6300) for x in (old, new))
            delta = center_error(new, 4200, midi)
            print(ascii(vowel), midi, [round(v, 3) for v in row], delta, flush=True)
            assert abs(delta) <= 15
            rows.append(row)
    means = [sum(col)/len(rows) for col in zip(*rows)]
    print(name, means, "improved", sum(r[1] < r[0] for r in rows),
          "max release increase", max(r[3]-r[2] for r in rows), flush=True)
    assert means[1] < .8*means[0] and means[5] < .85*means[4]
    assert all(r[3]-r[2] < .15 for r in rows)


def check(output, root):
    data = high_phrase()
    (output/"upper.ostf").write_bytes(data)

    def save(label, name, source=data, prior=None):
        cmd = command(name, True)+["--nasal-register"]
        policy = mapping(cmd)[1] if name == "compact" else None
        return run(source, root/label, FULL, routes={"voice.lead": cmd}, strict=True,
                   mix=True, ipa_map=policy, reuse=root/prior if prior else None)

    for name, label in (("extended", "after"), ("compact", "small")):
        reports = save(label, name, prior="after" if name == "compact" else None)
        job, pcm, states = previous(root/label, 0)
        caps = job["capabilities"]
        assert caps["upperNasalN"]
        if name == "compact":
            assert [r["mode"] for r in reports] == ["full", "reused"]
            assert previous(root/label, 1)[1] == previous(root/"after", 1)[1]
            assert [d["requested"] for d in reports[0]["ipaDecisions"]
                    if d["action"] == "approximation"] == ["u", "i", "e"]
        old = dict(job, capabilities=dict(caps, upperNasalN=False))
        raw = base64.b64decode(render(old, old["capabilities"], PROFILES[name])["audio"])
        assert source_phases(old, name, raw) == source_phases(job, name, pcm)
        before, after = samples(raw), samples(pcm)
        origin = job["pcm"]["startFrame"]
        assert origin == 22600 and len(before) == len(after) == 46280
        compare(output/f"{name}.wav", (before, after))
        for k, frame in ((8, 44100), (9, 46800)):
            assert states[k]["frame"] == frame
            edge = frame-origin
            a, b = span(before, edge), span(after, edge)
            print(name, frame, a, b, flush=True)
            if k == 8:
                assert b < a
            else:
                assert b < a+.15
            tail = render(suffix(job, states[k], k), caps, PROFILES[name])
            assert base64.b64decode(tail["audio"]) == pcm[2*edge:]
            assert tail["checkpoints"] == states[k:]
        ranges = [whole(x, 44100-origin, 46800-origin) for x in (before, after)]
        print(name, "full nasal", ranges, flush=True)
        assert ranges[1] < .6*ranges[0]
        sweep(job, states, name)
    verify_edits(root, data, save)


if __name__ == "__main__":
    output = Path(sys.argv[1])
    output.mkdir(parents=True, exist_ok=False)
    with TemporaryDirectory() as temp:
        check(output, Path(temp))
