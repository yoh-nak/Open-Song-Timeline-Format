"""Opt-in parallel vowel resonances for the two formant reference singers."""
import argparse
import base64
import math
import struct
import json
import sys

from continuous import ANTICIPATE, PROFILES, render


def capabilities(singer, brief=False, *, rapid=False, adaptive=False, sibilant=False, balanced=False):
    sibilant=sibilant or balanced
    base=ANTICIPATE
    caps=dict(base,engineId=f"formants-{singer}-parallel/1",supportedIPA=[*PROFILES[singer],"s"],
                timing=dict(base["timing"],lookaheadFrames=2304),
                range=dict(base["range"],stateFormat=base["range"]["stateFormat"]+"+vowel-blend/1"))
    if brief or rapid or adaptive or sibilant:
        caps=dict(caps,engineId=f"formants-{singer}-parallel-brief/1",briefOverlap=True,
                  range=dict(caps["range"],stateFormat=caps["range"]["stateFormat"]+"+short-vowels/1"))
    if rapid:
        # Keep the conservative transport bound. Only the vowel bank changes.
        caps=dict(caps,engineId=f"formants-{singer}-parallel-rapid/1",vowelLookaheadFrames=1440)
    if adaptive or sibilant:
        caps=dict(caps,engineId=f"formants-{singer}-parallel-adaptive/1",adaptiveVowelOverlap=True)
    if sibilant:
        # The next vowel needs the preceding /s/ duration on checkpoint resume.
        state=caps["range"]["stateFormat"].replace("formant-state-le/1","formant-onset-state-le/1")
        caps=dict(caps,engineId=f"formants-{singer}-parallel-sibilant/1",
                  shapedS=True,briefS=True,linkedS=True,sRelease=True,
                  postSAttackFrames=288,preSReleaseFrames=576,
                  range=dict(caps["range"],stateFormat=state))
    if balanced:
        # 60 ms of /s/ + 40 ms of vowel + 48 ms of vowel lookahead.
        caps=dict(caps,engineId=f"formants-{singer}-parallel-balanced/1",relativeSLevel=True,
                  vowelLookaheadFrames=2304,timing=dict(caps["timing"],lookaheadFrames=7104))
    return caps


def render_balanced(job,caps,vowels):
    """Change only the middle of a complete /s/. Preserve synthesis checkpoints."""
    result=render(job,caps,vowels)
    if not caps.get("relativeSLevel"):
        return result
    audio=bytearray(base64.b64decode(result["audio"]))
    origin=job["pcm"]["startFrame"]
    body=job["pcm"]["frameCount"]
    phones=job["phonemes"]
    for left,right in zip(phones,phones[1:]):
        if (left["symbol"]!="s" or right["symbol"] not in vowels
                or left["endFrame"]!=right["startFrame"]
                or any(p["alphabet"]!="ipa" or p.get("namespace") is not None for p in (left,right))):
            continue
        a,b=left["startFrame"]-origin,left["endFrame"]-origin
        n=b-a
        if not (288<=n<=2880 and a>=0 and b+1920<=body and right["endFrame"]-origin>=b+1920):
            continue
        consonant=struct.unpack_from(f"<{n}h",audio,2*a)
        vowel=struct.unpack_from("<960h",audio,2*(b+576))
        level=math.sqrt(sum(x*x for x in consonant)/n)
        target=min(32768*10**(-24/20),math.sqrt(sum(x*x for x in vowel)/960)*10**(-9/20))
        if level<128 or level>=target:
            continue
        gain=min(10**(3/20),target/level,32767/max(map(abs,consonant)))
        if gain<=1:
            continue
        ramp=min(96,n//4)
        for i,x in enumerate(consonant):
            t=min(1.,i/ramp,(n-1-i)/ramp)
            struct.pack_into("<h",audio,2*(a+i),round(x*(1+(gain-1)*t*t*(3-2*t))))
    result["audio"]=base64.b64encode(audio).decode("ascii")
    return result


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--singer",choices=["compact","extended"],required=True)
    mode=parser.add_mutually_exclusive_group()
    mode.add_argument("--balanced",action="store_true",help="support weak /s/ relative to the following vowel")
    mode.add_argument("--sibilant",action="store_true",help="adaptive vowels with shaped /s/ and a soft attack")
    mode.add_argument("--adaptive",action="store_true",help="choose 30–48 ms per adjoining vowel pair")
    mode.add_argument("--rapid",action="store_true",help="use a 30 ms vowel overlap for the whole phrase")
    mode.add_argument("--brief",action="store_true",help="grade the blend on short vowels")
    args=parser.parse_args()
    singer=args.singer
    caps=capabilities(singer,args.brief,rapid=args.rapid,adaptive=args.adaptive,sibilant=args.sibilant,balanced=args.balanced)
    job=json.load(sys.stdin)
    if job["protocol"]!=caps["protocol"]:
        raise ValueError("protocol")
    if job["operation"]=="capabilities":
        print(json.dumps(caps))
    elif job["operation"]=="render" and job["capabilities"]==caps:
        print(json.dumps(render_balanced(job,caps,PROFILES[singer])))
    else:
        raise ValueError("unsupported operation or capabilities")
