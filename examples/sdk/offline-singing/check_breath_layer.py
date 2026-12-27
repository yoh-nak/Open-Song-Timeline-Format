import struct, math, wave, sys, hashlib
from pathlib import Path
from ostf_sdk._breath import texture, render_breaths

from inhale_preview import smooth, RATE


def baseline(key, length, strength):
    # Broadband turbulence through three damped resonances. The mouth
    # opens then narrows, with a slower decay than the initial intake.
    seed, shade, timing = struct.unpack("<IHH", key[:8])
    scale = .92+.16*shade/65535
    crest = .31+.12*timing/65535
    bands = ((560, 210, 1.), (1480, 350, .72), (2820, 540, .38))
    poles = [math.exp(-math.pi*width/RATE) for _, width, _ in bands]
    last = [0.]*3
    prior = [0.]*3
    noise = 0.
    values = []
    for i in range(length):
        t = i/(length-1)
        envelope = smooth(t/crest)*smooth((1-t)/(1-crest))
        seed = (1664525*seed+1013904223) & 0xffffffff
        white = seed/2**31-1
        excitation = white-.72*noise
        noise = white
        sample = 0.
        for k, (center, _, gain) in enumerate(bands):
            r = poles[k]
            angle = math.tau*center*scale*(1+.12*envelope)/RATE
            current = (2*r*math.cos(angle)*last[k]-r*r*prior[k]
                       +math.sin(angle)*(1-r)*excitation)
            prior[k], last[k] = last[k], current
            sample += gain*current
        values.append(envelope*sample)
    rms = math.sqrt(sum(v*v for v in values)/length)
    gain = min(32768*.01*strength/rms, 32767/max(map(abs, values)))
    return struct.pack(f"<{length}h", *(round(gain*v) for v in values))



def check(folder):
    import json
    from ostf_sdk._offline_singing import _clock
    clock = _clock(dict(ppq=960,timeline=dict(tempoChanges=[dict(at=0,bpm=120),dict(at=960,bpm=60)])))
    event = dict(start=840,duration=240,kind="inhale",intensity=.6)
    def render(events, start=0, count=36000, occupied=()):
        return render_breaths("lead",events,clock,start,count,occupied=occupied)
    full, issues = render([event])
    assert not issues and any(full)
    assert not any(full[:2*21001]) and not any(full[2*29999:])
    assert render([event],23000,3000)[0] == full[46000:52000]
    assert render([event,event]) == (full,[(21000,30000,"occupied")])
    assert not any(render([event],occupied=[(29500,30200)])[0])
    assert not any(render([dict(event,intensity=0)])[0]) and not any(render([])[0])
    assert render([dict(event,kind="exhale")])[0] != full
    from inhale_preview import score_breath_layer
    performance = dict(voiceId="lead",breathEvents=[dict(event,start=-120)])
    clip = dict(start=960,vocalPerformances=[performance])
    score = dict(ppq=960,timeline=dict(tempoChanges=[dict(at=0,bpm=120),dict(at=1440,bpm=60)]),
                 tracks=[dict(clips=[clip])])
    fake = bytes([3])*72000
    layer = lambda: score_breath_layer(score,"lead",0,36000,preview=fake)[0]
    assert any(layer()) and layer() != fake
    performance["breathEvents"][0]["intensity"] = 0
    assert not any(layer())
    performance["breathEvents"].clear()
    assert layer() == fake
    meta = json.loads((folder/"lead/inhale.json").read_bytes())
    token = json.dumps([meta[k] for k in ("voiceId","leftEvent","rightEvent")],ensure_ascii=False)
    key = hashlib.sha256(token.encode()).digest()
    n = meta["endFrame"]-meta["startFrame"]
    offset = meta["startFrame"]-meta["pcm"]["startFrame"]
    with wave.open(str(folder/"lead.wav")) as f:
        dry = f.readframes(meta["pcm"]["frameCount"])
    assert not any(dry[2*offset:2*(offset+n)])
    layers = [baseline(key,n,1),texture(key,n,1),texture(key,n,1,"exhale")]
    assert hashlib.sha256(bytes(offset*2)+layers[1]+bytes(len(dry)-2*(offset+n))).hexdigest()==meta["pcmSha256"]
    def write(name,pcm):
        with wave.open(str(folder/name),"wb") as f:
            f.setparams((1,2,48000,0,"NONE","NONE"))
            f.writeframes(pcm)
    for name,layer in zip(("before","after","exhale"),layers):
        x = struct.unpack(f"<{n}h",layer)
        assert x[0]==x[-1]==0
        power = sum(v*v for v in x)
        rms = 10*math.log10(power/n/32768**2)
        assert abs(rms+40)<.01
        print(name, "dBFS",round(rms,3),"energy center ms",round(sum(i*v*v for i,v in enumerate(x))/power/48,2))
        write(name+".wav",dry[:2*offset]+layer+dry[2*(offset+n):])
    write("air.wav",bytes(24000)+bytes(48000).join(layers)+bytes(24000))
    print("PASS tempo, seek, mute, conflict, endpoints, level")


if __name__ == "__main__":
    check(Path(sys.argv[1]))
