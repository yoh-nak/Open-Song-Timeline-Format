"""Connected /mi mi ni/ twice over an ascending and descending melody."""
import base64
import json
import math
from pathlib import Path
import sys

from check_even_hold import BASE, phrase
from check_join import rms
from check_mapping import COMPACT, EXTENDED
from check_mi_opening import SUPPORTED, take
from check_palatal_flow import compare, samples
from check_pulse_phase import pulse_positions
from check_short_hold import capabilities
from check_stop_ending import suffix
from check_voice_choices import encode
from continuous import PROFILES, render
from negotiate import _mix_pcm, _mix_plan, _project_score

FLAGS = BASE + SUPPORTED + ["--nasal-n", "--nasal-n-support", "--nasal-slide", "--voiced-smooth"]


def song():
    data = json.loads(phrase())
    lyrics = data["lyrics"]
    data["song"]["title"] = lyrics["phrases"][0]["text"] = "みみに、みみに"
    data["timeline"]["tempoChanges"][1].update(at=1920, bpm=100)
    lyrics["units"], lyrics["alignments"] = [], []
    for i, symbol in enumerate("mmnmmn"):
        lyrics["units"].append(dict(id=f"unit.{i}", phraseId=lyrics["phrases"][0]["id"],
                                    text="み" if symbol == "m" else "に",
                                    pronunciation="ミ" if symbol == "m" else "ニ",
                                    phonetics=[dict(language="ja", alphabet="ipa", symbols=[symbol, "i"])]))
    for track, pitches in zip(data["tracks"], ((64, 67, 72, 69, 67, 64), (52, 55, 60, 57, 55, 52)), strict=True):
        clip = track["clips"][0]
        perf = clip["vocalPerformances"][0]
        clip["notes"], perf["phonemeEvents"], perf["noteIds"] = [], [], []
        clip["duration"] = 1920
        for i, midi in enumerate(pitches):
            key = f"{track['id']}.{i}"
            start = i*320
            clip["notes"].append(dict(id=key, pitch=midi, start=start, duration=320))
            perf["noteIds"].append(key)
            unit = lyrics["units"][i]
            lyrics["alignments"].append(dict(id="link."+key, voiceId=perf["voiceId"],
                                             noteIds=[key], unitIds=[unit["id"]]))
            for k, symbol in enumerate(unit["phonetics"][0]["symbols"]):
                perf["phonemeEvents"].append(dict(id=f"{key}.p{k}", unitId=unit["id"], noteId=key,
                                                  alphabet="ipa", symbol=symbol, start=start if k else start-96,
                                                  duration=(320 if i == 5 else 224) if k else 96))
    return encode(data)


def steps(result):
    job, _, pcm = result
    x = samples(pcm)
    values = []
    for vowel in job["phonemes"][1::2]:
        at = vowel["startFrame"]-job["pcm"]["startFrame"]
        levels = [20*math.log10(rms(x[i:i+240])) for i in range(at-1680, at+720, 240)]
        values.append(max(abs(a-b) for a, b in zip(levels, levels[1:])))
    return values


def control(bend):
    data = json.loads(song())
    clip = data["tracks"][0]["clips"][0]
    perf = clip["vocalPerformances"][0]
    if bend:
        perf["pitchCurves"] = [dict(id="lead.bend", targetNoteId=clip["notes"][-1]["id"],
                                    unit="cents", interpolation="linear",
                                    points=[dict(at=1600, value=0), dict(at=1760, value=25),
                                            dict(at=1920, value=0)])]
    else:
        # Shorten the second /n/ to 37.5 ms without leaving a gap.
        previous, nasal = perf["phonemeEvents"][9:11]
        previous["duration"] += 36
        nasal["start"] += 36
        nasal["duration"] -= 36
    return _project_score(encode(data), (), None, False)[0][0]


def mix(pair):
    plan = _mix_plan([(None, result[0]) for result in pair])
    assert plan["pcm"]["startFrame"] == 21600 and plan["pcm"]["frameCount"] == 55680
    return samples(_mix_pcm(plan, pair))


def measure(requests, name, command):
    old, new = [capabilities(command+FLAGS+["--mi-opening"]+options)
                for options in ([], ["--ni-opening"])]
    assert old["engineId"] != new["engineId"]
    original, revised = [], []
    for voice, request in enumerate(requests):
        before = take(request, old, name)
        after = take(request, new, name)
        original.append(before)
        revised.append(after)
        job, states, raw = after
        assert before[0]["pcm"] == job["pcm"] and job["pcm"]["frameCount"] == 55200
        assert [p["startFrame"] for p in job["phonemes"]] == [
            21600, 24000, 29600, 32000, 37600, 40000, 45600, 48000, 54720, 57600, 64320, 67200]
        assert [t["bpm"] for t in job["tempos"]] == [120, 100]
        assert pulse_positions(before[0], before[2], name) == pulse_positions(job, raw, name)
        a, b = steps(before), steps(after)
        print(name, voice, [(a[i], b[i]) for i in (2, 5)], flush=True)
        assert b[5] < a[5]
        if voice:
            assert b[2] < a[2]-.3
        else:
            # C5 has no extension. The entire prefix through the next two mi stays exact.
            assert before[2][:2*(67200-21600-1344)] == raw[:2*(67200-21600-1344)]
            assert b[5] < a[5]-.2
        assert before[2][:2*(40000-21600-1344)] == raw[:2*(40000-21600-1344)]
        for index in (5, 11):
            frame = states[index]["frame"]
            assert frame == job["phonemes"][index]["startFrame"]
            reply = render(suffix(job, states[index], index), new, PROFILES[name])
            assert base64.b64decode(reply["audio"]) == raw[2*(frame-21600):]
            assert reply["checkpoints"] == states[index:]
    for bend in (True, False):
        request = control(bend)
        assert take(request, old, name)[2] == take(request, new, name)[2]
    return original, revised


def verify(output):
    output.mkdir(parents=True, exist_ok=False)
    source = song()
    (output / "linked.ostf").write_bytes(source)
    requests, _ = _project_score(source, (), None, False)
    for name, command in (("compact", COMPACT), ("extended", EXTENDED)):
        pair = measure(requests, name, command)
        compare(output / (name+"-duet.wav"), [mix(voices) for voices in pair])
        compare(output / (name+"-lead.wav"), [samples(voices[0][2]) for voices in pair])


if __name__ == "__main__":
    verify(Path(sys.argv[1]))
