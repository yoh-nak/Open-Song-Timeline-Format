"""Repeated sa–se pairs, with a rest between pairs and a final tempo change."""
import base64
import json
import math
from pathlib import Path
import sys

from check_join import rms
from check_linked_nasals import song as linked
from check_mapping import COMPACT, EXTENDED
from check_mi_opening import take
from check_palatal_flow import compare, samples
from check_short_hold import capabilities
from check_sibilant import band_share
from check_stop_ending import suffix
from check_voice_choices import encode
from continuous import PROFILES, _smooth_s_body, render
from negotiate import _mix_pcm, _mix_plan, _project_score

BASE = ["--glottal", "--legato", "--soft-s", "--soft-onset", "--sibilant",
        "--s-release", "--s-onset-level", "--phrase-dynamics", "--vowel-entry"]


def song():
    data = json.loads(linked())
    lyrics = data["lyrics"]
    data["song"]["title"] = lyrics["phrases"][0]["text"] = "させ、させ、させ"
    data["timeline"]["tempoChanges"][1]["at"] = 2624
    for i, unit in enumerate(lyrics["units"]):
        unit.update(text="させ"[i%2], pronunciation="サセ"[i%2])
        unit["phonetics"][0]["symbols"] = ["s", "ae"[i%2]]
    for voice, track in enumerate(data["tracks"]):
        clip = track["clips"][0]
        clip["duration"] = 2400
        phones = clip["vocalPerformances"][0]["phonemeEvents"]
        for i, note in enumerate(clip["notes"]):
            note.update(start=i*320+240*(i//2), pitch=67-3*(i%2)-12*voice)
            phones[2*i].update(start=note["start"]-96, symbol="s")
            phones[2*i+1].update(start=note["start"], duration=320 if i%2 else 224, symbol="ae"[i%2])
    return encode(data)


def bodies(result):
    job, _, raw = result
    x = samples(raw)
    origin = job["pcm"]["startFrame"]
    return [x[p["startFrame"]-origin+480:p["endFrame"]-origin-480] for p in job["phonemes"][::2]]


def db(x):
    return 20*math.log10(rms(x)/32768)



def spread(x):
    levels = [db(x[i:i+240]) for i in range(0, len(x)-239, 240)]
    return max(levels)-min(levels)


def verify_voice(request, command, name):
    legacy, clock, flow = [take(request, capabilities(command+BASE+extra), name)
                           for extra in ([], ["--friction-clock"], ["--friction-clock", "--s-flow"])]
    job, states, raw = flow
    caps = job["capabilities"]
    assert caps["timing"]["lookaheadFrames"] == clock[0]["capabilities"]["timing"]["lookaheadFrames"]+816
    assert caps["engineId"] != clock[0]["capabilities"]["engineId"]
    assert states == clock[1]
    assert [t["bpm"] for t in job["tempos"]] == [120, 100]
    assert job["pcm"]["startFrame"] == 21600 and job["pcm"]["frameCount"] == 66080
    assert [p["startFrame"] for p in job["phonemes"]] == [
        21600, 24000, 29600, 32000, 43600, 46000, 51600, 54000, 65600, 68480, 75200, 78080]
    original, dry, wet = map(bodies, (legacy, clock, flow))
    assert original[:2] == original[2:4]
    assert len(set(dry)) == len(set(wet)) == 6
    x, y = samples(clock[2]), samples(raw)
    assert len(x) == len(y) == 66560
    cursor = 0
    rows = []
    for i, (a, b) in enumerate(zip(dry, wet, strict=True)):
        phone = job["phonemes"][2*i]
        start, end = phone["startFrame"]-21600, phone["endFrame"]-21600
        assert x[cursor:start+384] == y[cursor:start+384]
        cursor = end-288
        if i in (2, 4):
            assert not any(y[start-3600:start])
        offset = (len(a)-960)//2
        shares = [band_share(v[offset:offset+960]) for v in (a, b)]
        rows.append((spread(a), spread(b), abs(db(a)-db(b)), abs(shares[0]-shares[1])))
    assert x[cursor:] == y[cursor:]
    print(name, job["voice"]["id"], [max(col) for col in zip(*rows)], flush=True)
    assert all(b < a and drift < .1 and band < .01 for a, b, drift, band in rows)
    for index in (4, 7, 8, 10):
        point = states[index]
        part = suffix(job, point, index)
        reply = render(part, caps, PROFILES[name])
        assert base64.b64decode(reply["audio"]) == raw[2*(point["frame"]-21600):]
        assert reply["checkpoints"] == states[index:]
    return legacy, clock, flow


def check_edges():
    # Non-grid durations and a short s must leave the surrounding samples exact.
    import struct
    for length in (959, 960, 961, 1177, 1537, 2453):
        x = struct.pack(f"<{length+20}h", *(int(23000*math.sin(i*.7)) for i in range(length+20)))
        y = bytearray(x)
        _smooth_s_body(y, 10, length)
        assert x[:2*(10+384)] == y[:2*(10+384)]
        assert x[2*(length+10-288):] == y[2*(length+10-288):]
        if length <= 960:
            assert x == y


def verify(root):
    check_edges()
    root.mkdir(parents=True, exist_ok=False)
    source = song()
    (root / "repeated.ostf").write_bytes(source)
    requests, _ = _project_score(source, (), None, False)
    for name, command in (("compact", COMPACT), ("extended", EXTENDED)):
        lead, lower = [verify_voice(r, command, name) for r in requests]
        mixes = []
        for pair in zip(lead, lower, strict=True):
            plan = _mix_plan([(None, result[0]) for result in pair])
            mixes.append(samples(_mix_pcm(plan, pair)))
        compare(root / (name+"-clock.wav"), mixes[:2])
        compare(root / (name+"-flow.wav"), mixes[1:])
        compare(root / (name+"-duet.wav"), [mixes[0], mixes[2]])
        compare(root / (name+"-lead.wav"), [samples(lead[i][2]) for i in (0, 2)])


if __name__ == "__main__":
    verify(Path(sys.argv[1]))
