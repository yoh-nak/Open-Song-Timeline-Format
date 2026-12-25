"""Phrase overrides on a routed duet and a resumed last-note pitch edit."""
import json
import math
from pathlib import Path
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory
import wave

from check_gap_vowels import HERE, samples, rms
from ostf_sdk import validate_core_vocal_references
from negotiate import run


def score(midi):
    song = json.loads((HERE/"mixed.ostf").read_bytes())
    lyrics = song["lyrics"]
    phrase, = lyrics["phrases"]
    phrase["text"] = "す ah sí 雨"
    lyrics["phrases"].append(dict(phrase, id="ending", text="est"))
    lyrics["units"][-1]["phraseId"] = "ending"
    for i,track in enumerate(song["tracks"]):
        clip = track["clips"][0]
        clip["duration"] = 5760
        clip["notes"][-1].update(duration=1920, pitch=57 if i else midi)
        clip["vocalPerformances"][0]["phonemeEvents"][-1]["duration"] = 1920
    raw = json.dumps(song, ensure_ascii=False).encode()
    validate_core_vocal_references(raw,len(raw))
    return raw


def measure(data, midi):
    nominal = 440*2**((midi-69)/12)
    expected = round(48000/nominal)
    values = []
    for center in range(204000-12000+26400,204000-12000+86400,480):
        segment = data[center-600:center+600]
        def cost(k):
            return sum((x-y)**2 for x,y in zip(segment,segment[k:]))/(len(segment)-k)
        radius = math.ceil(expected*.024)
        k = min(range(expected-radius,expected+radius+1),key=cost)
        a,b,c = [cost(i) for i in (k-1,k,k+1)]
        period = k+.5*(a-c)/(a-2*b+c)
        values.append(1200*math.log2(48000/period/nominal))
    crossings = [i-a/(b-a) for i,(a,b) in enumerate(zip(values,values[1:])) if a<=0<b]
    rate = 100*(len(crossings)-1)/(crossings[-1]-crossings[0])
    return (max(values)-min(values))/2, rate


def check(root):
    root.mkdir(parents=True,exist_ok=True)
    raw, edited = score(69), score(71)
    (root/"duet.ostf").write_bytes(raw)
    command = [sys.executable, "-B", str(HERE/"continuous.py"), "--glottal", "--vibrato",
               "--vibrato-depth", "60", "--vibrato-rate", "5", "--singer"]
    lead = command+["extended"]
    lower = command+["compact-wide","--phrase-vibrato-depth","ending","45",
                     "--phrase-vibrato-rate","ending","4.5"]
    depth = ["--phrase-vibrato-depth","ending","100"]
    rate = ["--phrase-vibrato-rate","ending","6.5"]
    for args in (rate+rate, rate[:2]+["3.9"], rate[:2]+["7.1"], rate[:2]+["nan"]):
        error = subprocess.run(lead+args, input=b"", capture_output=True)
        assert error.returncode == 2 and b"phrase" in error.stderr

    def save(label, flags, source=raw, prior=None):
        return run(source, root/label, lead+flags, routes={"voice.lower":lower}, strict=True,
                   mix=True, start_frame=12000, reuse=root/prior if prior else None)
    save("base", [])
    for label, flags, prior in (("depth",depth,"base"),("rate",depth+rate,"depth")):
        result = save(label, flags, prior=prior)
        assert [r["mode"] for r in result] == ["full","reused"]
    resumed = save("resumed",depth+rate,edited,"rate")
    print("resume",[(r["mode"],r.get("resumedAt"),r.get("replacedFrames")) for r in resumed],flush=True)
    assert [r["mode"] for r in resumed] == ["partial","reused"]
    save("fresh",depth+rate,edited)
    for f in ("0.wav","1.wav","mix.wav"):
        assert (root/"fresh"/f).read_bytes() == (root/"resumed"/f).read_bytes()
    for label, midi, target, hz in [("base",69,13.8,5),("depth",69,23,5),
                                     ("rate",69,23,6.5),("resumed",71,23,6.5)]:
        path = root/label
        assert (path/"1.wav").read_bytes() == (root/"base/1.wav").read_bytes()
        data = samples(path)
        assert len(data) == 288480
        if label in ("depth","rate"):
            until = 204000-12000+12480
            assert data[:until] == samples(root/"base")[:until]
        measured = measure(data,midi)
        print(label,measured,flush=True)
        assert abs(measured[0]-target)<1 and abs(measured[1]-hz)<.15
        with wave.open(str(path/"mix.wav")) as stream:
            mix = struct.unpack("<288480h",stream.readframes(288480))
        gain = 2200/rms(mix)
        with wave.open(str(root/(label+"-matched.wav")),"wb") as stream:
            stream.setparams((1,2,48000,0,"NONE","NONE"))
            stream.writeframes(struct.pack("<288480h",*(round(x*gain) for x in mix)))
    with wave.open(str(root/"base/1.wav")) as stream:
        data = struct.unpack("<288480h",stream.readframes(288480))
    amplitude,hz = measure(data,57)
    print("lower",amplitude,hz)
    assert abs(amplitude-10.35)<1 and abs(hz-4.5)<.15


if __name__ == "__main__":
    if len(sys.argv)==2:
        check(Path(sys.argv[1]))
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
