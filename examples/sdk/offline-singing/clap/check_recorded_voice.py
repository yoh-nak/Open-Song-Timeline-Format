"""Technical signals only. No singer recordings are bundled or downloaded."""
from dataclasses import replace
from hashlib import sha256
from math import sin, tau, log2
from random import Random
from pathlib import Path
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory
import wave

sys.path.insert(0,str(Path(__file__).resolve().parents[4]/"sdk/python/src"))
from recorded_voice import Recording, prepare_recording
from recorded_alias import prepare_alias, prepare_timed_alias


def check(executable):
    with TemporaryDirectory() as tmp:
        folder = Path(tmp)
        for rate in (44100,48000):
            path = folder/"source.wav"
            # Padding, a 50 ms marker, 400 ms steady tone and trailing padding.
            marker = [500]*int(rate//20)
            body = [round(12000*sin(tau*440*i/rate)) for i in range(rate*2//5)]
            region = marker+body
            samples = [30000]*100+region+[30000]*100
            def write(values,channels=1):
                with wave.open(str(path),"wb") as w:
                    w.setparams((channels,2,rate,0,"NONE",""))
                    w.writeframes(struct.pack(f"<{len(values)}h",*values))
                return sha256(path.read_bytes()).hexdigest()
            choice = Recording("test","1","ja",("s","a"),write(samples),69,
                               100,100+len(marker),100+len(region))
            registry = {choice:path}
            packet,key,a,b = prepare_recording(choice,registry)
            assert (key,a,b)==(69,2400,21600)
            assert struct.unpack_from("<8sIIQ",packet)==(b"OSTFPCM1",48000,b,0)
            if rate==48000:
                assert packet[24:]==struct.pack(f"<{len(region)}h",*region)
            else:
                for i in range(0,b,160):
                    assert struct.unpack_from("<h",packet,24+2*i)[0]==region[i//160*147]
            # The same source with 10 ms padding on both sides. Check the
            # index against the independently sliced PCM, including resampling.
            padded = folder/"registered.wav"
            values = [30000]*(rate//100)+region+[30000]*(rate//100)
            with wave.open(str(padded),"wb") as w:
                w.setparams((1,2,rate,0,"NONE",""))
                w.writeframes(struct.pack(f"<{len(values)}h",*values))
            registration = padded,sha256(padded.read_bytes()).hexdigest(),69
            files = {("test","1",name):registration for name in ("voice.wav","さ.wav")}
            def resolve(text,encoding="utf-8-sig",ipa=("s","a"),version="1",pin=None,timed=False):
                table = text.encode(encoding)
                prepare = prepare_timed_alias if timed else prepare_alias
                return prepare(table,pin or sha256(table).hexdigest(),"さ",ipa,
                                     "test",version,files,encoding=encoding)
            row = "voice.wav=さ,10,50,-450,0,0"
            entry,prepared = resolve(row)
            assert (entry.start,entry.vowel,entry.end)==(rate//100,6*rate//100,46*rate//100)
            assert prepared==(packet,key,a,b)
            assert resolve("さ.wav=,10.0,50,10","cp932")== (entry,prepared)
            for text,kwargs,reason in [
                    (row,dict(pin="0"*64),"stale"),(row,dict(version="2"),"unregistered"),
                    (row,dict(ipa=("s","e")),"mismatched"),(row+"\n"+row,{},"ambiguous"),
                    ("../"+row,{},"invalid WAV name"),("other.wav=さ,10,50,10",{},"unregistered"),
                    ("voice.wav=さ,10,50,10,40,5",{},"preutterance"),
                    ("voice.wav=さ,10,0,10",{},"boundary"),
                    ("voice.wav=さ,10,50,-500",{},"extent"),
                    ("voice.wav=さ,NaN,50,10",{},"milliseconds"),
                    ("voice.wav=せ,10,50,10",{},"unknown")]:
                try:
                    resolve(text,**kwargs)
                except ValueError as error:
                    assert reason in str(error),error
                else:
                    raise AssertionError(reason)
            print("PASS alias",rate,"UTF-8 BOM and CP932, 11 refusals")
            dest = folder/"registered.ostfpcm"
            assert resolve(row,timed=True)==(entry,prepared,2400,0)
            _,marked,anchor,cross = resolve("voice.wav=さ,10,50,-450,40,10",timed=True)
            assert (marked,anchor,cross)==(prepared,1920,480)
            for markers in ["-1,0","51,0","40,-1","40,41","40,0.01","0,10"]:
                try:
                    resolve("voice.wav=さ,10,50,-450,"+markers,timed=True)
                except ValueError as error:
                    assert "marker" in str(error) or "range" in str(error)
                else:
                    raise AssertionError(markers)
            dest.write_bytes(marked[0])
            subprocess.run([executable,"--markers",dest,str(anchor),str(cross)],check=True)
            subprocess.run([executable,"--recording",dest,str(key),str(a),str(b)],check=True)
            def reject(entry,table,reason):
                try:
                    prepare_recording(entry,table)
                except ValueError as error:
                    assert reason in str(error),error
                    return
                raise AssertionError("unexpected recorded voice")
            for edit in [dict(singer="other"),dict(version="2"),dict(language="es"),
                         dict(ipa=("s","e")),dict(root=68),dict(start=99)]:
                reject(replace(choice,**edit),registry,"unregistered")
            for edit in [dict(end=len(samples)+1),dict(vowel=choice.end-1)]:
                bad = replace(choice,**edit)
                reject(bad,{bad:path},"extent")
            # The same WAV can be explicitly keyed or analyzed on the worker.
            auto = replace(choice,root=None)
            reject(auto,registry,"unregistered")
            files[("test","1","voice.wav")] = padded,registration[1],None
            _,tuned = resolve(row)
            assert abs(tuned[1]-69)<.01
            errors = []
            def auto_entry(signal):
                return replace(auto,digest=write([0]*100+marker+signal+[0]*100))
            for frequency in (82.41,110,220.8,432,659.25):
                for harmonic in (False,True):
                    def signal(i):
                        t = tau*frequency*i/rate
                        return round(900+8000*sin(t)+(11500*sin(2*t)+3000*sin(3*t) if harmonic else 0))
                    entry = auto_entry([signal(i) for i in range(len(body))])
                    detected,midi,start,end = prepare_recording(entry,{entry:path})
                    err = abs(100*(midi-69)-1200*log2(frequency/440))
                    assert err<2,(rate,frequency,harmonic,midi,err)
                    errors.append(err)
                    if frequency==432 and not harmonic:
                        override = replace(entry,root=68)
                        assert prepare_recording(override,{override:path})[1]==68
                        dest.write_bytes(detected)
                        subprocess.run([executable,"--tuning",dest,str(midi)],check=True)
            rng = Random(7)
            for signal,reason in [
                    ([5000]*len(body),"energy"),
                    ([rng.randrange(-10000,10000) for _ in body],"irregular"),
                    ([round(9000*sin(tau*1000*i/rate)) for i in range(len(body))],"range"),
                    ([round(9000*sin(tau*(220 if i<len(body)//2 else 330)*i/rate))
                      for i in range(len(body))],"record")]:
                entry = auto_entry(signal)
                reject(entry,{entry:path},reason)
            print("PASS automatic root",rate,"worst cents",max(errors),flush=True)
            quiet = replace(choice,digest=write([0]*len(samples)))
            reject(choice,registry,"stale")
            reject(quiet,{quiet:path},"silent")
            stereo = replace(choice,digest=write(samples*2,2))
            reject(stereo,{stereo:path},"mono")
            print("PASS registered source",rate,"11 refusals")


if __name__=="__main__":
    check(Path(sys.argv[1]).resolve())
