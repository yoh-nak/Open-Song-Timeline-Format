"""Separate native vowel contrast from transition smoothing in mixed.ostf."""
import base64
import json
from pathlib import Path
import sys
import tempfile

from check_high_vowels import harmonics
from check_legato import matched
from check_mapping import MAP, SCORE
from check_mixed_entries import frequency
from check_unrounded_ku import singer
from check_voice_choices import encode
from check_vowel_blend import levels
from continuous import COMPACT_UNROUNDED, COMPACT_WIDE, render
from negotiate import UnsupportedPhonemes, exchange, run
from ostf_sdk._offline_singing import _requests
from ostf_sdk._singing_transport import _VERSION
from reuse import previous


def verify(root):
    original = _requests(SCORE)[0]
    fixed = singer("extended")
    limited = singer("compact-unrounded")
    direct = singer("compact-wide")
    smooth = direct+["--vowel-blend"]
    assert all(COMPACT_WIDE[s] == f for s, f in COMPACT_UNROUNDED.items())
    rows = json.loads(MAP)["engines"]["formants-compact/1"]
    rules = {}
    for cmd in (limited, direct, smooth):
        caps = exchange(cmd, dict(protocol=_VERSION, operation="capabilities"))
        rules[caps["engineId"]] = rows
    assert len(rules) == 3
    policy = encode(dict(format="ipa-map/1", engines=rules))
    (root / "map.json").write_bytes(policy)

    def save(label, cmd, prior=None, data=SCORE, mapping=policy):
        return run(data, root / label, fixed, routes={"voice.lead": cmd}, strict=True,
                   ipa_map=mapping, mix=True, reuse=root / prior if prior else None)

    try:
        save("blocked", limited, mapping=None)
    except UnsupportedPhonemes as exc:
        report = exc.report
        assert report["unsupportedEventCount"] == 3
        assert [v["symbol"] for v in report["voices"][0]["unsupported"]] == ["ɑ", "y", "ɛ"]
        (root / "preflight.json").write_bytes(encode(report))
    else:
        raise AssertionError("missing IPA accepted")
    assert not (root / "blocked").exists()
    decisions = {}
    prior = None
    for name, cmd in (("mapped", limited), ("direct", direct), ("smooth", smooth)):
        reports = save(name, cmd, prior)
        if prior:
            assert [r["mode"] for r in reports] == ["full", "reused"]
        job, pcm, states = previous(root / name, 0)
        assert previous(root / name, 1) == previous(root / "mapped", 1)
        for key in ("sourceSha256", "units", "notes", "pitchCurves", "tempos", "pcm"):
            assert job[key] == original[key]
        choices = reports[0]["ipaDecisions"]
        decisions[name] = choices
        assert {d["language"] for d in choices} == {"ja", "en", "es", "zh", "fr"}
        assert not reports[0]["diagnostics"] and not job["unsupported"]
        if name == "mapped":
            assert [(d["source"], d["requested"]) for d in choices if d["action"] == "approximation"] == [
                ("ɑ", "a"), ("y", "i"), ("ɛ", "e")]
        else:
            assert all(d["action"] == "native" for d in choices)
            assert job["phonemes"] == original["phonemes"]
        prior = name
    (root / "decisions.json").write_bytes(encode(decisions))
    tracks = matched(root, decisions)
    origin = job["pcm"]["startFrame"]
    metrics = {}
    for i, midi in ((2, 71), (5, 71), (6, 69)):
        phone = job["phonemes"][i]
        frame = phone["startFrame"]
        assert frame == {2: 60000, 5: 156000, 6: 204000}[i]
        split = frame-origin
        target = 440*2**((midi-69)/12)
        values = {}
        for name, samples in tracks.items():
            assert max(map(abs, samples)) < 32767
            hz = frequency(samples, split+7200, target)
            assert abs(hz-target) < 1
            spectrum = harmonics(samples, split, midi)
            values[name] = dict(hz=hz, harmonicsDbfs=spectrum, **levels(samples, split))
        a, b, c = values.values()
        # Compare harmonic shape independent of overall gain, relative to H1.
        contrast = max(abs((x-a["harmonicsDbfs"][0])-(y-b["harmonicsDbfs"][0]))
                       for x, y in zip(a["harmonicsDbfs"], b["harmonicsDbfs"]))
        print(frame, contrast, b["excessDb"], c["excessDb"], c["hz"], flush=True)
        assert contrast > 4
        assert c["excessDb"] < .35*b["excessDb"]
        assert min(c["dbfs"]) >= min(b["dbfs"])-1
        metrics[phone["symbol"]] = dict(frame=frame, contrastDb=contrast, paths=values)
        shape = dict(job["pcm"], startFrame=frame, frameCount=job["pcm"]["frameCount"]-split)
        part = dict(job, resume=states[i], pcm=shape, phonemes=job["phonemes"][i:])
        result = render(part, job["capabilities"], COMPACT_WIDE)
        assert base64.b64decode(result["audio"]) == pcm[2*split:]
        assert result["checkpoints"] == states[i:]
    assert tracks["direct"][:60000-origin-1440] == tracks["smooth"][:60000-origin-1440]
    edited = json.loads(SCORE)
    edited["tracks"][0]["clips"][0]["notes"][3]["pitch"] += 2
    changed = encode(edited)
    modes = save("partial", smooth, "smooth", changed)
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    save("fresh", smooth, data=changed)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    save("no-map", smooth, mapping=None)
    assert previous(root / "no-map", 0) == previous(root / "smooth", 0)
    assert (root / "no-map/mix.wav").read_bytes() == (root / "smooth/mix.wav").read_bytes()
    # Switch only the lower singer. No map is installed on either voice.
    both = run(SCORE, root / "both", smooth, strict=True, mix=True, reuse=root / "no-map")
    assert [r["mode"] for r in both] == ["reused", "full"]
    assert previous(root / "both", 0) == previous(root / "no-map", 0)
    for i, request in enumerate(_requests(SCORE)):
        native, audio, _ = previous(root / "both", i)
        assert not native["unsupported"] and not both[i]["diagnostics"]
        assert native["phonemes"] == request["phonemes"] and native["pcm"] == request["pcm"]
        for event in native["phonemes"]:
            start = event["startFrame"]-native["pcm"]["startFrame"]
            end = event["endFrame"]-native["pcm"]["startFrame"]
            assert any(audio[2*start:2*end])
    (root / "measurements.json").write_bytes(encode(metrics))
    print("Verified native vowels, three joins, resumes, no-map mix and partial edit")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
