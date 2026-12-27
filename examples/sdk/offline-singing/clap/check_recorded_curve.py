"""One-shot pitch from a tempo-changing OSTF score, with measured output periods."""
from dataclasses import replace
from hashlib import sha256
import json
import math
from pathlib import Path
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory
import wave

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[3]/"sdk/python/src"))
from recorded_voice import Recording, prepare_score_note


def check(exe,folder):
    score = json.loads((HERE.parent/"duet.ostf").read_bytes())
    clip = score["tracks"][0]["clips"][0]
    curve = clip["vocalPerformances"][0]["pitchCurves"][0]
    for rate in (44100,48000):
        lead = round(rate/16)
        tone = [round(10000*math.sin(math.tau*440*i/rate)) for i in range(3*rate//4)]
        samples = [500]*lead+tone
        path = folder/"voice.wav"
        with wave.open(str(path),"wb") as w:
            w.setparams((1,2,rate,0,"NONE",""))
            w.writeframes(struct.pack(f"<{len(samples)}h",*samples))
        entry = Recording("test","1","ja",("s","a"),sha256(path.read_bytes()).hexdigest(),
                          69,0,lead,len(samples))
        def render(**options):
            source = json.dumps(score,ensure_ascii=False).encode()
            return prepare_score_note(source,"voice.lead","lead.a",entry,{entry:path},**options)
        for mode in ("linear","step"):
            curve.update(interpolation=mode,points=[dict(at=0,value=-200),dict(at=960,value=200)])
            if mode=="step":
                curve["points"].insert(1,dict(at=480,value=100))
            packet,key = render()
            assert key==69 and struct.unpack_from("<8sIIQ",packet)==(b"OSTFPCM1",48000,39000,21000)
            raw = struct.unpack_from("<39000h",packet,24)
            assert all(x==500 for x in raw[:2999])
            x = raw[3000:]
            errors = []
            crossings = [i-x[i]/(x[i]-x[i-1]) for i in range(1,len(x)) if x[i-1]<0<=x[i]]
            for at in (4800,9600,14400,24000,31200):
                # Tick 480 is 12000 frames in, not halfway through the audio.
                delta = (-200+200*at/12000 if at<12000 else 200*(at-12000)/24000)
                if mode=="step":
                    delta = -200 if at<12000 else 100
                times = [v for v in crossings if abs(v-at)<1200]
                assert len(times)>12
                measured = 1200*math.log2((len(times)-1)*48000/(times[-1]-times[0])/440)
                errors.append(abs(measured-delta))
            print(rate,mode,"max cents",max(errors),flush=True)
            assert max(errors)<5
            dest = folder/"curve.pcm"
            dest.write_bytes(packet)
            subprocess.run([exe,"--curve",dest],check=True)
        # Only the second tempo changes. The initial consonant stays fixed.
        tempo = score["timeline"]["tempoChanges"][1]
        perf = clip["vocalPerformances"][0]
        reference = raw
        for bpm,duration in ((240,18000),(80,30000),(40,48000),(24,72000)):
            tempo["bpm"]=bpm
            for mode in ("linear","step","none"):
                curve.update(interpolation=mode,points=[dict(at=0,value=-200),dict(at=960,value=200)])
                if mode=="step":
                    curve["points"].insert(1,dict(at=480,value=100))
                if mode=="none":
                    del perf["pitchCurves"]
                fitted,key = render(fit_vowel=True)
                assert key==69
                assert struct.unpack_from("<8sIIQ",fitted)==(b"OSTFPCM1",48000,3000+duration,21000)
                y = struct.unpack_from(f"<{3000+duration}h",fitted,24)
                assert y[:3001]==reference[:3001] and y[-1]==reference[-1]
                x = y[3000:]
                crossings = [i-x[i]/(x[i]-x[i-1]) for i in range(1,len(x)) if x[i-1]<0<=x[i]]
                errors = []
                for at in (3600,8400,12000+(duration-12000)//3,12000+2*(duration-12000)//3):
                    delta = -200+200*at/12000 if at<12000 else 200*(at-12000)/(duration-12000)
                    if mode=="step":
                        delta = -200 if at<12000 else 100
                    if mode=="none":
                        delta = 0
                    times = [v for v in crossings if abs(v-at)<900]
                    assert len(times)>10
                    measured = 1200*math.log2((len(times)-1)*48000/(times[-1]-times[0])/440)
                    errors.append(abs(measured-delta))
                print(rate,bpm,mode,"fit max cents",max(errors),flush=True)
                assert max(errors)<5
                dest.write_bytes(fitted)
                subprocess.run([exe,"--curve",dest,str(duration+3000)],check=True)
                perf["pitchCurves"]=[curve]
        curve.update(interpolation="step",points=[dict(at=0,value=0),dict(at=480,value=100)])
        for bpm in (241,23):
            tempo["bpm"]=bpm
            try:
                render(fit_vowel=True)
            except ValueError as error:
                assert "fit outside limits" in str(error),error
            else:
                raise AssertionError("unbounded stretch")
        tempo["bpm"]=60
        original = entry
        entry = replace(original,vowel=lead+5)
        try:
            render(fit_vowel=True)
        except ValueError as error:
            assert "timing mismatch" in str(error)
        else:
            raise AssertionError("pickup moved")
        entry = original
        for edit,reason in [(dict(language="es"),"language"),(dict(ipa=("s","e")),"IPA")]:
            entry = replace(original,**edit)
            try:
                render()
            except ValueError as error:
                assert reason in str(error),error
            else:
                raise AssertionError(reason)
        entry = original
        for value,reason in [(600,"five semitones"),(100,"timing mismatch")]:
            curve["points"][1]["value"]=value
            if value==100:
                score["timeline"]["tempoChanges"][1]["bpm"]=80
            try:
                render()
            except ValueError as error:
                assert reason in str(error),error
            else:
                raise AssertionError(reason)
        score["timeline"]["tempoChanges"][1]["bpm"]=60


if __name__=="__main__":
    with TemporaryDirectory() as tmp:
        check(Path(sys.argv[1]).resolve(),Path(tmp))
