"""Opt-in parallel vowel resonances for the two formant reference singers."""
import argparse
import json
import sys

from continuous import ANTICIPATE, PROFILES, render


def capabilities(singer, brief=False, *, rapid=False):
    base=ANTICIPATE
    caps=dict(base,engineId=f"formants-{singer}-parallel/1",supportedIPA=[*PROFILES[singer],"s"],
                timing=dict(base["timing"],lookaheadFrames=2304),
                range=dict(base["range"],stateFormat=base["range"]["stateFormat"]+"+vowel-blend/1"))
    if brief or rapid:
        caps=dict(caps,engineId=f"formants-{singer}-parallel-brief/1",briefOverlap=True,
                  range=dict(caps["range"],stateFormat=caps["range"]["stateFormat"]+"+short-vowels/1"))
    if rapid:
        # Keep the conservative transport bound. Only the vowel bank changes.
        caps=dict(caps,engineId=f"formants-{singer}-parallel-rapid/1",vowelLookaheadFrames=1440)
    return caps


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--singer",choices=["compact","extended"],required=True)
    mode=parser.add_mutually_exclusive_group()
    mode.add_argument("--rapid",action="store_true",help="use a 30 ms vowel overlap for the whole phrase")
    mode.add_argument("--brief",action="store_true",help="grade the blend on short vowels")
    args=parser.parse_args()
    singer=args.singer
    caps=capabilities(singer,args.brief,rapid=args.rapid)
    job=json.load(sys.stdin)
    if job["protocol"]!=caps["protocol"]:
        raise ValueError("protocol")
    if job["operation"]=="capabilities":
        print(json.dumps(caps))
    elif job["operation"]=="render" and job["capabilities"]==caps:
        print(json.dumps(render(job,caps,PROFILES[singer])))
    else:
        raise ValueError("unsupported operation or capabilities")
