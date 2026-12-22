"""Route the paired score to two subprocesses with different /s/ generation."""
import json
from pathlib import Path
import sys

from connected_si import encode
from negotiate import run
from paired_mix import pair,previous_by_voice,rms,save
from paired_s import paired

HERE=Path(__file__).resolve().parent


def render(root,*,reverse=False,source=None):
    root.mkdir()
    if source is None:
        source=paired()
    prior=json.loads(source)
    prior["tracks"][1]["clips"][0]["notes"][6]["pitch"]+=2
    initial=encode(prior)
    (root/"paired.ostf").write_bytes(source)
    (root/"prior.ostf").write_bytes(initial)
    lead=[sys.executable,str(HERE/"parallel_vowels.py"),"--singer","extended","--connected-s"]
    lower=[sys.executable,str(HERE/"continuous.py"),"--singer","compact"]
    if reverse:
        lead,lower=lower,lead
    for label,score,reuse in (("base",initial,None),("edit",source,root/"base"),("full",source,None)):
        reports=run(score,root/label,lead,routes={"voice.lower":lower},strict=True,
                    mix=True,voice_ends=True,reuse=reuse,ipa_map=(HERE/"compact.json").read_bytes())
        for r in reports:
            print(label,r["voiceId"],r["engineId"],r["mode"],r.get("resumedAt"),flush=True)
    takes=previous_by_voice(root/"edit")
    args=takes["voice.lead"],takes["voice.lower"]
    _,_,previous=pair(*args,local=True)
    info,x,y=pair(*args,focused=True)
    (root/"placement.json").write_text(json.dumps(info,indent=2)+"\n",encoding="utf8")
    save(root/"mix.wav",y)
    for label,data in (("before",x),("previous",previous),("after",y)):
        scale=2048/rms(data)
        save(root/(label+".wav"),[round(v*scale) for v in data])


if __name__=="__main__":
    render(Path(sys.argv[1]))
