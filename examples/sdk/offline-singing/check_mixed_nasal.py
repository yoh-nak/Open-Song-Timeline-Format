"""Mixed-language vocal exercise with native and explicitly mapped IPA."""
import base64
import json
from math import log10
from pathlib import Path
import sys
import tempfile

from check_join import rms
from check_nasal_flow import difference, verify_edits
from check_nasal_support import source_phases
from check_palatal_flow import compare, samples
from check_short_tap import stream
from check_tap_curve import BENT
from check_voice_choices import encode
from continuous import PROFILES, render
from mixed_entries import mapping
from negotiate import UnsupportedPhonemes, run
from reuse import previous


def phrase():
    score = json.loads(stream(("す", "mi", "女", "mais", "ね"), ("ス", "mi", "nǚ", "mè", "ネ"), ("sɯ", "mi", "ny", "mɛ", "ne"),
                              (56, 48, 40, 40, 40, 0)))
    lyrics = score["lyrics"]
    lyrics["phrases"][0]["text"] = score["song"]["title"] = "す mi 女 mais ね"
    for unit, lang in zip(lyrics["units"], ("ja", "es", "zh", "fr", "ja"), strict=True):
        unit["phonetics"][0]["language"] = lang
    score["timeline"]["tempoChanges"][1]["bpm"] = 100
    return encode(score)


FULL = BENT + ["--nasal-curve", "--nasal-support", "--nasal-n-support", "--close-support"]


def command(name, balance):
    return [name if a == "extended" else a for a in FULL] + (["--nasal-balance"] if balance else [])


def levels(pcm, job, index):
    start = job["phonemes"][index]["startFrame"]-job["pcm"]["startFrame"]
    x = samples(pcm)
    return [20*log10(rms(x[t:t+240])/32768) for t in range(start, start+1200, 240)]


def check(root):
    data = phrase()
    (root / "mixed-nasal.ostf").write_bytes(data)
    route = {"voice.lead": command("compact", True)}
    plans = run(data, root / "dry", FULL, routes=route, inspect_only=True)
    assert [p["symbol"] for p in plans[0]["unsupported"]] == ["ɯ", "y", "ɛ"]
    try:
        run(data, root / "dry", FULL, routes=route, strict=True)
    except UnsupportedPhonemes as error:
        assert error.report["unsupportedEventCount"] == 3
        (root / "unsupported.json").write_bytes(encode(error.report))
    else:
        raise AssertionError("missing IPA inventory was accepted")
    assert not (root / "dry").exists()

    def save(label, name, source=data, prior=None):
        cmd = command(name, not label.endswith("-control"))
        policy = mapping(cmd)[1] if name == "compact" else None
        return run(source, root / label, FULL, routes={"voice.lead": cmd}, strict=True,
                   mix=True, ipa_map=policy, reuse=root / prior if prior else None)

    results = {}
    for name, label in (("extended", "after"), ("compact", "small")):
        save(label+"-control", name)
        reports = save(label, name, prior="after" if name == "compact" else label+"-control")
        assert [r["mode"] for r in reports] == ["full", "reused"]
        old, raw, _ = previous(root / (label+"-control"), 0)
        job, pcm, states = previous(root / label, 0)
        native = previous(root / "after", 0)[0]
        assert previous(root / label, 1)[1] == previous(root / "after-control", 1)[1]
        for key in ("sourceSha256", "units", "notes", "tempos", "pitchCurves", "pcm"):
            assert native[key] == job[key] == old[key]
        assert job["phonemes"] == old["phonemes"] and not job["unsupported"]
        decisions = reports[0]["ipaDecisions"] if name == "compact" else []
        changes = [(d["language"], d["source"], d["requested"]) for d in decisions
                   if d["action"] == "approximation"]
        assert changes == ([] if name == "extended" else
                           [("ja", "ɯ", "u"), ("zh", "y", "i"), ("fr", "ɛ", "e")])
        origin = job["pcm"]["startFrame"]
        if name == "compact":
            for src, dst, d in zip(native["phonemes"], job["phonemes"], decisions, strict=True):
                assert src["symbol"] == d["source"] and dst == dict(src, symbol=d["requested"])
        for dst in job["phonemes"]:
            assert any(pcm[2*(dst["startFrame"]-origin):2*(dst["endFrame"]-origin)])
        assert source_phases(old, name, raw) == source_phases(job, name, pcm)
        compare(root / (name+"-ab.wav"), (samples(raw), samples(pcm)))
        before, after = [levels(p, job, 6) for p in (raw, pcm)]
        print(name, before, after, flush=True)
        assert after[2] > before[2]+1 and abs(after[0]-before[0]) < .2
        assert max(map(abs, samples(pcm))) < 32767
        results[name] = dict(before=before, after=after, approximations=changes)
        for i in (2, 3, 4, 5, 6, 7, 8, 9):
            start = states[i]["frame"]
            offset = start-origin
            shape = dict(job["pcm"], startFrame=start, frameCount=job["pcm"]["frameCount"]-offset)
            part = dict(job, resume=states[i], pcm=shape, phonemes=job["phonemes"][i:])
            reply = render(part, job["capabilities"], PROFILES[name])
            assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
            assert reply["checkpoints"] == states[i:]
        for i in (4, 6):
            delta = difference(job, name, i, 800)
            assert delta["relative"] < .015 and delta["db"] < .10
    restored = save("restored", "extended", prior="small")
    assert [r["mode"] for r in restored] == ["full", "reused"]
    assert previous(root / "restored", 0) == previous(root / "after", 0)
    assert (root / "restored/mix.wav").read_bytes() == (root / "after/mix.wav").read_bytes()
    verify_edits(root, data, save)
    (root / "measurements.json").write_bytes(encode(results))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        check(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            check(Path(folder))
