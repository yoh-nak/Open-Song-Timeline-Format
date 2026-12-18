"""Sing a timed final ɴ in あおいほん and compare two closure paths."""
import base64
import json
import math
from pathlib import Path
import sys
import tempfile

from check_join import rms
from check_legato import matched
from check_melisma import pitch
from check_nasal_n import amplitude
from check_voice_choices import encode
from check_vowel_entry import ENTRY, song
from continuous import EXTENDED, render
from negotiate import UnsupportedPhonemes, run
from reuse import previous

MORA = ENTRY + ["--mora-nasal", "--syllable-slide"]
CLOSE = MORA + ["--nasal-closure"]


def book():
    score = json.loads(song())
    score["song"]["title"] = score["lyrics"]["phrases"][0]["text"] = "あおいほん"
    for unit, text, kana, ipa in zip(score["lyrics"]["units"], "あおいほん", "アオイホン",
                                     ("a", "o", "i", "ho", "ɴ"), strict=True):
        unit.update(text=text, pronunciation=kana)
        unit["phonetics"][0]["symbols"] = list(ipa)
    for index, track in enumerate(score["tracks"]):
        events = track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
        for event, symbol in zip(events, "aoihoɴ" if index == 0 else "aoioɴ", strict=True):
            event["symbol"] = symbol
    return encode(score)


def verify(root):
    source = book()
    (root / "book.ostf").write_bytes(source)

    def save(label, cmd, prior=None, data=source):
        return run(data, root / label, CLOSE, routes={"voice.lead": cmd}, strict=True,
                   mix=True, reuse=root / prior if prior else None)

    try:
        save("blocked", ENTRY)
    except UnsupportedPhonemes as exc:
        assert exc.report["unsupportedEventCount"] == 1
        assert exc.report["voices"][0]["unsupported"][0]["symbol"] == "ɴ"
    else:
        raise AssertionError("unadvertised ɴ accepted")
    assert not (root / "blocked").exists()
    save("sweep", MORA)
    reports = save("close", CLOSE, "sweep")
    assert [r["mode"] for r in reports] == ["full", "reused"]
    a, b = matched(root, ("close", "sweep")).values()
    job, pcm, states = previous(root / "sweep", 0)
    other = previous(root / "close", 0)[0]
    for key in ("sourceSha256", "units", "notes", "phonemes", "tempos", "pitchCurves", "pcm"):
        assert job[key] == other[key]
    lower = previous(root / "close", 1)
    assert lower == previous(root / "sweep", 1)
    h, o, nasal = job["phonemes"][-3:]
    frame = nasal["startFrame"]
    start = frame-job["pcm"]["startFrame"]
    assert h["endFrame"] == o["startFrame"] and o["endFrame"] == frame
    assert (frame, nasal["endFrame"]) == (204000, 252000)
    assert (frame, nasal["endFrame"]) == tuple(lower[0]["phonemes"][-1][k]
                                               for k in ("startFrame", "endFrame"))
    assert (h["startFrame"], h["endFrame"]) == (150000, 156000)
    assert a[:start-1152] == b[:start-1152] and a[start-1152:start] != b[start-1152:start]
    assert max(map(abs, b)) < 32767
    hz = pitch(b, start+4800, 2400)
    window = b[start+4800:start+7200]
    metrics = dict(hz=hz, harmonicDb=20*math.log10(amplitude(window, 2*hz)/amplitude(window, hz)),
                   sustain=[round(rms(b[i:i+4800])) for i in range(start, start+48000, 4800)],
                   boundary=[max(abs(x[i]-x[i-1]) for i in range(start-1152, start+240)) for x in (a, b)])
    metrics["last10ms"] = [round(rms(x[start-480:start])) for x in (a, b)]
    metrics["approachHz"] = [pitch(b, start-k, 720) for k in (3360, 1600, 860)]
    metrics["vibratoHz"] = [pitch(b, start+k, 1920) for k in range(21600, 40800, 2400)]
    print(metrics, flush=True)
    assert abs(hz-329.63) < .6 and metrics["harmonicDb"] < -15
    assert min(metrics["sustain"]) > 1500 and metrics["sustain"][-1] < metrics["sustain"][4]/2
    assert metrics["last10ms"][1] > 1.2*metrics["last10ms"][0]
    first, middle, last = metrics["approachHz"]
    assert 375 > first > 360 > middle > 340 > last > 320
    assert 323 < min(metrics["vibratoHz"]) < 328 and 332 < max(metrics["vibratoHz"]) < 336
    for i in (-2, -1):
        split = states[i]["frame"]-job["pcm"]["startFrame"]
        shape = dict(job["pcm"], startFrame=states[i]["frame"], frameCount=job["pcm"]["frameCount"]-split)
        part = dict(job, resume=states[i], pcm=shape, phonemes=job["phonemes"][i:])
        answer = render(part, job["capabilities"], EXTENDED)
        assert base64.b64decode(answer["audio"]) == pcm[2*split:]
        assert answer["checkpoints"] == states[i:]
    edited = json.loads(source)
    edited["tracks"][0]["clips"][0]["notes"][-1]["pitch"] += 2
    data = encode(edited)
    reports = save("partial", MORA, "sweep", data)
    assert [r["mode"] for r in reports] == ["partial", "reused"]
    save("fresh", MORA, data=data)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    (root / "measurements.json").write_bytes(encode(metrics))
    print("Verified timed mora nasal, closure, two voices, resumes and partial mix")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
