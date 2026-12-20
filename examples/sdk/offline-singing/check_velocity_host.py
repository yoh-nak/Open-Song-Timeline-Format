"""Compare a soft vowel with and without a short preceding rest."""
from pathlib import Path
import json
import secrets
import sys
import wave

from velocity_host import apply, digest, soften

from check_linked_i_body import (SINGERS, blind, check_pack, check_page, command, db,
                                 encode, engine, listen, page, phrase, previous, run,
                                 samples, verify_time)


def score(gap):
    data = json.loads(phrase(72))
    clip = data["tracks"][1]["clips"][0]
    notes = clip["notes"]
    for note, pitch in zip(notes[10:14], (62, 65, 72, 69), strict=True):
        note["pitch"] = pitch
    notes[12]["velocity"] = 48
    notes[11]["duration"] -= gap
    clip["vocalPerformances"][0]["phonemeEvents"][23]["duration"] -= gap
    return encode(data)


def render(root):
    for singer in SINGERS:
        prior = None
        for gap in (0, 16, 64, 128):
            name = f"{singer}-{gap}"
            data = score(gap)
            (root/f"{name}.ostf").write_bytes(data)
            dest = root/f"{name}-base"
            reports = run(data, dest, engine(True),
                          routes={"voice.lower": command(singer)+["--linked-i-body"]},
                          strict=True, mix=True, reuse=prior)
            print(name, [r["mode"] for r in reports], flush=True)
            prior = dest


def read(path):
    with wave.open(str(path), "rb") as w:
        assert w.getparams()[:4] == (1, 2, 48000, 278711)
        return w.readframes(278711)


def verify(root):
    trials = []
    for singer in SINGERS:
        for gap in (0, 16, 64, 128):
            name = f"{singer}-{gap}"
            old, new = root/f"{name}-base", root/f"{name}-revised"
            source = (root/f"{name}.ostf").read_bytes()
            assert source == score(gap)
            if not new.exists():
                apply(source, old, new)
            audit = json.loads((new/"velocity.json").read_bytes())
            assert audit["sourceSha256"] == digest(source)
            lead, main, _ = previous(old, 0)
            job, dry, _ = previous(old, 1)
            data = json.loads(source)
            verify_time(lead, data, 0)
            verify_time(job, data, 1)
            assert lead["pcm"] == job["pcm"] and read(new/"0.wav") == main
            assert audit["stems"][0]["changes"] == []
            wet = read(new/"1.wav")
            row, = audit["stems"][1]["changes"]
            assert row["noteId"] == "lower.12" and row["gainDb"] == -6
            u, i, s = job["phonemes"][23:26]
            assert i["startFrame"] == 177911 and i["endFrame"] == s["startFrame"] == 183551
            assert i["startFrame"]-u["endFrame"] == gap*15
            a = i["startFrame"]-job["pcm"]["startFrame"]
            b = a+5640
            assert not any(wet[2*(a-gap*15):2*a])
            assert dry[:2*a+2] == wet[:2*a+2] and dry[2*b-2:] == wet[2*b-2:]
            def body(x):
                return db(samples(x)[a+480:b-480])
            assert abs(body(dry)-body(wet)-6) < .001
            mix = read(new/"mix.wav")
            assert digest(mix) == audit["mixPcmSha256"]
            assert all((x+y)//2 == z for x,y,z in zip(samples(main), samples(wet),
                                                        samples(mix), strict=True))
            print(name, round(body(dry), 3), round(body(wet), 3), flush=True)
            trials.extend([(name, "lower"), (name, "duet")])
        notes = {n["id"]: n for n in data["tracks"][1]["clips"][0]["notes"]}
        target = notes["lower.12"]
        del target["velocity"]
        assert soften(job, notes, dry) == (dry, [])
        for v in (96, 127):
            target["velocity"] = v
            assert soften(job, notes, dry) == (dry, [])
        for fields in (dict(velocity=0), dict(velocity=True), dict(velocity=128),
                       dict(velocity=48, velocityDeviation=2)):
            try:
                soften(job, dict(notes, **{"lower.12": fields}), dry)
            except ValueError:
                pass
            else:
                raise AssertionError(fields)
        try:
            apply(encode(data), old, root/"stale")
        except ValueError as exc:
            assert "does not match" in str(exc) and not (root/"stale").exists()
        else:
            raise AssertionError("stale source accepted")
    blind(root, secrets.randbits(63), cases=trials, reader=listen)
    page(root, trials, frames=278711)
    check_pack(root, trials, reader=listen, frames=278711)
    check_page(root, trials, frames=278711)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    root.mkdir(parents=True)
    render(root)
    verify(root)
