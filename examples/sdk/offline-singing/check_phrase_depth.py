"""Measure phrase vibrato and high release shaping on the same 48 kHz score."""
import json
import math
from pathlib import Path
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory
import wave

from check_gap_vowels import HERE, FLAGS, render, rms, source
from ostf_sdk import validate_core_vocal_references

PHRASES = ("straight", "inherit", "expressive", "bend")
BASE = ["--gap-vowel-balance", "--settled-release", "--vibrato", "--vibrato-rate", "5",
        "--vibrato-depth", "60"]
DEPTH = ["--phrase-vibrato-depth", "straight", "0",
         "--phrase-vibrato-depth", "expressive", "100",
         "--phrase-vibrato-depth", "bend", "100"]


def score():
    doc = json.loads(source([(72, "o")]*4))
    clip = doc["tracks"][0]["clips"][0]
    perf = clip["vocalPerformances"][0]
    lyrics = doc["lyrics"]
    template, = lyrics["phrases"]
    lyrics["phrases"] = []
    clip["duration"] = doc["timeline"]["duration"] = 15360
    doc["timeline"]["sections"][0]["duration"] = 15360
    for i,phrase in enumerate(PHRASES):
        start = i*3840
        lyrics["phrases"].append(dict(template, id=phrase, text="o sa"))
        for unit in lyrics["units"][2*i:2*i+2]:
            unit["phraseId"] = phrase
        first, second = clip["notes"][2*i:2*i+2]
        first.update(start=start, duration=3072)
        second.update(start=start+3232)
        vowel, pickup, syllable = perf["phonemeEvents"][3*i:3*i+3]
        vowel.update(start=start, duration=3072)
        pickup.update(start=start+3120)
        syllable.update(start=start+3232)
        if phrase == "bend":
            perf["pitchCurves"].append(dict(id="slide", targetNoteId=first["id"],
                unit="cents", interpolation="linear",
                points=[dict(at=start+t, value=v) for t,v in [(0,100),(800,100),(1800,0)]]))
    raw = json.dumps(doc,ensure_ascii=False).encode()
    validate_core_vocal_references(raw,len(raw))
    return raw


def cents(data, center):
    x = data[center-720:center+720]
    def cost(k):
        return sum((a-b)**2 for a,b in zip(x,x[k:]))/(len(x)-k)
    lag = min(range(84,98),key=cost)
    a,b,c = [cost(k) for k in (lag-1,lag,lag+1)]
    period = lag+.5*(a-c)/(a-2*b+c)
    return 1200*math.log2(48000/(period*440))-300


def check_options(job):
    from continuous import render as synthesize, EXTENDED
    def caps(args, valid=True):
        result = subprocess.run([sys.executable, "-B", str(HERE/"continuous.py"), *args],
                                input=b'{"protocol":"offline-singing/0.2","operation":"capabilities"}',
                                capture_output=True)
        if valid:
            assert not result.returncode, result.stderr
            return json.loads(result.stdout)
        assert result.returncode == 2 and b"phrase" in result.stderr
    args = ["--singer", "extended"]+FLAGS+BASE
    for value in ("NaN", "inf", "-1", "101", "x"):
        caps(args+["--phrase-vibrato-depth", "straight", value], False)
    caps(args+DEPTH+DEPTH[:3], False)
    caps(DEPTH, False)
    caps(args+["--legato","--vibrato-join"]+DEPTH, False)
    assert caps(args+DEPTH[3:]+DEPTH[:3]) == job["capabilities"]
    bad = caps(args+["--phrase-vibrato-depth","missing","50"])
    try:
        synthesize(dict(job, capabilities=bad), bad, EXTENDED)
    except ValueError as exc:
        assert "unknown vibrato depth phrase" in str(exc)
    else:
        raise AssertionError("unknown phrase accepted")


def check(root):
    root.mkdir(parents=True, exist_ok=True)
    raw = score()
    (root/"phrases.ostf").write_bytes(raw)
    a = render(raw, root/"default", "extended", BASE)
    b = render(raw, root/"phrases", "extended", BASE+DEPTH)
    c = render(raw, root/"shaped", "extended", BASE+DEPTH+["--gap-tail-shape"])
    jobs = [json.loads((root/m/"0.request.json").read_bytes()) for m in ("default","phrases","shaped")]
    assert len({j["capabilities"]["engineId"] for j in jobs}) == 3
    for k in ("notes","units","phonemes","pitchCurves","pcm"):
        assert jobs[0][k] == jobs[1][k] == jobs[2][k]
    check_options(jobs[1])
    previous = 0
    changed = []
    for i,phrase in enumerate(PHRASES):
        start = 96000*i
        edge = start+76800
        if phrase in ("inherit", "bend"):
            assert a[start:start+96000] == b[start:start+96000]
        else:
            assert a[start:start+12480] == b[start:start+12480]
            assert a[start+12480:edge] != b[start+12480:edge]
            assert a[edge:start+96000] == b[edge:start+96000]
        assert b[previous:edge-480] == c[previous:edge-480]
        assert not any(c[edge:edge+1200])
        if b[edge-480:edge] != c[edge-480:edge]:
            changed.append(phrase)
        previous = edge
        values = [cents(c,start+t) for t in range(26400,68400,480)]
        depth = (max(values)-min(values))/2
        if phrase != "bend":
            print(phrase, round(depth,3), "cents", flush=True)
            assert abs(depth-[0,13.8,23][i]) < 1
        else:
            assert abs(cents(c,start+9600)-100) < 1 and abs(cents(c,start+60000)) < 1
    assert b[previous:] == c[previous:] and changed == list(PHRASES)
    print("tail changes", changed)
    for name,data in (("default",a),("phrases",b),("shaped",c)):
        gain = 2200/rms(data)
        normalized = [round(x*gain) for x in data]
        with wave.open(str(root/(name+"-matched.wav")),"wb") as w:
            w.setparams((1,2,48000,0,"NONE","NONE"))
            w.writeframes(struct.pack(f"<{len(data)}h",*normalized))


if __name__ == "__main__":
    if len(sys.argv)==2:
        check(Path(sys.argv[1]))
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
