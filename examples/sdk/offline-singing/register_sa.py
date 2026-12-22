"""Transpose the same short /sa/ in both parts, preserving all other score data."""
import json
from pathlib import Path
import sys

from rotate_s import audition,compare,encode,phrase,previous_by_voice,render,rms,save
from connected_si import read
from bend_si import smooth


def score(midi):
    song=json.loads(phrase())
    for part in song["tracks"]:
        part["clips"][0]["notes"][3]["pitch"]=midi
    return encode(song)


def listening_reels(root):
    """Same phrase window for all registers, with 400 ms between excerpts."""
    for label in ("original","reverse"):
        for mode in ("original","fixed","selected"):
            reel=[]
            for midi in (57,69,81):
                folder=root/str(midi)/label
                if mode=="original":
                    takes=previous_by_voice(folder/"edit")
                    baseline=compare(takes,score(midi))[2]
                    scale=2048/rms(baseline)
                    save(folder/"original.wav",[round(v*scale) for v in baseline])
                source=read(folder/(mode+".wav"))
                # [57600,86400) spans the preceding vowel, both /sa/ and the rest.
                part=source[28800:57600]
                for i in range(480):
                    part[i]=round(part[i]*smooth(i/479))
                gain=2048/rms(part)
                excerpt=[round(v*gain) for v in part]
                if max(map(abs,excerpt))>32767:
                    raise ValueError("comparison exceeds PCM headroom")
                reel.extend(excerpt+[0]*19200)
            save(root/(label+"-"+mode+".wav"),reel)


if __name__=="__main__":
    root=Path(sys.argv[1])
    root.mkdir()
    for midi in (57,69,81):
        source=score(midi)
        (root/str(midi)).mkdir()
        for label in ("original","reverse"):
            folder=root/str(midi)/label
            render(folder,reverse=label=="reverse",source=source)
            audition(folder,source)
    listening_reels(root)
