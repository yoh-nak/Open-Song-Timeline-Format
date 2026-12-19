"""Two unequal short vowels on a marked Spanish to Mandarin transition."""
import base64
import json
from math import log10
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from check_close_reattack import FLAGS, MARK
from check_high_join import level
from check_join import rms
from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from check_voice_choices import encode
from check_wide_reentry import source
from continuous import COMPACT, EXTENDED, render
from mixed_entries import FULL, SMALL, mapping
from negotiate import run
from reuse import previous


def brief(step=-7, first=72, second=60):
    song = json.loads(source(step))
    clip = song["tracks"][0]["clips"][0]
    for items in (clip["notes"], clip["vocalPerformances"][0]["phonemeEvents"]):
        items[-3]["duration"] = first
        items[-2].update(start=1920+first, duration=second)
        items[-1].update(start=1920+first+second, duration=2880-first-second)
    return encode(song)


def verify(root, output, singer):
    name, profile = ("compact", COMPACT) if singer == SMALL else ("extended", EXTENDED)

    def save(label, data, prior=None):
        cmd = singer+FLAGS+MARK+["--close-reattack"]
        if label != "old":
            cmd += ["--brief-reattack"]
        policy = mapping(cmd)[1] if singer == SMALL else None
        reports = run(data, root/label, FULL+FLAGS, routes={"voice.lead": cmd}, ipa_map=policy,
                      strict=True, mix=True, reuse=root/prior if prior else None)
        modes = [r["mode"] for r in reports]
        print(name, label, modes, flush=True)
        return modes

    save("old", brief())
    assert save("new", brief(), "old") == ["full", "reused"]
    old, raw, _ = previous(root/"old", 0)
    job, data, states = previous(root/"new", 0)
    for field in ("pcm", "units", "notes", "phonemes", "tempos", "pitchCurves"):
        assert old[field] == job[field]
    assert job["capabilities"]["range"]["stateFormat"] != old["capabilities"]["range"]["stateFormat"]
    assert previous(root/"old", 1)[1] == previous(root/"new", 1)[1]
    assert [s["frame"] for s in states[4:7]] == [108000, 111600, 114600]
    assert [p["symbol"] for p in job["phonemes"][4:6]] == ["i", "i" if singer == SMALL else "y"]
    edge = 111600-job["pcm"]["startFrame"]
    pair = samples(raw), samples(data)
    for index, x in enumerate(pair):
        def db(ms):
            i = edge+48*ms
            return 20*log10(rms(x[i-192:i+192])/32768)
        dip = .5*(db(-36)+db(36))-db(0)
        path = [max(range(6600, 7701, 10), key=lambda p: level(x, edge+ms*48, p/100))
                for ms in (-36, -18, 0, 18, 36)]
        print(name, round(dip, 2), path, flush=True)
        if index:
            assert 6 < dip < 14 and abs(path[2]-7150) <= 40
            assert all(a > b for a, b in zip(path, path[1:]))
        else:
            assert dip < 3 and abs(path[2]-7150) > 200
    for i in (5, 6):
        part = suffix(job, states[i], i)
        tail = render(part, job["capabilities"], profile)
        offset = states[i]["frame"]-job["pcm"]["startFrame"]
        assert base64.b64decode(tail["audio"]) == data[2*offset:]
        assert tail["checkpoints"] == states[i:]
    compare(output/(name+".wav"), [x[edge-16800:edge+19200] for x in pair])
    # Change only the following lyric's pitch to exercise cached state.
    edited = json.loads(brief())
    edited["tracks"][0]["clips"][0]["notes"][-1]["pitch"] += 1
    assert save("edit", encode(edited), "new") == ["partial", "reused"]
    save("fresh", encode(edited))
    assert previous(root/"edit", 0) == previous(root/"fresh", 0)
    assert (root/"edit/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()
    assert (root/"edit/mix.wav").read_bytes() != (root/"new/mix.wav").read_bytes()


if __name__ == "__main__":
    output = Path(sys.argv[1])
    output.mkdir(parents=True, exist_ok=False)
    (output/"brief.ostf").write_bytes(brief())
    for singer in (FULL, SMALL):
        with TemporaryDirectory() as temp:
            verify(Path(temp), output, singer)
