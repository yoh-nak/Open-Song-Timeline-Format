# SPDX-License-Identifier: MIT
"""Offline smoke test for the independent --score host."""
import json
import math
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[3]/"sdk/python/src")]
from ostf_sdk import SdkError
from live_score import project, encode


def main(host, plugin):
    raw = (HERE.parent/"duet.ostf").read_bytes()

    def invoke(packet, expected=0):
        result = subprocess.run([host, plugin, "--score"], input=packet, capture_output=True)
        assert result.returncode == expected, (result.returncode, result.stderr)
        return result.stdout.decode().splitlines()

    def play(plan, count, key, pickup, prefix=False):
        assert not plan["excluded"]
        report = invoke(encode(plan))
        rows = [x for x in report if x.startswith("PASS")]
        expected = (25,0,75) if prefix else (25,50,75) if key==69 else (0,100,100)
        samples = [line.split() for line in report if line.startswith("PITCH")]
        assert len(samples)==9
        for _,rate,part,value in samples:
            assert abs(float(value)-expected[int(part)-1]) < .01, (rate,part,value)
        assert sum(x.startswith("CHANGED") and x.endswith(" 1") for x in report)==3
        assert rows == [f"PASS score {hz} {count} {key} {pickup} {hz*5//4}"
                        for hz in (44100, 48000, 96000)], rows
        print(plan["voice"], rows)

    lead = project(raw, "voice.lead", "clip.lead", default_velocity=100)
    lower = project(raw, "voice.lower", "clip.lower", default_velocity=100)
    first = lead["notes"][0]["rows"][0]
    assert (first["text"], first["reading"], first["unit"], first["alignment"]) == (
        "さ", "サ", "unit.sa", "link.lead")
    assert first["events"] == ["s.lead", "a.lead"] and first["start"] == 840
    assert lower["notes"][0]["rows"][0]["events"] == ["a.lower"]
    play(lead, 1, 69, 3000)
    play(lower, 1, 57, 0)
    legacy = project(raw, "voice.lead", "clip.lead", default_velocity=100)
    del legacy["notes"][0]["curve"]
    plain = encode(legacy)
    assert plain.startswith(b"LSP1") and sum(l.startswith("PASS") for l in invoke(plain))==3
    packet = encode(lead)
    invoke(packet[:-1], 2)
    invoke(packet+b"x", 2)
    score = json.loads(raw)
    perf = score["tracks"][0]["clips"][0]["vocalPerformances"][0]
    phones = perf["phonemeEvents"]
    phones[1]["duration"] = 480
    phones.append(dict(phones[1], id="i.lead", unitId="unit.i", start=480, symbol="i"))
    score["lyrics"]["units"].append(dict(id="unit.i", phraseId="lite.lyric.phrase",
                                          text="い", pronunciation="イ"))
    score["lyrics"]["alignments"][0]["unitIds"].append("unit.i")
    def read():
        return project(json.dumps(score).encode(), "voice.lead", "clip.lead", default_velocity=100)
    play(read(), 2, 69, 3000)
    # The second consonant spans the tempo step at tick 1440. Its pitch
    # offset is suppressed, but the curve clock must continue underneath.
    phones[1]["duration"] = 420
    phones[2].update(start=540, duration=420)
    phones.insert(2, dict(phones[2], id="s.inner", symbol="s", start=420, duration=120))
    play(read(), 2, 69, 3000, prefix=True)
    phones.pop(2)
    phones[2].update(start=480, duration=480)
    phones[1]["duration"] = 480

    def reject():
        try:
            read()
        except (ValueError, SdkError):
            return
        raise AssertionError("unsafe ID or timing accepted")

    authored = perf.pop("pitchCurves")
    target = authored[0]["targetNoteId"]
    gesture = dict(id="gesture", targetNoteId=target, kind="vibrato", start=0, duration=960)
    perf["techniques"] = [gesture]
    for kind, start, duration, part, expected in (
            ("vibrato", 0, 960, 2, 32.5*math.sin(math.tau*5.4*.25)),
            ("scoop", 144, 336, 1, -70*(1-.05/.12)**2),
            ("fall", 480, 288, 3, -90*(1-.05/.135)**2)):
        gesture.update(kind=kind, start=start, duration=duration)
        data = encode(read())
        assert data.startswith(b"LSP3")
        report = invoke(data)
        actual = [float(s.split()[3]) for s in report if s.startswith("PITCH") and int(s.split()[2])==part]
        assert len(actual)==3 and all(abs(x-expected)<.15 for x in actual), (kind, actual, expected)
        assert sum(s.startswith("CHANGED") and s.endswith(" 1") for s in report)==3
        print("PASS gesture", kind, actual)
    invoke(data[:-1], 2)
    invoke(data[:-8]+bytes.fromhex("000000000000f87f"), 2)
    perf["techniques"].append(dict(gesture, id="overlap"))
    reject()
    perf["techniques"].pop()
    # Non-aligned windows across the tempo step and a CC22 continuation.
    layers = [dict(gesture,id="mod",kind="vibrato",start=0,duration=960),
              dict(gesture,id="rise",kind="scoop",start=143,duration=500),
              dict(gesture,id="tail",kind="fall",start=300,duration=468)]
    perf["techniques"] = layers
    mixed = invoke(encode(read()))
    assert sum(s.startswith("CHANGED") and s.endswith(" 1") for s in mixed)==3
    def pitches(report):
        return [float(s.split()[3]) for s in report if s.startswith("PITCH")]
    singles = []
    for layer in layers:
        perf["techniques"] = [layer]
        singles.append(pitches(invoke(encode(read()))))
    assert len(pitches(mixed))==9 and all(len(s)==9 for s in singles)
    error = max(abs(x-sum(parts)) for x,parts in zip(pitches(mixed),zip(*singles)))
    assert error<.001, error
    print("PASS layered pitch max cents vs solos",error)
    perf["techniques"] = layers
    accent = dict(gesture,id="attack",kind="accent",start=420,duration=200)
    perf["techniques"] = [accent,*reversed(layers)]
    combined = invoke(encode(read()))
    assert pitches(combined)==pitches(mixed)
    assert sum(s.startswith("CHANGED") and s.endswith(" 1") for s in combined)==3
    print("PASS reordered layers and accent")
    perf["techniques"] = layers
    bad = read()
    bad["notes"][0]["gestures"][-1]["kind"] = "vibrato"
    invoke(encode(bad), 2)
    perf["techniques"] = [gesture]
    gesture.update(kind="vibrato", duration=20)
    invoke(encode(read()), 2)
    gesture["duration"] = 481
    reject()
    gesture["duration"] = 480
    perf["pitchCurves"] = authored
    reject()
    gesture["intensity"] = 0
    assert encode(read()).startswith(b"LSP2")
    gesture.update(kind="accent", intensity=.8, start=420, duration=200)
    play(read(), 2, 69, 3000)
    perf["techniques"].append(dict(gesture, id="accent.two"))
    reject()
    perf["techniques"].pop()
    del perf["techniques"]
    curve = perf["pitchCurves"][0]
    perf["pitchCurves"].append(dict(curve, id="second.curve"))
    reject()
    perf["pitchCurves"].pop()
    curve["points"][1]["value"] = 2401
    reject()
    curve["points"][1]["value"] = 100
    curve["points"][1]["at"] = 961
    reject()
    curve["points"][1]["at"] = 960
    phones[0]["noteId"] = "lower.a"
    reject()
    del phones[0]["noteId"]
    phones[0]["alphabet"] = "xsampa"
    reject()
    phones[0]["alphabet"] = "ipa"
    phones[1]["symbol"] = "ø"
    invoke(encode(read()), 2)
    phones[1]["symbol"] = "a"
    phones[1]["duration"] = 479
    reject()
    phones[1]["duration"] = 480
    score["lyrics"]["alignments"].append(dict(score["lyrics"]["alignments"][0], id="duplicate"))
    reject()
    score["lyrics"]["alignments"].pop()
    clip = score["tracks"][0]["clips"][0]
    clip["notes"].append(dict(clip["notes"][0], id="lead.b", start=960))
    score["lyrics"]["alignments"][0]["noteIds"].append("lead.b")
    reject()
    assert (HERE.parent/"duet.ostf").read_bytes() == raw
    print("PASS score bindings, shared unit, two units, step/linear cents, dry PCM, LSP1, rejection and byte identity")


if __name__ == "__main__":
    main(*sys.argv[1:])
