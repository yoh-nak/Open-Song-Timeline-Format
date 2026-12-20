# SPDX-License-Identifier: MIT
"""Generate aligned, original PCM16 references. No external recording or model."""
import argparse
from array import array
import json
import math
from pathlib import Path
import sys
import wave

from analysis import sha, request


def write(path, pcm, hz):
    raw = array("h", pcm)
    if sys.byteorder != "little":
        raw.byteswap()
    with path.open("xb") as f, wave.open(f, "wb") as w:
        w.setparams((1, 2, hz, 0, "NONE", ""))
        w.writeframes(raw.tobytes())


def generate(folder, hz):
    folder.mkdir(parents=True, exist_ok=False)
    voice, attacks, labels, notes = [], [], [], []
    for beat in range(8):
        pitch = (57, 60, 64, 69)[beat % 4]
        freq = 440 * 2**((pitch-69)/12)
        start = len(voice) + hz//10
        length = hz*3//10
        labels.append(dict(frames=[start,start+length], pitchHz=freq, midi=pitch,
                           syllable=["la","mi"][beat%2]))
        notes.append(dict(id=f"n{beat}", start=480*beat+96, duration=288, pitch=pitch))
        for j in range(hz//2):
            i = j-hz//10
            env = max(0, min(1, i/(hz*0.005), (length-i)/(hz*0.01)))
            phase = math.tau*freq*i/hz
            voice.append(round(env*7000*(math.sin(phase)+0.2*math.sin(2*phase))))
            attacks.append(round(12000*math.exp(-i/(hz*0.003))*math.cos(math.tau*3200*i/hz))
                           if 0 <= i < hz//50 else 0)
    mix = [a+b for a,b in zip(voice, attacks, strict=True)]
    files = {}
    for name, samples in (("tone", voice), ("attacks", attacks), ("mix", mix)):
        wav = folder/(name+".wav")
        write(wav, samples, hz)
        files[name] = dict(file=wav.name, sha256=sha(wav.read_bytes()))
    core = dict(format="OSTF", version="6.0.0", ppq=480, song=dict(title="Eight entries"),
                timeline=dict(sections=[], tempoChanges=[dict(at=0,bpm=120)],
                              meterChanges=[dict(at=0,numerator=4,denominator=4)], duration=3840),
                harmony=dict(chords=[], scales=[]), soundSlots=[], resources=[],
                lyrics=dict(documents=[dict(id="doc")],
                    phrases=[dict(id="phrase", documentId="doc", text=" ".join(n["syllable"] for n in labels))],
                    voices=[dict(id="voice", trackId="guide", documentId="doc")],
                    units=[dict(id=f"u{i}", phraseId="phrase", text=n["syllable"],
                                phonetics=[dict(alphabet="ipa", language="en", symbols=list(n["syllable"]))])
                           for i,n in enumerate(labels)],
                    alignments=[dict(id=f"a{i}", voiceId="voice", noteIds=[f"n{i}"], unitIds=[f"u{i}"])
                                for i in range(len(notes))]),
                tracks=[dict(id="guide",name="Guide",trackType="melodic",clips=[
                    dict(id="take",start=0,duration=3840,notes=notes)])])
    score = folder/"guide.ostf"
    score.write_text(json.dumps(core,indent=2),encoding="utf-8")
    manifest = dict(contract="audio-analysis-fixture/1", sampleRateHz=hz, bpm=120,
                    frames=len(mix), scoreSha256=sha(score.read_bytes()), files=files, notes=labels)
    (folder/"truth.json").write_text(json.dumps(manifest,indent=2),encoding="utf-8")
    req = request(folder/"mix.wav", score=score, origin=0)
    (folder/"request.json").write_text(json.dumps(req,indent=2),encoding="utf-8")
    return manifest


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder",type=Path)
    parser.add_argument("--rate",type=int,choices=(44100,48000),default=48000)
    args = parser.parse_args()
    generate(args.folder,args.rate)
