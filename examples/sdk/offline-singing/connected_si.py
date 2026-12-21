"""Connected bilingual vocalise for an offline engine, with no injected state."""
import json
from pathlib import Path
import struct
import sys
import wave

from check_engine_si import HERE,encode,read,rms,run


def phrase():
    song=json.loads((HERE/"mixed.ostf").read_bytes())
    song["timeline"]["tempoChanges"]=[dict(at=0,bpm=100),dict(at=3360,bpm=80)]
    lyrics=song["lyrics"]
    lyrics["units"]=[]
    lyrics["alignments"]=[]
    vowels=[("あ","a"),("え","e"),("い","i"),("お","o"),("う","ɯ")]
    for i in range(10):
        text,symbol=vowels[i//2]
        unit=dict(id=f"u.{i}",phraseId=lyrics["phrases"][0]["id"],
                  text="sí" if i%2 else text,pronunciation="sí" if i%2 else text)
        unit["phonetics"]=[dict(alphabet="ipa",language="es" if i%2 else "ja",
                               symbols=["s","i"] if i%2 else [symbol])]
        lyrics["units"].append(unit)
    lyrics["phrases"][0]["text"]=" ".join(u["text"] for u in lyrics["units"])
    for track in song["tracks"]:
        label=track["id"]
        lead=label=="lead"
        clip=track["clips"][0]
        perf=clip["vocalPerformances"][0]
        clip["notes"]=[]
        perf["pitchCurves"]=[]
        phones=perf["phonemeEvents"]=[]
        for i,unit in enumerate(lyrics["units"]):
            key=f"{label}.{i}"
            at=480*i
            pitch=48 if i%2 else (50,53,51,46,45)[i//2]
            clip["notes"].append(dict(id=key,start=at,duration=480,pitch=pitch if lead else pitch-5))
            lyrics["alignments"].append(dict(id="link."+key,voiceId=perf["voiceId"],
                                             unitIds=[unit["id"]],noteIds=[key]))
            if lead and i%2:
                phones.append(dict(id="s."+key,unitId=unit["id"],alphabet="ipa",symbol="s",
                                   start=at-120,duration=120))
            phones.append(dict(id="v."+key,unitId=unit["id"],noteId=key,alphabet="ipa",
                               symbol=unit["phonetics"][0]["symbols"][-1],
                               start=at,duration=360 if lead and not i%2 else 480))
    return encode(song)


def host(source,folder,singer,mode="phase-si",prior=None,*,voice_ends=False):
    policy=json.loads((HERE/"compact.json").read_bytes())
    policy["engines"][f"formants-compact-parallel-{mode}/1"]=policy["engines"].pop("formants-compact/1")
    command=[sys.executable,str(HERE/"parallel_vowels.py"),"--singer",singer,"--"+mode]
    reports=run(source,folder,command,strict=True,mix=True,voice_ends=voice_ends,reuse=prior,ipa_map=encode(policy))
    return {r["voiceId"]:(r,read(folder/f"{i}.wav"),json.loads((folder/f"{i}.request.json").read_bytes()))
            for i,r in enumerate(reports)}
