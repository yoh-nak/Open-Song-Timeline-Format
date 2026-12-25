from pathlib import Path
import sys,json,struct,math,wave,subprocess
from check_xsampa_host import HOST,events,render
from timed_notation import transcribe

def samples(folder):
    with wave.open(str(folder/'0.wav')) as w:
        return struct.unpack(f'<{w.getnframes()}h',w.readframes(w.getnframes()))

def rms(x):
    return math.sqrt(sum(v*v for v in x)/len(x))

def levels(x,edge):
    return [round(20*math.log10(rms(x[edge+i:edge+i+144])),2) for i in range(-288,864,144)]

def preview(path,x):
    gain=2000/rms(x)
    y=[round(v*gain) for v in x]
    assert max(map(abs,y))<32768 and abs(rms(y)-2000)<.1
    with wave.open(str(path),"wb") as w:
        w.setparams((1,2,48000,0,"NONE","NONE"))
        w.writeframes(struct.pack(f"<{len(y)}h",*y))


def check(root):
    from continuous import _balance_air_valley
    from reuse import previous
    for row in [(4000,900,4000,4000),(4000,0,0,4000),(32767,20000,20000,32767)]:
        buf=bytearray(struct.pack("<576h",*(v for v in row for _ in range(144))))
        original=bytes(buf)
        _balance_air_valley(buf,0,864)
        assert buf==original
    bad=subprocess.run([sys.executable,"-B",str(HOST/"continuous.py"),"--air-valley"],
                       input=b"",capture_output=True)
    assert bad.returncode==2 and b"--air-valley requires" in bad.stderr
    score=json.loads((HOST/'mixed.ostf').read_bytes())
    lead=events(score)
    lead[0]['symbol'],lead[3]['symbol']='ɸ','ɕ'
    xs,issues=transcribe(score,[u['id'] for u in score['lyrics']['units']],'ipa','xsampa')
    assert not issues
    source=json.dumps(xs).encode()
    cmd=[sys.executable,'-B',str(HOST/'continuous.py'),'--singer']
    routes={'voice.lower':cmd+['extended']}
    opts='--glottal --bilabial --fricative-sh --quick-voicing --air-level --settle-entry --air-handoff --air-onset-level --long-air-blend'.split()
    for singer in ('extended','compact-wide'):
        before,after=root/(singer+"-base"),root/singer
        base=cmd+[singer]+opts
        trial=base+["--air-valley"]
        render(source,before,base,routes)
        reports,_=render(source,after,trial,routes,reuse=before)
        assert [r["mode"] for r in reports]==["full","reused"]
        a,b=samples(before),samples(after)
        request=json.loads((after/'0.request.json').read_bytes())
        edge=request['phonemes'][0]['endFrame']-request['pcm']['startFrame']
        assert edge==3000 and len(a)==len(b)
        assert a[:edge+48]==b[:edge+48] and a[edge+528:]==b[edge+528:]
        assert all(x*y>=0 for x,y in zip(a,b))
        for name,x in (("before",a),("after",b)):
            preview(root/(singer+"-"+name+".wav"),x)
        old,new=levels(a,edge),levels(b,edge)
        def dip(row):
            return row[2]-min(row[3:5])
        assert 0 < dip(new) < dip(old)
        print(singer,old,new,flush=True)
    edit=json.loads(source)
    events(edit)[3]["symbol"]="p\\"
    changed=json.dumps(edit).encode()
    reports,_=render(changed,root/"partial",trial,routes,reuse=after)
    print([r["mode"] for r in reports],flush=True)
    assert [r["mode"] for r in reports]==["partial","reused"]
    render(changed,root/"fresh",trial,routes)
    assert previous(root/"partial",0)==previous(root/"fresh",0)
    assert (root/"partial/mix.wav").read_bytes()==(root/"fresh/mix.wav").read_bytes()
    print("PASS",flush=True)


if __name__=='__main__':
    check(Path(sys.argv[1]).resolve())
