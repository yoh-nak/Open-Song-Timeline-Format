"""Audition six controlled changes of oscillator phase at the same pitch."""
from pathlib import Path
import struct
import sys
import wave

from check_phase_levels import json,rms,sweep
from check_pitch_dependency import read


def repeat(root):
    for singer,midi in (("compact",46),("extended",48)):
        folder=root/singer
        j=json.loads((folder/"edit/0.request.json").read_bytes())
        p=j["phonemes"][3]
        origin=j["pcm"]["startFrame"]
        start,end=p["startFrame"]-origin,p["endFrame"]-origin
        consonant=read(folder/"edit/0.wav")[start:end]
        assert consonant==read(folder/"dry/0.wav")[start:end]
        # The preceding vowel is omitted. Taper that cut, retaining the /si/ junction.
        for i in range(240):
            consonant[i]=round(consonant[i]*i/239)
        for mode in ("cycle_si","phase_si"):
            data=[]
            for vowel in sweep(folder,singer,midi,[(i+.5)/12 for i in (0,6,2,8,4,10)],mode):
                for i in range(480):
                    vowel[-1-i]=round(vowel[-1-i]*i/479)
                data+=consonant+vowel+[0]*(24000-len(consonant)-len(vowel))
            assert len(data)==144000
            # One gain for all six gates, never normalize each syllable separately.
            scale=2048/rms(data)
            out=[round(v*scale) for v in data]
            dest=folder/(mode+"-six.wav")
            with wave.open(str(dest),"wb") as stream:
                stream.setparams((1,2,48000,0,"NONE","NONE"))
                stream.writeframes(struct.pack("<144000h",*out))
            assert read(dest)==out and abs(rms(out)-2048)<.1
            print(singer,mode,len(data),max(map(abs,out)),rms(out))


if __name__=="__main__":
    repeat(Path(sys.argv[1]))
