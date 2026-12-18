"""Compare explicit ç against an approved h substitution on the same two voices."""
import base64
import json
from pathlib import Path
import struct
import sys
import tempfile
import wave

from blue_sky import engine, score
from check_alveolar_t import high_share
from check_blue_sky import matched_mix
from check_join import rms
from check_legato import matched
from check_mixed_entries import frequency
from check_voice_choices import encode
from continuous import PROFILES, render
from negotiate import UnsupportedPhonemes, run
from reuse import previous


def verify(root):
    song = json.loads(score())
    song["lyrics"]["units"][8]["phonetics"][0]["symbols"] = ["ç", "i"]
    for track in song["tracks"]:
        event = track["clips"][0]["vocalPerformances"][0]["phonemeEvents"][15]
        assert event["symbol"] == "h"
        event["symbol"] = "ç"
    source = encode(song)
    (root / "hi.ostf").write_bytes(source)

    def save(label, data=source, native=True, **kwargs):
        flags = ["--palatal-h"] if native else []
        return run(data, root / label, engine("compact-wide")+flags,
                   routes={"voice.lead": engine("extended")+flags}, strict=True, mix=True, **kwargs)

    try:
        save("blocked", native=False)
        raise AssertionError("unsupported phone accepted")
    except UnsupportedPhonemes as exc:
        report = exc.report
        assert report["unsupportedEventCount"] == 2
        assert all(v["unsupported"][0]["symbol"] == "ç" for v in report["voices"])
    mapping = encode(dict(format="ipa-map/1", engines={
        v["capabilities"]["engineId"]: [{"language": "ja", "from": "ç", "to": "h"}]
        for v in report["voices"]}))
    (root / "fallback.json").write_bytes(mapping)
    save("before", native=False, ipa_map=mapping)
    reports = save("after", reuse=root / "before")
    assert [r["mode"] for r in reports] == ["full", "full"]
    tracks = matched(root, ("before", "after"))
    matched_mix(root)
    metrics = {}
    for i, name in enumerate(("extended", "compact-wide")):
        job, pcm, states = previous(root / "after", i)
        old, raw, _ = previous(root / "before", i)
        for key in ("sourceSha256", "notes", "units", "pitchCurves", "tempos", "pcm"):
            assert old[key] == job[key]
        assert not job["unsupported"] and not reports[i]["diagnostics"]
        origin = job["pcm"]["startFrame"]
        a, b = (struct.unpack(f"<{len(z)//2}h", z) for z in (raw, pcm))
        consonant, vowel = job["phonemes"][15:17]
        assert old["phonemes"][15]["symbol"] == "h" and consonant["symbol"] == "ç"
        assert (consonant["startFrame"], consonant["endFrame"]) == (100320, 103200)
        assert (vowel["symbol"], vowel["startFrame"], vowel["endFrame"]) == ("i", 103200, 107520)
        start, end = 100320-origin, 103200-origin
        assert a[:start] == b[:start] and max(map(abs, b)) < 32767
        shares = [sum(high_share(x[j:j+240]) for j in range(start+720, end-864, 240))/6
                  for x in (a, b)]
        expected = 440 * 2**(-9*i/12)
        hz = frequency(b, end+960, expected)
        metrics[name] = dict(highShare=shares, vowelHz=hz, rms=[rms(x[start:end]) for x in (a, b)])
        print(name, metrics[name], flush=True)
        assert shares[1] > shares[0] and abs(hz-expected) < 2
        for k in (15, 16):
            first = states[k]["frame"]
            offset = first-origin
            shape = dict(job["pcm"], startFrame=first, frameCount=job["pcm"]["frameCount"]-offset)
            part = dict(job, resume=states[k], pcm=shape, phonemes=job["phonemes"][k:])
            reply = render(part, job["capabilities"], PROFILES[name])
            assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
            assert reply["checkpoints"] == states[k:]
    song["tracks"][0]["clips"][0]["notes"][8]["pitch"] -= 2
    changed = encode(song)
    modes = save("partial", changed, reuse=root / "after")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    save("fresh", changed)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    (root / "measurements.json").write_bytes(encode(metrics))
    with wave.open(str(root / "hi-ab.wav"), "wb") as stream:
        stream.setparams((1, 2, 48000, 0, "NONE", "NONE"))
        for label in ("before", "after"):
            clip = tracks[label][67200-origin:146400-origin]
            scale = min(map(rms, tracks.values()))/rms(tracks[label])
            stream.writeframes(struct.pack(f"<{len(clip)}h", *(round(v*scale) for v in clip)))
    print("Verified diagnostics, timing, pitch, resumes and partial duet")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
