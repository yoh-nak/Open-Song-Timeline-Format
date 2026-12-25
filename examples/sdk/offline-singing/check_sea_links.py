"""Render the eight-note Japanese preview phrase on the 48 kHz engine clock."""
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE/"clap"))
from render_voice import run
from check_cv_opening import score, validate_core_vocal_references


def sea():
    pitches = (62,65,69,67,65,64,62,62)
    doc = json.loads(score([(key,"m","a") for key in pitches]))
    doc["song"]["title"] = "青い海の上"
    clip = doc["tracks"][0]["clips"][0]
    perf = clip["vocalPerformances"][0]
    clock = doc["timeline"]
    clock["tempoChanges"] = [dict(at=0,bpm=96)]
    clock["duration"] = clock["sections"][0]["duration"] = clip["duration"] = 7680
    lyrics = doc["lyrics"]
    lyrics["phrases"][0].update(text="青い海の上", pronunciation="あおいうみのうえ")
    phones = []
    for i,(kana,ipa) in enumerate(zip("あおいうみのうえ",["a","o","i","ɯ","mi","no","ɯ","e"],strict=True)):
        unit = lyrics["units"][i]
        unit.update(text=kana,pronunciation=kana,phonetics=[dict(alphabet="ipa",language="ja",symbols=list(ipa))])
        note = clip["notes"][i]
        note.update(start=i*960,duration=960)
        onset,vowel = perf["phonemeEvents"][2*i:2*i+2]
        delay = 108 if len(ipa)==2 else 0
        if delay:
            onset.update(start=i*960,duration=delay,noteId=note["id"],symbol=ipa[0])
            phones.append(onset)
        vowel.update(start=i*960+delay,duration=960-delay,symbol=ipa[-1])
        phones.append(vowel)
    perf["phonemeEvents"] = phones
    raw = json.dumps(doc,ensure_ascii=False,indent=2).encode()
    validate_core_vocal_references(raw,len(raw))
    return raw

def check(folder, native=None):
    from base64 import b64decode, b64encode
    from hashlib import sha256
    from unittest.mock import patch
    import math
    import struct
    import subprocess
    import wave
    from negotiate import UnsupportedPhonemes

    raw = sea()
    folder.mkdir(parents=True,exist_ok=True)
    (folder/"sea.ostf").write_bytes(raw)
    pin = "9275b52f22885dc53b7fe26a5848003f8ccfdb1a2401e81a26036a2ebd646ad1"
    bank = HERE/"alto.formants.json"
    voice = "voice.lead"
    try:
        run(raw,voice,"extended")
    except UnsupportedPhonemes as exc:
        assert [x["symbol"] for x in exc.notation["diagnostics"]]==["m","n"]
    else:
        raise AssertionError("unexpected change in default inventory")

    def rms(xs):
        return math.sqrt(sum(x*x for x in xs)/len(xs))

    def write(name,packet):
        assert struct.unpack_from("<8sIIQ",packet)==(b"OSTFPCM1",48000,240480,0)
        samples = struct.unpack("<240480h",packet[24:])
        scale = 3000/rms(samples)
        matched = [round(x*scale) for x in samples]
        assert abs(rms(matched)-3000)<.01 and max(map(abs,matched))<32767
        with wave.open(str(folder/(name+".wav")),"wb") as wav:
            wav.setparams((1,2,48000,0,"NONE","NONE"))
            wav.writeframes(struct.pack("<240480h",*matched))
        def dip(e):
            ref = (rms(matched[e-1920:e-960])+rms(matched[e+960:e+1920]))/2
            return round(20*math.log10(rms(matched[e-240:e+240])/ref),3)
        def midi(at):
            x = matched[at-384:at+384]
            def error(k):
                return sum((a-b)**2 for a,b in zip(x,x[k:]))/(len(x)-k)
            k = min(range(100,176),key=error)
            a,b,c = (error(i) for i in (k-1,k,k+1))
            return 69+12*math.log2(48000/(k+.5*(a-c)/(a-2*b+c))/440)
        levels = []
        for edge,left,right in [(120000,67,65),(150000,65,64)]:
            assert abs(midi(edge-1680)-left)<.05
            assert abs(midi(edge+720)-right)<.05 and abs(midi(edge+4800)-right)<.05
            levels.append(dip(edge))
        print(name,levels,flush=True)
        return levels

    for alias in ("extended","compact-wide","alto"):
        args = (None, bank, pin) if alias=="alto" else (alias,)
        with patch("render_voice.NASAL_LINKS",("--nasal-m","--nasal-n")):
            basic = run(raw,voice,*args,nasal_links=True)
        linked = run(raw,voice,*args,nasal_links=True)
        assert basic!=linked and basic[:24+2*96000]==linked[:24+2*96000]
        old = write(alias+"-basic",basic)
        new = write(alias+"-linked",linked)
        assert new[0]-old[0]>.75 and abs(new[1]-old[1])<.2
        (folder/(alias+".ostfpcm")).write_bytes(linked)
    cmd = [sys.executable,"-I","-B","-X","utf8",str(HERE/"cast_worker.py"),
           "--nasal-links","--bank","alto",str(bank),pin]
    with subprocess.Popen(cmd,stdin=subprocess.PIPE,stdout=subprocess.PIPE) as worker:
        try:
            routes = json.loads(worker.stdout.readline())["routes"]
            def send(ticket,source,alias,start=0,frames=240480):
                cast = dict(format="offline-cast/1", sourceSha256=sha256(source).hexdigest(),
                            voices={voice:dict(route=alias,binding=routes[alias])})
                msg = dict(protocol="offline-cast-worker/1",ticket=ticket,
                           score=b64encode(source).decode(),cast=cast,start=start,frames=frames)
                worker.stdin.write(json.dumps(msg).encode()+b"\n")
                worker.stdin.flush()
                reply = json.loads(worker.stdout.readline())
                assert reply["ticket"]==ticket and not reply.get("error"),reply.get("error")
                stem = reply["voices"][voice]
                assert stem["selection"]==cast["voices"][voice]
                print(alias,ticket,stem["reuse"]["mode"],flush=True)
                return b64decode(stem["state"],validate=True),stem["reuse"]["mode"]
            full,mode = send(1,raw,"extended")
            assert full==(folder/"extended.ostfpcm").read_bytes() and mode=="full"
            for i,e in enumerate((120000,150000),2):
                part,mode = send(i,raw,"extended",e-2400,9600)
                assert mode=="reused" and part[24:]==full[24+2*(e-2400):24+2*(e+7200)]
            edit = json.loads(raw)
            edit["tracks"][0]["clips"][0]["notes"][5]["pitch"]+=1
            revised = json.dumps(edit,ensure_ascii=False).encode()
            changed,mode = send(4,revised,"extended")
            assert mode=="partial" and changed!=full and changed==run(revised,voice,"extended",nasal_links=True)
            for ticket,alias in enumerate(("compact-wide","alto"),5):
                result,mode = send(ticket,raw,alias)
                assert mode=="full" and result==(folder/(alias+".ostfpcm")).read_bytes()
            worker.stdin.close()
            assert worker.wait(timeout=30)==0
        finally:
            if worker.poll() is None:
                worker.kill()
    if native:
        import shutil
        from check import verify
        for file in ("voice.clap","host.exe"):
            shutil.copy2(native/file,folder/file)
        verify(folder,"plugin",full)
        # An independent one-shot host can request the same absolute region
        # as the persistent worker, including a non-block-aligned pickup.
        start, frames = 147601, 9601
        dest = folder/"nasal-region.ostfpcm"
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)/dest.name
            subprocess.run([sys.executable,"-I","-B","-X","utf8",str(HERE/"clap/render_voice.py"),
                            "--score",str(folder/"sea.ostf"),"--voice",voice,"--nasal-links",
                            "--singer","extended","--start",str(start),"--frames",str(frames),
                            "--output",str(target)],check=True)
            region = target.read_bytes()
        assert struct.unpack_from("<8sIIQ",region)==(b"OSTFPCM1",48000,frames,start)
        assert region[24:]==full[24+2*start:24+2*(start+frames)]
        dest.write_bytes(region)
        verify(folder,"nasal-region",region)
    print("PASS nasal score, matched WAVs, worker, seeks, edit and singer switches")


if __name__ == "__main__":
    check(*map(Path,sys.argv[1:]))
