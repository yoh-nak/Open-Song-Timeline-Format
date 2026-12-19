"""Keep two lyric attacks when Spanish i and Mandarin y use one vowel."""
import base64
from math import log10
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from check_join import rms
from check_mixed_curve import SUPPORT, levels
from check_palatal_flow import compare, samples
from check_plain_vowel import phrase
from check_stop_ending import suffix
from check_vibrato_level import pitch_cents
from continuous import COMPACT, render
from mixed_entries import FULL, SMALL, entries, mapping
from negotiate import run
from ostf_sdk._offline_singing import _requests
from reuse import previous

FLAGS = SUPPORT+["--curve-join", "--vibrato", "--vibrato-join", "--vibrato-level", "--phrase-join"]


def save(folder, source, enabled, prior=None):
    cmd = SMALL+FLAGS
    ids = entries(_requests(source)[0], *mapping(cmd))
    assert ids == ["a.lead.3"]
    cmd += ["--reattack="+ids[0]]
    if enabled:
        cmd.append("--reattack-support")
    reports = run(source, folder, FULL+FLAGS, routes={"voice.lead": cmd}, strict=True,
                  ipa_map=mapping(cmd)[1], mix=True, reuse=prior)
    modes = [r["mode"] for r in reports]
    print(folder.name, modes, flush=True)
    return modes, reports[0]["ipaDecisions"]


def verify(old, new, output):
    before, raw, _ = previous(old, 0)
    job, data, states = previous(new, 0)
    for field in ("units", "notes", "pitchCurves", "phonemes", "pcm", "tempos"):
        assert job[field] == before[field]
    assert previous(old, 1)[1] == previous(new, 1)[1]
    assert len(data) == len(raw) == 231480*2
    edge = 156000-job["pcm"]["startFrame"]
    assert raw[:2*(edge-1440)] == data[:2*(edge-1440)]
    pair = samples(raw), samples(data)
    for i, pcm in enumerate((raw, data)):
        row = levels(job, pcm)
        dip = (row[0]+row[-1])/2-row[2]
        x = pair[i]
        center = 20*log10(rms(x[edge-240:edge+240])/32768)
        print("fundamental dip, center RMS", dip, center, flush=True)
        assert (6 < dip < 12 if i else dip > 20)
    peaks = [max(map(abs, pitch_cents(pair[1], edge+48*t, 79))) for t in (-1000, -500, 0)]
    print("vibrato before, onset, later", peaks, flush=True)
    assert 19 < peaks[0] < 24 and peaks[1] < 1 and 19 < peaks[2] < 24
    compare(output/"compare.wav", pair)
    compare(output/"focus.wav", [x[edge-24000:edge+36000] for x in pair])
    for i in (4, 5, 6):
        result = render(suffix(job, states[i], i), job["capabilities"], COMPACT)
        offset = states[i]["frame"]-job["pcm"]["startFrame"]
        assert base64.b64decode(result["audio"]) == data[2*offset:]
        assert result["checkpoints"] == states[i:]


def check(output):
    output.mkdir(parents=True, exist_ok=False)
    source = phrase()
    (output/"mixed.ostf").write_bytes(source)
    with TemporaryDirectory() as temp:
        root = Path(temp)
        with TemporaryDirectory() as temp2:
            old = Path(temp2)/"old"
            _, decisions = save(old, source, False)
            modes, after = save(root/"new", source, True, old)
            assert modes == ["full", "reused"] and after == decisions
            changes = [(d["language"], d["source"], d["requested"]) for d in after
                       if d["action"] == "approximation"]
            assert changes == [("ja", "ɯ", "u"), ("en", "ɑ", "a"), ("zh", "y", "i"), ("fr", "ɛ", "e")]
            verify(old, root/"new", output)
        with TemporaryDirectory() as temp3:
            native = Path(temp3)/"native"
            reports = run(source, native, FULL+FLAGS, strict=True, mix=True, reuse=root/"new")
            assert [r["mode"] for r in reports] == ["full", "reused"]
            job, audio, _ = previous(native, 0)
            mapped, data, _ = previous(root/"new", 0)
            assert [p["symbol"] for p in job["phonemes"][4:6]] == ["i", "y"]
            assert [p["symbol"] for p in mapped["phonemes"][4:6]] == ["i", "i"]
            assert job["units"] == mapped["units"] and job["pcm"] == mapped["pcm"]
            compare(output/"switch.wav", [samples(audio), samples(data)])
        changed = phrase(1)
        modes, _ = save(root/"edit", changed, True, root/"new")
        assert modes == ["partial", "reused"]
        save(root/"fresh", changed, True)
        edited, data, _ = previous(root/"edit", 0)
        assert previous(root/"edit", 0) == previous(root/"fresh", 0)
        assert (root/"edit/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()
        off = dict(edited["capabilities"], reattackSupport=False)
        assert base64.b64decode(render(edited, off, COMPACT)["audio"]) == data


if __name__ == "__main__":
    check(Path(sys.argv[1]))
