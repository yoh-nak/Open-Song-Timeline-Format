"""Measured harmonic peaks of technical vowel signals, not a listening test."""
from hashlib import sha256
import math
from pathlib import Path
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory
import wave

from recorded_voice import Recording, prepare_recording, retune_vowel


def hz(key):
    return 440*2**((key-69)/12)


def peaks(signal,f0):
    # Independently project the steady middle onto the target harmonics.
    middle = signal[4200:13800]
    powers = {}
    for k in range(1,int(3200/f0)+1):
        w = 2*math.pi*k*f0/48000
        a = sum(x*math.sin(w*i) for i,x in enumerate(middle))
        b = sum(x*math.cos(w*i) for i,x in enumerate(middle))
        powers[k*f0] = a*a+b*b
    return [max((f for f in powers if lo<f<hi),key=powers.get)
            for lo,hi in [(350,1200),(1200,3150)]]


def check(exe,folder):
    for rate in (44100,48000):
        for centers in [(660,1980),(820,2300)]:
            partials = [(k*hz(52),.28*(k==1)+sum(math.exp(-.5*((k*hz(52)-f)/135)**2)
                         for f in centers)) for k in range(1,20)]
            tone = [round(4900*sum(a*math.cos(math.tau*f*i/rate) for f,a in partials))
                    for i in range(rate*2//5)]
            samples = [300]*(rate//20)+tone
            path = folder/"signal.wav"
            with wave.open(str(path),"wb") as stream:
                stream.setparams((1,2,rate,0,"NONE",""))
                stream.writeframes(struct.pack(f"<{len(samples)}h",*samples))
            entry = Recording("test","1","ja",("s","a"),sha256(path.read_bytes()).hexdigest(),
                              52,0,rate//20,len(samples))
            source = prepare_recording(entry,{entry:path})
            assert retune_vowel(source,52)==source
            original = struct.unpack_from("<19200h",source[0],24+4800)
            reference = peaks(original,hz(52))
            for key in (47,57):
                packet,root,lead,count = retune_vowel(source,key)
                assert (root,lead,count)==(key,2400,21600)
                assert packet[:24+2*lead]==source[0][:24+2*lead] and packet[-2:]==source[0][-2:]
                shifted = struct.unpack_from("<19200h",packet,24+2*lead)
                measured = peaks(shifted,hz(key))
                # Baseline at the ordinary rate change, evaluated on actual samples.
                ratio = hz(key)/hz(52)
                def at(pos):
                    j = int(pos)
                    return original[j]+(original[j+1]-original[j])*(pos-j)
                baseline = peaks([at(i*ratio) for i in range(13800)],hz(key))
                errors = [abs(x-y) for x,y in zip(measured,reference)]
                speed_errors = [abs(x-y) for x,y in zip(baseline,reference)]
                print(rate,centers,key,"reference",list(map(round,reference)),
                      "shifted",list(map(round,measured)),"speed",list(map(round,baseline)),flush=True)
                assert max(errors)<150 and sum(errors)<sum(speed_errors)
                dest = folder/"retuned.pcm"
                dest.write_bytes(packet)
                subprocess.run([exe,"--retuned",dest,str(key)],check=True)
            for args in [(source,58),((source[0],54,2400,21600),57),((source[0][:-2],52,2400,21600),57)]:
                try:
                    retune_vowel(*args)
                except ValueError:
                    continue
                raise AssertionError("unexpected transposition")


if __name__=="__main__":
    with TemporaryDirectory() as name:
        check(Path(sys.argv[1]).resolve(),Path(name))
