"""Switch the lead on a shared five-language score and measure a mapped vowel pair."""
import base64
import json
import math
from pathlib import Path
import sys
import tempfile

from check_join import rms
from check_legato import matched
from check_mapping import SCORE
from check_voice_choices import encode
from continuous import COMPACT, render
from mixed_entries import FULL, SMALL, entries, mapping, sing
from ostf_sdk._offline_singing import _requests
from negotiate import UnsupportedPhonemes, run
from reuse import previous


def frequency(samples, start, target):
    # Local period error around the written note, including C5.
    def error(lag):
        return sum((samples[i]-samples[i+lag])**2 for i in range(start, start+2400))
    center = round(48000/target)
    lag = min(range(center-8, center+9), key=error)
    a, b, c = [error(i) for i in (lag-1, lag, lag+1)]
    return 48000/(lag+.5*(a-c)/(a-2*b+c))


def verify(root):
    score = json.loads(SCORE)
    clip = score["tracks"][0]["clips"][0]
    # Leave 125 ms for a breath before the English vowel.
    clip["vocalPerformances"][0]["phonemeEvents"][1]["duration"] -= 120
    data = encode(score)
    (root / "mixed-rest.ostf").write_bytes(data)
    caps, policy = mapping(SMALL)
    lead = _requests(data)[0]
    assert entries(lead, caps, policy) == ["a.lead.3"]
    for fields in (dict(symbol="i"), dict(startFrame=156001), dict(namespace="custom")):
        phones = list(lead["phonemes"])
        phones[5] = dict(phones[5], **fields)
        assert not entries(dict(lead, phonemes=phones), caps, policy)
    try:
        run(data, root / "blocked", FULL, routes={"voice.lead": SMALL}, strict=True)
    except UnsupportedPhonemes as exc:
        issues = exc.report["voices"][0]["unsupported"]
        assert [i["symbol"] for i in issues] == ["ɯ", "ɑ", "y", "ɛ"]
        assert not (root / "blocked").exists()
    else:
        raise AssertionError("strict mode missed unsupported IPA")
    run(data, root / "extended", FULL, strict=True, mix=True)
    merged = sing(data, root / "merged", root / "extended", separate=False)
    marked = sing(data, root / "separate", root / "merged")
    for reports in (merged, marked):
        assert [r["mode"] for r in reports] == ["full", "reused"]
        changes = [(d["language"], d["source"], d["requested"]) for d in reports[0]["ipaDecisions"]
                   if d["action"] == "approximation"]
        assert changes == [("ja", "ɯ", "u"), ("en", "ɑ", "a"), ("zh", "y", "i"), ("fr", "ɛ", "e")]
        assert all(d["action"] == "native" for d in reports[1]["ipaDecisions"])
    assert merged[0]["ipaDecisions"] == marked[0]["ipaDecisions"]
    labels = ("extended", "merged", "separate")
    tracks = matched(root, labels)
    original = previous(root / "extended", 0)[0]
    job, pcm, states = previous(root / "separate", 0)
    assert job["capabilities"]["reattackEvents"] == ["a.lead.3"]
    assert job["tempos"] == [{"at": 0, "bpm": 120}, {"at": 1440, "bpm": 60}]
    origin = job["pcm"]["startFrame"]
    split = 156000-origin
    metrics = {}
    for label, samples in tracks.items():
        current = previous(root / label, 0)[0]
        for key in ("sourceSha256", "units", "notes", "pitchCurves", "pcm", "tempos"):
            assert current[key] == original[key]
        assert previous(root / label, 1)[1] == previous(root / "extended", 1)[1]
        for source, event in zip(original["phonemes"], current["phonemes"], strict=True):
            assert event == dict(source, symbol=event["symbol"])
            assert rms(samples[event["startFrame"]-origin:event["endFrame"]-origin]) > 100
        assert not any(samples[54000-origin:60000-origin])
        hz = [frequency(samples, frame-origin+4800, target)
              for frame, target in ((108000, 523.25), (156000, 493.88))]
        assert abs(hz[0]-523.25) < 1 and abs(hz[1]-493.88) < 1
        metrics[label] = dict(hz=hz, entryRms=rms(samples[split:split+192]))
        print(label, metrics[label], flush=True)
    a, b = tracks["merged"], tracks["separate"]
    assert a[:split-1152] == b[:split-1152] and a[split+1536:] == b[split+1536:]
    db = 20*math.log10(metrics["separate"]["entryRms"]/metrics["merged"]["entryRms"])
    assert -10 < db < -6
    metrics["changeDb"] = db
    shape = dict(job["pcm"], startFrame=156000, frameCount=job["pcm"]["frameCount"]-split)
    suffix = dict(job, resume=states[5], pcm=shape, phonemes=job["phonemes"][5:])
    result = render(suffix, job["capabilities"], COMPACT)
    assert base64.b64decode(result["audio"]) == pcm[2*split:]
    assert result["checkpoints"] == states[5:]
    clip["notes"][-1]["pitch"] -= 2
    edited = encode(score)
    modes = sing(edited, root / "partial", root / "separate")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    sing(edited, root / "fresh")
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    (root / "measurements.json").write_bytes(encode(metrics))
    print("Verified five tags, four explicit approximations, re-entry, resume and partial mix", db)


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
