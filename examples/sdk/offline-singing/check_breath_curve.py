"""Keep an aspirated entry independent of the next note's pitch spelling."""
import base64
import json
import math
from pathlib import Path
import sys
import tempfile

from check_join import rms
from check_mixed_curve import SUPPORT
from check_palatal_flow import compare, samples
from check_rounded_bend import rounded
from check_voice_choices import encode
from continuous import PROFILES, render
from mixed_entries import BASE, FULL, OPTIONS
from negotiate import run
from reuse import previous


def phrase(offset=-200, gap=120):
    score = json.loads(rounded())
    lyrics = score["lyrics"]
    lyrics["phrases"][0]["text"] = "す ah い où est"
    lyrics["units"][2].update(text="い", pronunciation="イ",
                              phonetics=[dict(alphabet="ipa", language="ja", symbols=["i"])])
    for track in score["tracks"]:
        clip = track["clips"][0]
        perf = clip["vocalPerformances"][0]
        events = perf["phonemeEvents"]
        events[:] = [e for e in events if e["id"] != "s.lead.2"]
        if track is score["tracks"][0]:
            events[2]["duration"] = 960-gap
            clip["notes"][3]["pitch"] = 76-offset//100
            for point, value in zip(perf["pitchCurves"][-1]["points"], (offset, offset+100), strict=True):
                point["value"] = value
    return encode(score)


def levels(pcm, cut):
    x = samples(pcm)
    return [20*math.log10(rms(x[cut+t*48:cut+(t+10)*48])/32768) for t in (0, 10, 20, 40, 80)]


def check(root, baseline=None):
    data = phrase()
    (root / "breath.ostf").write_bytes(data)
    results = {}
    for name in ("extended", "compact-wide"):
        cmd = BASE+[name]+OPTIONS+SUPPORT+["--vowel-blend", "--curve-join"]
        def save(label, source=data, prior=None):
            return run(source, root / label, FULL+SUPPORT, routes={"voice.lead": cmd},
                       strict=True, mix=True, reuse=root / prior if prior else None)
        save(name, prior="extended" if name != "extended" else None)
        job, pcm, states = previous(root / name, 0)
        profile = PROFILES[name]
        caps = job["capabilities"]
        origin = job["pcm"]["startFrame"]
        cut = states[3]["frame"]-origin
        assert states[3]["frame"] == 108000 and states[4]["frame"] == 156000
        assert not any(pcm[2*(cut-6000):2*cut])
        # Disabling only the join must not change the breath a second earlier.
        isolated = render(job, dict(caps, curveJoin=False), profile)
        assert base64.b64decode(isolated["audio"])[:2*(cut+2016)] == pcm[:2*(cut+2016)]
        row = results[name] = dict(after=levels(pcm, cut))
        if baseline:
            old, raw, _ = previous(baseline / name, 0)
            for field in ("sourceSha256", "notes", "phonemes", "units", "pitchCurves", "pcm"):
                assert old[field] == job[field]
            assert raw[:2*cut] == pcm[:2*cut]
            row["before"] = levels(raw, cut)
            assert row["before"][0]-row["after"][0] > 10
            compare(root / (name+"-ab.wav"), (samples(raw), samples(pcm)))
        print(name, row, flush=True)
        for i in (3, 4):
            start = states[i]["frame"]
            offset = start-origin
            shape = dict(job["pcm"], startFrame=start, frameCount=job["pcm"]["frameCount"]-offset)
            part = dict(job, resume=states[i], pcm=shape, phonemes=job["phonemes"][i:])
            reply = render(part, caps, profile)
            assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
            assert reply["checkpoints"] == states[i:]
        # Same absolute pitch with another MIDI base and curve offset.
        respelled = phrase(200)
        modes = save(name+"-partial", respelled, name)
        assert [r["mode"] for r in modes] == ["partial", "reused"]
        save(name+"-fresh", respelled)
        updated = previous(root / (name+"-partial"), 0)
        assert updated == previous(root / (name+"-fresh"), 0)
        assert updated[1] == pcm
        assert (root / (name+"-partial/mix.wav")).read_bytes() == (root / (name+"-fresh/mix.wav")).read_bytes()
        # With no rest, positive cents used to read an uninitialized air seed.
        save(name+"-connected", phrase(200, gap=0))
        connected, joined, points = previous(root / (name+"-connected"), 0)
        assert connected["phonemes"][2]["endFrame"] == points[3]["frame"]
        for request, audio in ((job, pcm), (connected, joined)):
            notes = [dict(n, midi=76) if n["id"] == "lead.3" else n for n in request["notes"]]
            curves = [dict(c, points=[dict(p, value=100*i) for i, p in enumerate(c["points"])])
                      if c["targetNoteId"] == "lead.3" else c for c in request["pitchCurves"]]
            reply = render(dict(request, notes=notes, pitchCurves=curves), caps, profile)
            assert base64.b64decode(reply["audio"]) == audio
    (root / "measurements.json").write_bytes(encode(results))

if __name__ == "__main__":
    if len(sys.argv) in (2, 3):
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        check(folder, Path(sys.argv[2]) if len(sys.argv) == 3 else None)
    else:
        with tempfile.TemporaryDirectory() as folder:
            check(Path(folder))
