"""Opt-in parallel vowel resonances for the two formant reference singers."""
import argparse
import json
import sys

from continuous import ANTICIPATE, PROFILES, render


def capabilities(singer):
    base=ANTICIPATE
    return dict(base,engineId=f"formants-{singer}-parallel/1",supportedIPA=[*PROFILES[singer],"s"],
                timing=dict(base["timing"],lookaheadFrames=2304),
                range=dict(base["range"],stateFormat=base["range"]["stateFormat"]+"+vowel-blend/1"))


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--singer",choices=["compact","extended"],required=True)
    singer=parser.parse_args().singer
    caps=capabilities(singer)
    job=json.load(sys.stdin)
    if job["protocol"]!=caps["protocol"]:
        raise ValueError("protocol")
    if job["operation"]=="capabilities":
        print(json.dumps(caps))
    elif job["operation"]=="render" and job["capabilities"]==caps:
        print(json.dumps(render(job,caps,PROFILES[singer])))
    else:
        raise ValueError("unsupported operation or capabilities")
