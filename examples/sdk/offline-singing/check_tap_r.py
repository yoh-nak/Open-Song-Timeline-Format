"""Measure tongue contact, voiced approach and exact re-entry for timed IPA ɾ."""
import base64
import json
from pathlib import Path
import sys
import tempfile

from check_fricative_sh import SH, pair
from check_join import rms
from check_legato import matched
from check_mapping import COMPACT
from check_melisma import pitch
from check_velar_k import voice
from check_voice_choices import encode
from continuous import EXTENDED, render
from negotiate import UnsupportedPhonemes, run
from reuse import previous

TAP = SH + ["--tap-r"]


def kara(ticks=120):
    score = json.loads(pair("s", ticks))
    score["song"]["title"] = score["lyrics"]["phrases"][0]["text"] = "から"
    unit = score["lyrics"]["units"][1]
    unit.update(text="ら", pronunciation="ラ")
    unit["phonetics"][0]["symbols"] = ["ɾ", "a"]
    score["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"][2]["symbol"] = "ɾ"
    return encode(score)


def sky(midi):
    score = json.loads(voice())
    score["song"]["title"] = score["lyrics"]["phrases"][0]["text"] = "そらのこえ"
    for unit, text, reading, ipa in zip(score["lyrics"]["units"][:2], "そら", "ソラ", ("so", "ɾa"), strict=True):
        unit.update(text=text, pronunciation=reading)
        unit["phonetics"][0]["symbols"] = list(ipa)
    for index, track in enumerate(score["tracks"]):
        clip = track["clips"][0]
        performance = clip["vocalPerformances"][0]
        if not index:
            performance["pitchCurves"] = []
            clip["notes"][1]["pitch"] = midi
        for event, symbol in zip(performance["phonemeEvents"], "soɾanokoe" if not index else "oaooe", strict=True):
            event["symbol"] = symbol
    return encode(score)


def verify(root):
    def save(label, data, engine=TAP, prior=None, strict=True):
        return run(data, root / label, SH, routes={"voice.lead": engine}, strict=strict,
                   mix=True, reuse=root / prior if prior else None)

    try:
        save("blocked", kara(), SH)
    except UnsupportedPhonemes as exc:
        assert exc.report["unsupportedEventCount"] == 1
        assert exc.report["voices"][0]["unsupported"][0]["symbol"] == "ɾ"
    else:
        raise AssertionError("unadvertised tap accepted")
    compact = COMPACT + ["--glottal", "--velar-k", "--tap-r"]
    metrics = {}
    for name, engine, ticks in (("extended", TAP, 120), ("compact", compact, 120), ("short", compact, 4)):
        save(name, kara(ticks), engine)
        job, pcm, states = previous(root / name, 0)
        x = matched(root, [name])[name]
        assert "ɾ" in job["capabilities"]["supportedIPA"] and "r" not in job["capabilities"]["supportedIPA"]
        assert [e["startFrame"] for e in job["phonemes"]] == [21000, 24000, 78000-50*ticks, 78000]
        end = 78000-job["pcm"]["startFrame"]
        hz = pitch(x, end+4800)
        assert abs(hz-349.23) < .6
        if ticks == 4:
            assert any(x[end-200:end])
            continue
        levels = [rms(x[end+48*t:end+48*(t+6)]) for t in (-42, -20, 10)]
        metrics[name] = dict(rms=levels, vowelHz=hz)
        print(name, metrics[name], flush=True)
        assert 0 < levels[1] < .55*min(levels[0], levels[2])
    song = sky(66)
    (root / "sky.ostf").write_bytes(song)
    save("silence", song, SH, strict=False)
    save("sky", song)
    x = matched(root, ("silence", "sky"))["sky"]
    job, pcm, states = previous(root / "sky", 0)
    old = previous(root / "silence", 0)[0]
    for key in ("sourceSha256", "units", "notes", "phonemes", "pitchCurves", "pcm", "tempos"):
        assert job[key] == old[key]
    assert previous(root / "silence", 1)[1] == previous(root / "sky", 1)[1]
    for i, frame in ((2, 54000), (3, 60000)):
        assert job["phonemes"][i]["startFrame"] == frame
        split = frame-job["pcm"]["startFrame"]
        shape = dict(job["pcm"], startFrame=frame, frameCount=job["pcm"]["frameCount"]-split)
        suffix = dict(job, resume=states[i], pcm=shape, phonemes=job["phonemes"][i:])
        answer = render(suffix, job["capabilities"], EXTENDED)
        assert base64.b64decode(answer["audio"]) == pcm[2*split:]
        assert answer["checkpoints"] == states[i:]
    hz = [pitch(x, split-6000+48*t, 960) for t in (4, 36, 72, 150)]
    print("sky", hz, flush=True)
    assert abs(hz[0]-329.63) < 7 and hz[0] < hz[1] < hz[2] and abs(hz[-1]-369.99) < 1
    metrics["skyHz"] = hz
    save("down", sky(62))
    modes = save("partial", sky(62), prior="sky")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    assert previous(root / "partial", 0) == previous(root / "down", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "down/mix.wav").read_bytes()
    (root / "measurements.json").write_bytes(encode(metrics))
    print("Verified tap, short gate, two resumes, unchanged harmony and partial mix")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
