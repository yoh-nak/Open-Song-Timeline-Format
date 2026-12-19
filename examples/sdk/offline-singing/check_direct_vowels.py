"""Direct Japanese/Spanish vowels with and without an articulation gap."""
import base64
import json
from pathlib import Path
import sys

from check_bilingual_gaps import (BASE, COMPACT, EXTENDED, PROFILES, capabilities, compare,
                                  db, encode, pair, pulse_positions, render, samples, score, suffix)
from negotiate import _mix_pcm, _mix_plan, _project_score


def vowels(ticks):
    data = json.loads(score(0))
    lyrics = data["lyrics"]
    lyrics["phrases"][0]["text"] = "なみのね、oía"
    for unit, text, ipa in zip(lyrics["units"][4:], "oía", "oia", strict=True):
        unit.update(text=text, pronunciation=ipa)
        unit["phonetics"][0]["symbols"] = [ipa]
    for track in data["tracks"]:
        clip = track["clips"][0]
        perf = clip["vocalPerformances"][0]
        phones = perf["phonemeEvents"]
        for i, symbol in enumerate("oia", 4):
            phones[2*i+1]["symbol"] = symbol
        for i in (3, 4, 5):
            clip["notes"][i]["duration"] = phones[2*i+1]["duration"] = 320-ticks
        perf["phonemeEvents"] = phones[:8]+phones[9::2]
    return encode(data)


def measure(request, caps, name, ticks):
    old, new = pair(request, caps, name)
    job, states, pcm = new
    x, y = samples(old[2]), samples(pcm)
    assert old[1] == states and job["pcm"] == old[0]["pcm"]
    assert len(x) == len(y) == 65280
    origin = job["pcm"]["startFrame"]
    assert origin == 21600
    if ticks in (0, 64, 96):
        assert x == y
        return old, new
    cursor = 0
    gains = []
    for i in (7, 8, 9):
        stop = job["phonemes"][i]["endFrame"]-origin
        start = job["phonemes"][i+1]["startFrame"]-origin
        assert start-stop == 30*ticks
        assert x[cursor:stop-864] == y[cursor:stop-864]
        assert not any(y[stop-1:start])
        gains.append(round(db(y[stop-480:stop])-db(x[stop-480:stop]), 2))
        cursor = stop
    assert x[cursor:] == y[cursor:] and max(map(abs, y)) < 32767
    print(name, job["voice"]["id"], ticks, gains, flush=True)
    assert all(1 < gain < 8 for gain in gains)
    if ticks == 16:
        assert pulse_positions(old[0], old[2], name) == pulse_positions(job, pcm, name)
        for i in (7, 8, 9, 10):
            part = suffix(job, states[i], i)
            result = render(part, caps[1], PROFILES[name])
            assert base64.b64decode(result["audio"]) == pcm[2*(states[i]["frame"]-origin):]
            assert result["checkpoints"] == states[i:]
    return old, new


def guards(caps):
    for index in (3, 4, None):
        data = json.loads(vowels(16))
        clip = data["tracks"][0]["clips"][0]
        if index is None:
            lyrics = data["lyrics"]
            lyrics["phrases"][0]["text"] = "なみのね"
            lyrics["phrases"].append(dict(lyrics["phrases"][0], id="other", text="oía"))
            for unit in lyrics["units"][4:]:
                unit["phraseId"] = "other"
        else:
            note = clip["notes"][index]
            clip["vocalPerformances"][0]["pitchCurves"] = [
                dict(id="bend", targetNoteId=note["id"], unit="cents", interpolation="linear",
                     points=[dict(at=note["start"], value=0), dict(at=note["start"]+160, value=20)])]
        request = _project_score(encode(data), (), None, False)[0][0]
        a, b = pair(request, caps, "compact")
        stop = a[0]["phonemes"][8]["startFrame"]-a[0]["pcm"]["startFrame"]
        assert a[2][:2*stop] == b[2][:2*stop] and a[2] != b[2]


def verify(root):
    root.mkdir(parents=True)
    for name, command in (("compact", COMPACT), ("extended", EXTENDED)):
        caps = [capabilities(command+BASE+flags) for flags in ([], ["--brief-gap-release"])]
        if name == "compact":
            guards(caps)
        for ticks in (16, 0, 4, 32, 64, 96):
            source = vowels(ticks)
            requests, _ = _project_score(source, (), None, False)
            stems = [measure(r, caps, name, ticks) for r in requests]
            if ticks == 16:
                (root/"vowels.ostf").write_bytes(source)
                mixes = []
                for voices in zip(*stems, strict=True):
                    plan = _mix_plan([(None, item[0]) for item in voices])
                    mixes.append(samples(_mix_pcm(plan, voices)))
                compare(root/f"{name}-duet.wav", mixes)
                compare(root/f"{name}-lead.wav", [samples(r[2]) for r in stems[0]])


if __name__ == "__main__":
    verify(Path(sys.argv[1]))
