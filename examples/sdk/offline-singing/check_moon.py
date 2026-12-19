"""Cross-language nasal transitions in a two-voice crescent moon phrase."""
import base64
import json
from pathlib import Path
import secrets
import sys
import wave

from blind_phrase import blind
from blue_sky import score
from check_blind_phrase import check_pack
from check_mixed_entries import frequency
from check_long_breath import db
from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from continuous import PROFILES, render
from negotiate import run
from reuse import previous
from wind_song import encode, lead_choices, supported_lead

TEXT = "なみのまに、みかづきうかぶ。Mi mano te toca"
WORDS = list("なみのまにみかづきうかぶ")+"Mi ma no te to ca".split()
READINGS = list("ナミノマニミカヅキウカブ")+"mi ma no te to ka".split()
IPA = "na mi no ma ni mi ka zɯ ki ɯ ka bɯ mi ma no te to ka".split()
LEAD = (64, 67, 69, 64, 62, 69, 67, 65, 64, 65, 67, 64, 69, 67, 65, 64, 62, 60)
LOW = (52, 55, 57, 52, 50, 57, 55, 53, 52, 53, 55, 52, 57, 55, 53, 52, 50, 48)


def moon(final=60):
    data = json.loads(score())
    lyrics = data["lyrics"]
    data["song"]["title"] = lyrics["phrases"][0]["text"] = TEXT
    for i, unit in enumerate(lyrics["units"]):
        variants = [IPA[i]] + ([IPA[i].replace("ɯ", "u")] if "ɯ" in IPA[i] else [])
        unit.update(text=WORDS[i], pronunciation=READINGS[i],
                    phonetics=[dict(language="ja" if i < 12 else "es", alphabet="ipa",
                                    symbols=list(variant)) for variant in variants])
    for track, pitches in zip(data["tracks"], (LEAD[:-1]+(final,), LOW), strict=True):
        clip = track["clips"][0]
        events = clip["vocalPerformances"][0]["phonemeEvents"] = []
        for i, (note, midi, phones) in enumerate(zip(clip["notes"], pitches, IPA, strict=True)):
            note["pitch"] = midi
            if i in (4, 11):
                note["duration"] -= 4  # 244 ticks to the next note, including 144 of /m/.
            advance = 144 if i in (5, 12) else 96 if len(phones) == 2 else 0
            if i and i not in (5, 12):
                events[-1]["duration"] -= advance
            for j, symbol in enumerate(phones):
                early = advance and j == 0
                events.append(dict(id=f"{note['id']}.p{j}", unitId=lyrics["units"][i]["id"],
                                   noteId=note["id"], alphabet="ipa", symbol=symbol,
                                   start=note["start"]-(advance if early else 0),
                                   duration=advance if early else note["duration"]))
    return encode(data)


def command(name, revised):
    flags = supported_lead(name)+["--nasal-slide", "--nasal-curve", "--nasal-n-support", "--bilabial-b"]
    return flags+(["--nasal-register", "--nasal-reentry"] if revised else [])


def save(root, label, name, revised, prior=None, final=60):
    data = moon(final)
    reports = run(data, root / label, command("compact-wide", revised),
                  routes={"voice.lead": command(name, revised)}, strict=True, mix=True,
                  voice_choices={"voice.lead": lead_choices(data)}, reuse=root / prior if prior else None)
    modes = [r["mode"] for r in reports]
    print(label, modes, flush=True)
    return modes


def prepare(root):
    root.mkdir(parents=True, exist_ok=False)
    (root / "moon.ostf").write_bytes(moon())
    (root / "lead.json").write_bytes(lead_choices(moon()))
    for mode in ("base", "revised"):
        for name in ("extended", "compact"):
            prior = "extended-"+mode if name == "compact" else None
            modes = save(root, name+"-"+mode, name, mode == "revised", prior)
            assert modes == ["full", "reused" if prior else "full"]
    for label, prior in (("edit", "compact-revised"), ("fresh", None)):
        modes = save(root, label, "compact", True, prior, 62)
        assert modes == (["partial", "reused"] if prior else ["full", "full"])


def take(folder, part):
    if part != "duet":
        return samples(previous(folder, int(part == "lower"))[1])
    with wave.open(str(folder / "mix.wav"), "rb") as stream:
        assert stream.getparams()[:4] == (1, 2, 48000, 211680)
        return samples(stream.readframes(211680))


def body(x):
    # Compare 40–60 ms of /m/ to 0–20 ms of /i/.
    return db(x, 1920, 960)-db(x, 4320, 960)


def verify(root):
    results = {}
    assert moon() == (root / "moon.ostf").read_bytes()
    assert take(root / "edit", "duet") == take(root / "fresh", "duet")
    for i in (0, 1):
        assert previous(root / "edit", i) == previous(root / "fresh", i)
    for mode in ("base", "revised"):
        assert previous(root / ("extended-"+mode), 1) == previous(root / ("compact-"+mode), 1)
    for name, i in (("extended", 0), ("compact", 0), ("compact-wide", 1)):
        singer = "extended" if i else name
        label = root / (singer+"-revised")
        old, raw, _ = previous(root / (singer+"-base"), i)
        job, pcm, states = previous(label, i)
        caps = job["capabilities"]
        assert caps["nasalRestBalance"] and old["phonemes"] == job["phonemes"]
        assert job["pcm"]["startFrame"] == 21600 and job["pcm"]["frameCount"] == 211200
        assert [t["bpm"] for t in job["tempos"]] == [120, 100, 80]
        assert caps["timing"] == old["capabilities"]["timing"]
        if not i:
            report = json.loads((label / "0.report.json").read_bytes())
            assert [c["candidateRank"] for c in report["ipaCandidates"]] == [2 if name == "compact" else 1]*3
            assert report["ipaDecisions"][-1]["language"] == "es"
        x, y = samples(raw), samples(pcm)
        connected = db(y, 18000, 960)-db(x, 18000, 960)
        assert (connected == 0 if i else 2 < connected < 3)
        rows = []
        for index, at in ((10, 70080), (23, 142080)):
            edge = at-21600
            assert states[index]["frame"] == at and states[index+1]["frame"] == at+4320
            assert not any(y[edge-3000:edge]) and any(y[edge-3480:edge-3000])
            part = suffix(job, states[index], index)
            reply = render(part, caps, PROFILES[name])
            assert base64.b64decode(reply["audio"]) == pcm[2*edge:]
            assert reply["checkpoints"] == states[index:]
            rises = [db(z, edge+480, 480)-db(z, edge, 480) for z in (x, y)]
            assert rises[0] > rises[1] > 0
            # Isolate the combined adjustment with both individual features on.
            phones = part["phonemes"][:3]
            shape = dict(part["pcm"], frameCount=phones[-1]["endFrame"]-at)
            probe = dict(part, pcm=shape, phonemes=phones)
            checked = samples(base64.b64decode(render(probe, caps, PROFILES[name])["audio"]))
            assert checked[:6000] == y[edge:edge+6000]
            free = dict(caps, nasalRestBalance=False)
            direct = samples(base64.b64decode(render(probe, free, PROFILES[name])["audio"]))
            revised = y[edge:edge+8640]
            delta = [body(direct), body(revised)]
            hz = frequency(revised, 1440, 220 if i else 440)
            assert abs(hz-(220 if i else 440)) < 2
            if i:
                assert direct[:6000] == revised[:6000]
            else:
                assert abs(delta[1]) < .5 and abs(delta[1]) < abs(delta[0])
            rows.append(dict(frame=at, rises=rises, contrast=delta, hz=hz))
        results[name] = dict(connected=connected, entries=rows)
        print(name, results[name], flush=True)
    (root / "results.json").write_bytes(encode(results))
    compare(root / "moon.wav", [take(root / ("compact-"+m), "duet") for m in ("base", "revised")])
    blind(root, secrets.randbits(63), reader=take)
    check_pack(root, reader=take, frames=211680)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    prepare(root)
    verify(root)
