"""Measure how quickly long and short palatal syllables reach their vowel."""
import base64
import json
import math
from pathlib import Path
import struct
import sys
import tempfile
import wave

from blue_sky import engine, score
from check_blue_sky import frame
from check_join import rms
from check_release_bridge import dip
from check_legato import matched
from check_mixed_entries import frequency
from check_nasal_n import amplitude
from check_voice_choices import encode
from continuous import PROFILES, render
from negotiate import run
from reuse import previous

STARTS = (0, 480, 960, 1920, 2160, 2400)
VOWELS = "auoauo"


def phrase():
    song = json.loads(score())
    lyrics = song["lyrics"]
    song["song"]["title"] = lyrics["phrases"][0]["text"] = "ひゃひゅひょ"*2
    lyrics["units"] = lyrics["units"][:6]
    lyrics["alignments"] = [a for a in lyrics["alignments"] if a["unitIds"][0] in
                            {u["id"] for u in lyrics["units"]}]
    for unit, small, kana, vowel in zip(lyrics["units"], "ゃゅょ"*2, "ャュョ"*2, VOWELS, strict=True):
        unit.update(text="ひ"+small, pronunciation="ヒ"+kana)
        unit["phonetics"][0]["symbols"] = ["ç", vowel]
    for track, pitch in zip(song["tracks"], (65, 60), strict=True):
        clip = track["clips"][0]
        perf = clip["vocalPerformances"][0]
        clip.update(duration=2640, notes=clip["notes"][:6])
        perf.update(pitchCurves=[], phonemeEvents=[])
        for i, (note, at, v) in enumerate(zip(clip["notes"], STARTS, VOWELS, strict=True)):
            length = 384 if i < 3 else 144
            note.update(start=at, duration=length+96, pitch=pitch)
            for j, symbol in enumerate(("ç", v)):
                perf["phonemeEvents"].append(dict(id=f"{note['id']}.p{j}", noteId=note["id"],
                    unitId=f"sky.u{i}", alphabet="ipa", symbol=symbol,
                    start=at if j else at-96, duration=length if j else 96))
    return encode(song)


def distance(x, edge, hz):
    # Cosine distance between harmonic magnitudes at 20–40 and 60–80 ms.
    def harmonics(at):
        return [amplitude(x[at:at+960], hz*k) for k in range(1, 13)]
    a, b = harmonics(edge+960), harmonics(edge+2880)
    return 1-sum(v*w for v, w in zip(a, b))/(math.hypot(*a)*math.hypot(*b))


def verify(root):
    source = phrase()
    (root / "opening.ostf").write_bytes(source)

    def save(label, data=source, prior=None, short=True):
        flags = ["--palatal-h"] + (["--palatal-opening"] if short else [])
        return run(data, root / label, engine("compact-wide")+flags, strict=True, mix=True,
                   routes={"voice.lead": engine("extended")+flags}, reuse=root / prior if prior else None)

    save("before", short=False)
    assert [r["mode"] for r in save("after", prior="before")] == ["full", "full"]
    matched(root, ("before", "after"))
    with wave.open(str(root / "opening-ab.wav"), "wb") as stream:
        stream.setparams((1, 2, 48000, 0, "NONE", "NONE"))
        for label in ("before", "after"):
            with wave.open(str(root / (label+".wav")), "rb") as f:
                stream.writeframes(f.readframes(f.getnframes()))
            if label == "before":
                stream.writeframes(bytes(48000))
    metrics = {}
    for i, name in enumerate(("extended", "compact-wide")):
        job, pcm, states = previous(root / "after", i)
        old, raw, _ = previous(root / "before", i)
        for key in ("sourceSha256", "notes", "units", "phonemes", "tempos", "pcm"):
            assert old[key] == job[key]
        origin = job["pcm"]["startFrame"]
        a, b = (struct.unpack(f"<{len(z)//2}h", z) for z in (raw, pcm))
        assert max(map(abs, b)) < 32767
        hz = 440*2**((-4 if not i else -9)/12)
        rows = []
        for k, at in enumerate(STARTS):
            c, v = job["phonemes"][2*k:2*k+2]
            assert c["startFrame"] == frame(at-96) and c["endFrame"] == v["startFrame"] == frame(at)
            assert v["endFrame"] == frame(at+(384 if k < 3 else 144))
            edge = frame(at)-origin
            # The power follower retains the changed onset. Measure its residual gain.
            levels = [rms(x[edge+2880:edge+3840]) for x in (a, b)]
            delta = 20*math.log10(levels[1]/levels[0])
            measured = frequency(b, edge+1560, hz)
            rows.append([distance(x, edge, hz) for x in (a, b)]+[measured, delta]
                        + [dip(x[edge-480:edge+1920]) for x in (a, b)])
        print(name, [[round(n, 5) for n in row] for row in rows], flush=True)
        assert all(new < old and abs(f-hz) < .5 and abs(db) < 1 for old, new, f, db, *_ in rows)
        assert max(r[5] for r in rows) < 3
        metrics[name] = rows
        for k in (1, 7, 9, 11):
            first = states[k]["frame"]
            offset = first-origin
            shape = dict(job["pcm"], startFrame=first, frameCount=job["pcm"]["frameCount"]-offset)
            part = dict(job, resume=states[k], pcm=shape, phonemes=job["phonemes"][k:])
            reply = render(part, job["capabilities"], PROFILES[name])
            assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
            assert reply["checkpoints"] == states[k:]
    assert sum(r[5] for rows in metrics.values() for r in rows) < sum(
        r[4] for rows in metrics.values() for r in rows)
    edited = json.loads(source)
    edited["tracks"][0]["clips"][0]["notes"][4]["pitch"] += 2
    changed = encode(edited)
    assert [r["mode"] for r in save("partial", changed, "after")] == ["partial", "reused"]
    save("fresh", changed)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    (root / "measurements.json").write_bytes(encode(metrics))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
