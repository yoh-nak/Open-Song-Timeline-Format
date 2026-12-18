"""Exercise the 30 ms overlap and 60 ms outgoing gate at 48 kHz."""
import base64
from copy import deepcopy
import json
from pathlib import Path
import sys
import tempfile

from check_brief_vowel_join import probe, song
from check_mixed_curve import SUPPORT
from check_palatal_flow import compare, samples
from check_voice_choices import encode
from continuous import PROFILES, render
from mixed_entries import BASE, FULL, OPTIONS
from negotiate import run
from reuse import previous


def phrase(step=0):
    score = json.loads(song(step))
    lyrics = score["lyrics"]
    lyrics["phrases"][0]["text"] = lyrics["phrases"][0]["text"].replace("雨", "ou")
    unit = lyrics["units"][3]
    unit.update(text="ou", pronunciation="ou", phonetics=[dict(alphabet="ipa", language="fr", symbols=["u"])])
    for track in score["tracks"]:
        clip = track["clips"][0]
        events = clip["vocalPerformances"][0]["phonemeEvents"]
        events[-2]["symbol"] = "u"
        for item in (clip["notes"][2], events[-3]):
            item["duration"] = 88
        for item in (clip["notes"][3], events[-2]):
            item.update(start=2008, duration=152)
    return encode(score)


def check(root):
    data = phrase()
    (root / "graded.ostf").write_bytes(data)
    results = []
    for name in ("extended", "compact-wide"):
        cmd = BASE+[name]+OPTIONS+SUPPORT+["--short-close-support", "--vowel-blend"]
        def save(label, source=data, prior=None):
            return run(source, root / label, FULL+SUPPORT, routes={"voice.lead": cmd},
                       strict=True, mix=True, reuse=root / prior if prior else None)

        save(name, prior="extended" if name != "extended" else None)
        job, pcm, states = previous(root / name, 0)
        assert previous(root / name, 1)[1] == previous(root / "extended", 1)[1]
        assert [p["symbol"] for p in job["phonemes"][4:6]] == ["i", "u"]
        assert [p["endFrame"]-p["startFrame"] for p in job["phonemes"][4:6]] == [2640, 4560]
        caps = job["capabilities"]
        profile = PROFILES[name]
        old = deepcopy(caps)
        assert old.pop("gradedCloseBlend")
        old["engineId"] = old["engineId"].replace("-shortclose3/", "-shortclose2/")
        raw = base64.b64decode(render(job, old, profile)["audio"])
        assert raw != pcm
        compare(root / (name+"-ab.wav"), (samples(raw), samples(pcm)))
        for i in (4, 5, 6):
            start = states[i]["frame"]
            offset = start-job["pcm"]["startFrame"]
            shape = dict(job["pcm"], startFrame=start, frameCount=job["pcm"]["frameCount"]-offset)
            part = dict(job, resume=states[i], pcm=shape, phonemes=job["phonemes"][i:])
            reply = render(part, caps, profile)
            assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
            assert reply["checkpoints"] == states[i:]
        part = deepcopy(job)
        for midi in (79, 83, 84):
            for note in part["notes"][2:4]:
                note["midi"] = midi
            for side, a, b in (("left", 2880, 4560), ("right", 3600, 1440)):
                def pair(settings):
                    return [probe(part, profile, settings, a-(side=="left")*d, b-(side=="right")*d, midi)
                            for d in (1, 0)]
                before, after = pair(old), pair(caps)
                print(name, midi, side, before, after, flush=True)
                assert before[1] == after[1]
                assert abs(after[1]-after[0]) < .1
                if midi == 79 and side == "left":
                    assert abs(before[1]-before[0]) > 1
                results.append(dict(singer=name, midi=midi, side=side, before=before, after=after))
        edited = phrase(1)
        modes = save(name+"-partial", edited, name)
        assert [r["mode"] for r in modes] == ["partial", "reused"]
        save(name+"-fresh", edited)
        assert previous(root / (name+"-partial"), 0) == previous(root / (name+"-fresh"), 0)
        assert (root / (name+"-partial/mix.wav")).read_bytes() == (root / (name+"-fresh/mix.wav")).read_bytes()
    (root / "measurements.json").write_bytes(encode(results))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        check(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            check(Path(folder))
