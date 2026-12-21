"""Level the swept vowel tract during a syllable slide into a sustained note."""
import base64
from pathlib import Path
import sys

from check_vowel_release import FULL, SMALL, FLAGS, continuous, level, previous, mapping, run, rounded


def lower(singer,enabled):
    return singer+FLAGS+["--cycle-release=vowel","--syllable-slide"]+(["--sweep-level"] if enabled else [])


def save(folder,name,singer,bpm,enabled,prior=None):
    cmd=lower(singer,enabled)
    policy=mapping(cmd)[1] if singer==SMALL else None
    lead=FULL+FLAGS+["--rest-edge"]
    reports=run(rounded(bpm),folder/name,lead,routes={"voice.lower":cmd},
                ipa_map=policy,strict=True,mix=True,reuse=folder/prior if prior else None)
    print(folder.name,name,[r["mode"] for r in reports],flush=True)


def build(root):
    root.mkdir()
    for bpm in (100,90):
        (root/f"chain-{bpm}.ostf").write_bytes(rounded(bpm))
    for label,singer in (("extended",FULL),("compact",SMALL)):
        folder=root/label
        folder.mkdir()
        save(folder,"base",singer,100,False)
        save(folder,"revised",singer,100,True,"base")
        save(folder,"edit",singer,90,True,"revised")
        save(folder,"fresh",singer,90,True)


def peak(raw,edge):
    # Independent 5 ms windows relative to a 20 ms steady portion.
    body=level(raw,edge-3840,960)
    return max(level(raw,edge-1920+k*48,240) for k in range(36))-body


def trace(part,caps,label,*,lead_frames=2400):
    pulse=continuous.glottal_pulse
    edge=part["phonemes"][-1]["startFrame"]
    hz=[]
    def watch(*args,**kwargs):
        local=sys._getframe(1).f_locals
        if edge-lead_frames<=local["frame"]<edge+480:
            hz.append(local["hz"])
        return pulse(*args,**kwargs)
    continuous.glottal_pulse=watch
    try:
        reply=continuous.render(part,caps,continuous.PROFILES[label])
    finally:
        continuous.glottal_pulse=pulse
    assert len(hz)==lead_frames+480
    return hz,base64.b64decode(reply["audio"])


def check(folder,label,singer):
    from checkpoint_excerpt import excerpt, plan
    old,x,states=previous(folder/"base",1)
    job,y,points=previous(folder/"revised",1)
    assert old["capabilities"]["timing"]==job["capabilities"]["timing"]
    assert old["capabilities"]["engineId"]!=job["capabilities"]["engineId"]
    assert previous(folder/"base",0)[1]==previous(folder/"revised",0)[1]
    assert states==points
    cursor=0
    for event in job["phonemes"][1:]:
        b=event["startFrame"]-job["pcm"]["startFrame"]
        assert x[2*cursor:2*(b-1920)]==y[2*cursor:2*(b-1920)]
        cursor=b
    assert x[2*cursor:]==y[2*cursor:]
    for name,edge in (("revised",203040),("edit",203200)):
        job,raw,points=previous(folder/name,1)
        assert job["phonemes"][-1]["startFrame"]==edge
        part=plan(job,points,edge-3840,edge+480)
        offset=edge-part["pcm"]["startFrame"]
        pos=edge-job["pcm"]["startFrame"]
        prior,dry=trace(part,old["capabilities"],label)
        current,wet=trace(part,job["capabilities"],label)
        assert prior==current and current[0]>current[-1]
        assert wet==raw[2*(pos-offset):]
        assert dry[:2*(offset-1920)]==wet[:2*(offset-1920)] and dry[2*offset:]==wet[2*offset:]
        before,after=peak(dry,offset),peak(wet,offset)
        print(label,name,before,after,current[0],current[-1],flush=True)
        assert 0<after<before-1
        for a,b in ((edge-2400,edge),(edge,edge+480)):
            clip,_=excerpt(folder/name,1,a,b,lower(singer,True))
            assert clip==raw[2*(pos+a-edge):2*(pos+b-edge)]
    for name in ("0.wav","1.wav","mix.wav"):
        assert (folder/"edit"/name).read_bytes()==(folder/"fresh"/name).read_bytes()


def limits():
    import struct
    for value in (0,64,-32768,32767):
        raw=struct.pack("<3456h",*([value]*3456))
        audio=bytearray(raw)
        continuous._ease_swept_peak(audio,3456)
        assert audio==raw


def verify(root):
    limits()
    from check_cycle_release import listen_lower
    for label,singer in (("extended",FULL),("compact",SMALL)):
        check(root/label,label,singer)
    listen_lower(root)


if __name__=="__main__":
    root=Path(sys.argv[1])
    build(root)
    verify(root)
