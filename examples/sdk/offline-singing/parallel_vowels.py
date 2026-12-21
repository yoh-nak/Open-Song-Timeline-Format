"""Opt-in parallel vowel resonances for the two formant reference singers."""
import argparse
import base64
import math
import struct
import json
import sys
import zlib

from continuous import ANTICIPATE, ONSET_STATE, PROFILES, _friction_seed, coefficients, render


def capabilities(singer, brief=False, *, rapid=False, adaptive=False, sibilant=False, balanced=False, graded_s=False, rest_release=False, phrase_entry=False, steady_entry=False, soft_si=False, join_si=False, ease_si=False, cycle_si=False, phase_si=False, connected_s=False):
    phase_si=phase_si or connected_s
    cycle_si=cycle_si or phase_si
    ease_si=ease_si or cycle_si
    join_si=join_si or ease_si
    soft_si=soft_si or join_si
    steady_entry=steady_entry or soft_si
    phrase_entry=phrase_entry or steady_entry
    rest_release=rest_release or phrase_entry
    graded_s=graded_s or rest_release
    balanced=balanced or graded_s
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
    if graded_s:
        # Up to 66 ms of /s/, 40 ms of vowel and 48 ms of filter context.
        caps=dict(caps,engineId=f"formants-{singer}-parallel-graded-s/1",gradedSLevel=True,
                  timing=dict(caps["timing"],lookaheadFrames=7392))
    if rest_release:
        caps=dict(caps,engineId=f"formants-{singer}-parallel-rest-release/1",restRelease=True)
    if phrase_entry:
        caps=dict(caps,engineId=f"formants-{singer}-parallel-phrase-entry/1",phraseEntry=True)
    if steady_entry:
        caps=dict(caps,engineId=f"formants-{singer}-parallel-steady-entry/1",steadyEntry=True)
    if soft_si:
        # The final 75 ms depend on the next phone, inside the existing 154 ms bound.
        caps=dict(caps,engineId=f"formants-{singer}-parallel-soft-si/1",softSI=True)
    if join_si:
        caps=dict(caps,engineId=f"formants-{singer}-parallel-join-si/1",joinSI=True)
    if ease_si:
        caps=dict(caps,engineId=f"formants-{singer}-parallel-ease-si/1",easeSI=True)
    if cycle_si:
        caps=dict(caps,engineId=f"formants-{singer}-parallel-cycle-si/1",cycleSI=True)
    if phase_si:
        caps=dict(caps,engineId=f"formants-{singer}-parallel-phase-si/1",phaseSI=True)
    if connected_s:
        caps=dict(caps,engineId=f"formants-{singer}-parallel-connected-s/1",connectedS=True)
    return caps


def _smooth(t):
    t=max(0.,min(1.,t))
    return t*t*(3-2*t)


def _steady_attack(audio,start,dry):
    """Limit onset variation from the interaction of breath and pitched sound."""
    span=len(dry)
    if span<=192:
        return
    length=min(span,384)
    wet=struct.unpack_from(f"<{length}h",audio,2*start)
    # Estimate independent breath and voiced powers in two 2 ms windows.
    air=.01*sum(x*x for x in dry)/span
    targets=[]
    gains=[]
    for offset in (0,96):
        target=0.
        for i in range(offset,offset+96):
            t=_smooth(i/(span-1))
            target+=((.35+.65*t)*dry[i])**2+air*(_smooth(i/48)*(1-t))**2
        targets.append(target)
    # Keep the first window within 7 dB of the expected second window.
    targets[0]=max(targets[0],targets[1]*10**(-.7))
    for offset,target in zip((0,96),targets):
        actual=sum(x*x for x in wet[offset:offset+96])
        gains.append(max(-5.,min(5.,10*math.log10((target+96)/(actual+96)))))
    depth=_smooth((span-192)/192)
    for i,x in enumerate(wet):
        db=gains[0]+(gains[1]-gains[0])*_smooth((i-56)/80)
        db*=depth*(1-_smooth((i-144)/(length-145)))
        value=round(x*10**(db/20))
        struct.pack_into("<h",audio,2*(start+i),max(-32768,min(32767,value)))


def _phrase_entry(audio,origin,body,phones,points,vowels,voice_id,steady=False):
    """Shape fresh vowel attacks using only local PCM and the incoming checkpoint."""
    for event,point in zip(phones,points,strict=True):
        symbol=event["symbol"]
        if (symbol not in vowels or event["alphabet"]!="ipa" or event.get("namespace") is not None):
            continue
        # A reset tract is also observable when the first event is resumed.
        state=ONSET_STATE.unpack(base64.b64decode(point["state"],validate=True))
        if any(state[:9]) or state[-1]:
            continue
        start=event["startFrame"]-origin
        span=min(768,(event["endFrame"]-event["startFrame"])//3)
        if span<96 or start<0 or start+span>body:
            continue
        dry=struct.unpack_from(f"<{span}h",audio,2*start)
        # Drive the singer's own three vowel resonances with a local noise stream.
        seed=_friction_seed(zlib.crc32(voice_id.encode("utf8")),event["startFrame"])
        poles=coefficients(vowels[symbol])
        last=[0.]*3
        prior=[0.]*3
        air=[]
        for i in range(-192,span):
            seed=(22695477*seed+1)&0xffffffff
            noise=seed/2**31-1
            for k,(a,b,c) in enumerate(poles):
                last[k],prior[k]=a*last[k]-b*prior[k]+c*noise,last[k]
            if i>=0:
                air.append(last[0]+.7*last[1]+.4*last[2])
        scale=.10*math.sqrt(sum(x*x for x in dry)/(sum(x*x for x in air)+1e-12))
        depth=_smooth((span-96)/288)
        for i,(x,y) in enumerate(zip(dry,air)):
            t=i/(span-1)
            breath=scale*y*_smooth(i/48)*(1-_smooth(t))
            value=x+depth*((_smooth(t)-1)*.65*x+breath)
            struct.pack_into("<h",audio,2*(start+i),max(-32768,min(32767,round(value))))
        if steady:
            _steady_attack(audio,start,dry)


def _si_period(job,event):
    """Nominal glottal period at the vowel boundary, including the note's cents curve."""
    frame=event["startFrame"]
    note=next(n for n in job["notes"] if n["id"]==event["resolvedNoteId"])
    cents=0.
    if note["startFrame"]<=frame<note["endFrame"]:
        for curve in job["pitchCurves"]:
            if curve["targetNoteId"]!=note["id"]:
                continue
            points=curve["points"]
            index=0
            while index+1<len(points) and points[index+1]["frame"]<=frame:
                index+=1
            p=points[index]
            cents=p["value"]
            if curve["interpolation"]=="linear" and index+1<len(points) and frame>p["frame"]:
                q=points[index+1]
                cents+=(q["value"]-cents)*(frame-p["frame"])/(q["frame"]-p["frame"])
            break
    return 48000/(440*2**((note["midi"]+cents/100-69)/12))


def _ease_si(samples,start,duration,strength,period=0):
    """Spread an abrupt first voiced crest without tracking individual cycles."""
    if duration<=2688:
        return
    # A slow return limits a second surge. Keep at least 8 ms before the next phone.
    span=min(5760,duration-384)
    initial=math.sqrt(sum(x*x for x in samples[start:start+144])/144)
    body=math.sqrt(sum(x*x for x in samples[start+192:start+576])/384)
    excess=20*math.log10(max(1,body)/max(1600,initial))-5
    depth=min(6,max(0,excess)*.65)*strength*_smooth((duration-2688)/960)
    if not depth:
        return
    # Crossfade over roughly 131–152 Hz. Constrain the lift to the first 10 ms.
    period=min(period,480)
    low=_smooth((period-315)/52)
    for i in range(24,span):
        release=_smooth((i-24)/264)*_smooth((span-1-i)/(span-480))
        weight=release-.8*_smooth((i-24)/52)*_smooth((228-i)/96)
        if low:
            attack=_smooth((i-24)/72)*_smooth((.68*period-i)/(.35*period))
            weight+=low*(.16*release-2*attack-weight)
        value=samples[start+i]
        gain=10**(-depth*weight/20)
        if gain>1:
            gain=1+(gain-1)*(1-abs(value)/32768)**(1+.65*low)
        samples[start+i]=round(value*gain)


def _balance_si(samples,start,duration,strength,period):
    """Reference the attack to complete voiced cycles, preserving the boundary."""
    low=_smooth((period-300)/66)
    if not low or duration<2688:
        return
    n=min(576,round(period))
    early=math.sqrt(sum(x*x for x in samples[start:start+n])/n)
    body=math.sqrt(sum(x*x for x in samples[start+2*n:start+4*n])/(2*n))
    if min(early,body)<128:
        return
    # Crossfade the first 4 ms estimate into the cycle estimate before release.
    head=math.sqrt(sum(x*x for x in samples[start:start+192])/192)
    first=max(-3,min(3,20*math.log10(body/max(head,128))-3.0))
    db=max(-2.5,min(2.5,20*math.log10(body/early)-1.0))
    amount=strength*low*_smooth((duration-2688)/960)
    end=min(duration-384,5*n)
    for i in range(24,end):
        w=_smooth((i-24)/72)*_smooth((end-1-i)/(end-n))
        value=samples[start+i]
        gain=10**((first+(db-first)*_smooth((i-132)/102))*amount*w/20)
        if gain>1:
            gain=1+(gain-1)*(1-abs(value)/32768)
        samples[start+i]=round(value*gain)


def _join_si(samples,job,points):
    """Carry a short, band-limited jet across /s/ into /i/, even on a vowel seek."""
    from continuous import S_BANDS
    origin=job["pcm"]["startFrame"]
    seed0=zlib.crc32(job["voice"]["id"].encode("utf8")) ^ 0x53494A31
    for event,point in zip(job["phonemes"],points,strict=True):
        if event["symbol"]!="i" or event["alphabet"]!="ipa" or event.get("namespace") is not None:
            continue
        length=ONSET_STATE.unpack(base64.b64decode(point["state"],validate=True))[-1]
        onset=event["startFrame"]
        strength=_smooth((length-576)/864)*_smooth((event["endFrame"]-onset-480)/960)
        if not strength:
            continue
        # Absolute seed and fixed warmup reproduce the right half without prefix PCM.
        seed=_friction_seed(seed0,onset)
        a,b,c=S_BANDS[0]
        u=v=0.
        jet=[]
        for i in range(-288,192):
            seed=(22695477*seed+1)&0xffffffff
            u,v=a*u-b*v+c*(seed/2**31-1),u
            if i>=-144:
                jet.append(u)
        gain=1050*strength/math.sqrt(sum(x*x for x in jet)/len(jet)+1e-12)
        for i,x in enumerate(jet,-144):
            k=onset-origin+i
            if k<0:
                continue
            w=_smooth((i+144)/120)*_smooth((191-i)/168)
            value=samples[k]
            room=1-abs(value)/32768
            samples[k]=value+round(max(-32767,min(32767,gain*x*w))*room)
        if job["capabilities"].get("easeSI"):
            period=_si_period(job,event) if job["capabilities"].get("cycleSI") else 0
            _ease_si(samples,onset-origin,event["endFrame"]-onset,strength,period)
            if job["capabilities"].get("phaseSI"):
                _balance_si(samples,onset-origin,event["endFrame"]-onset,strength,period)


def _release_before_s(samples,end,duration,friction):
    """Ease the last loud vowel cycles without crossing the phone boundary."""
    strength=_smooth((duration-2400)/1440)*_smooth((friction-576)/864)
    if not strength:
        return
    level=math.sqrt(sum(x*x for x in samples[end-480:end])/480)
    prior=math.sqrt(sum(x*x for x in samples[end-960:end-480])/480)
    depth=min(7,max(0,20*math.log10(max(level/3200,prior/6900,1))))*strength
    if not depth:
        return
    for back in range(48,1920):
        w=_smooth((1920-back)/1152)*_smooth((back-48)/192)
        samples[end-back]=round(samples[end-back]*10**(-depth*w/20))


def render_balanced(job,caps,vowels):
    """Apply the negotiated PCM envelopes without modifying synthesis checkpoints."""
    result=render(job,caps,vowels)
    if not caps.get("relativeSLevel"):
        return result
    audio=bytearray(base64.b64decode(result["audio"]))
    origin=job["pcm"]["startFrame"]
    body=job["pcm"]["frameCount"]
    graded=caps.get("gradedSLevel",False)
    limit,required=(3168,1536) if graded else (2880,1920)
    phones=job["phonemes"]
    for left,right in zip(phones,phones[1:]):
        if (left["symbol"]!="s" or right["symbol"] not in vowels
                or left["endFrame"]!=right["startFrame"]
                or any(p["alphabet"]!="ipa" or p.get("namespace") is not None for p in (left,right))):
            continue
        a,b=left["startFrame"]-origin,left["endFrame"]-origin
        n=b-a
        if not (288<=n<=limit and a>=0 and b+required<=body and right["endFrame"]-origin>=b+required):
            continue
        consonant=struct.unpack_from(f"<{n}h",audio,2*a)
        vowel=struct.unpack_from("<960h",audio,2*(b+576))
        level=math.sqrt(sum(x*x for x in consonant)/n)
        target=min(32768*10**(-24/20),math.sqrt(sum(x*x for x in vowel)/960)*10**(-9/20))
        if level<128 or level>=target:
            continue
        gain=min(10**(3/20),target/level,32767/max(map(abs,consonant)))
        if graded:
            # Fade the correction itself, independently of the sample-edge taper.
            room=min(right["endFrame"]-origin,body)-b
            weight=(_smooth((n-288)/72)*_smooth((3168-n)/288)
                    *_smooth((room-1536)/384)*_smooth((level-128)/128))
            gain=1+(gain-1)*weight
        if gain<=1:
            continue
        ramp=min(96,n//4)
        for i,x in enumerate(consonant):
            t=min(1.,i/ramp,(n-1-i)/ramp)
            struct.pack_into("<h",audio,2*(a+i),round(x*(1+(gain-1)*t*t*(3-2*t))))
    if caps.get("restRelease"):
        for left,right in zip(phones,phones[1:]):
            gap=right["startFrame"]-left["endFrame"]
            if (gap<=0 or left["symbol"] not in vowels or left["alphabet"]!="ipa"
                    or left.get("namespace") is not None):
                continue
            # The resonators can remain audible after the drive has faded.
            # Taper only the last quarter at most, never the engine tail or rest.
            end=left["endFrame"]-origin
            duration=left["endFrame"]-left["startFrame"]
            span=min(duration//4,144+round(432*_smooth(gap/1200)))
            if span<2 or end>body or end<span:
                continue
            for i in range(span):
                pos=2*(end-1-i)
                value=struct.unpack_from("<h",audio,pos)[0]
                struct.pack_into("<h",audio,pos,round(value*_smooth(i/(span-1))))
    if caps.get("phraseEntry"):
        _phrase_entry(audio,origin,body,phones,result["checkpoints"],vowels,job["voice"]["id"],caps.get("steadyEntry",False))
    if caps.get("softSI"):
        from duet_si import soften
        samples=list(struct.unpack(f"<{len(audio)//2}h",audio))
        samples=soften(job,samples)
        if caps.get("joinSI"):
            _join_si(samples,job,result["checkpoints"])
        if caps.get("connectedS"):
            for p,q in zip(phones,phones[1:]):
                if (p["symbol"] in vowels and q["symbol"]=="s" and p["endFrame"]==q["startFrame"]
                        and all(e["alphabet"]=="ipa" and e.get("namespace") is None for e in (p,q))):
                    _release_before_s(samples,p["endFrame"]-origin,p["endFrame"]-p["startFrame"],
                                      q["endFrame"]-q["startFrame"])
        audio=struct.pack(f"<{len(samples)}h",*samples)
    result["audio"]=base64.b64encode(audio).decode("ascii")
    return result


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--singer",choices=["compact","extended"],required=True)
    mode=parser.add_mutually_exclusive_group()
    mode.add_argument("--connected-s",action="store_true",help="ease the end of a loud vowel before /s/")
    mode.add_argument("--phase-si",action="store_true",help="reduce phase-dependent level variation after /s/")
    mode.add_argument("--cycle-si",action="store_true",help="shape low /si/ attacks by the first pitch period")
    mode.add_argument("--ease-si",action="store_true",help="ease abrupt voiced attacks after joined /si/")
    mode.add_argument("--join-si",action="store_true",help="continue friction across the /si/ boundary")
    mode.add_argument("--soft-si",action="store_true",help="ease high frequencies at the end of IPA /s/ before /i/")
    mode.add_argument("--steady-entry",action="store_true",help="stabilize breath level at vowel entry")
    mode.add_argument("--phrase-entry",action="store_true",help="add a soft breath on fresh vowel attacks")
    mode.add_argument("--rest-release",action="store_true",help="fade voiced resonance before internal rests")
    mode.add_argument("--graded-s",action="store_true",help="ease /s/ gain near duration limits")
    mode.add_argument("--balanced",action="store_true",help="support weak /s/ relative to the following vowel")
    mode.add_argument("--sibilant",action="store_true",help="adaptive vowels with shaped /s/ and a soft attack")
    mode.add_argument("--adaptive",action="store_true",help="choose 30–48 ms per adjoining vowel pair")
    mode.add_argument("--rapid",action="store_true",help="use a 30 ms vowel overlap for the whole phrase")
    mode.add_argument("--brief",action="store_true",help="grade the blend on short vowels")
    args=parser.parse_args()
    singer=args.singer
    caps=capabilities(singer,args.brief,rapid=args.rapid,adaptive=args.adaptive,sibilant=args.sibilant,balanced=args.balanced,graded_s=args.graded_s,rest_release=args.rest_release,phrase_entry=args.phrase_entry,steady_entry=args.steady_entry,soft_si=args.soft_si,join_si=args.join_si,ease_si=args.ease_si,cycle_si=args.cycle_si,phase_si=args.phase_si,connected_s=args.connected_s)
    job=json.loads(sys.stdin.buffer.read().decode("utf8"))
    if job["protocol"]!=caps["protocol"]:
        raise ValueError("protocol")
    if job["operation"]=="capabilities":
        print(json.dumps(caps))
    elif job["operation"]=="render" and job["capabilities"]==caps:
        print(json.dumps(render_balanced(job,caps,PROFILES[singer])))
    else:
        raise ValueError("unsupported operation or capabilities")
