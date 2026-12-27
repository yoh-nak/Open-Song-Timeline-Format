"""Host-owned test tones, or an optional private CP932 alias directory."""
from hashlib import sha256
import math
from pathlib import Path
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory
import wave

sys.path.insert(0,str(Path(__file__).resolve().parents[4]/"sdk/python/src"))
from ostf_sdk._singing import _phones
from recorded_alias import prepare_bank_note, prepare_timed_alias
from recorded_voice import _estimate_root, _pitch_marks


def pin(raw):
    return sha256(raw).hexdigest()


def check(exe,data,folder,kana,key,encoding,synthetic):
    unit=dict(id="note",text="display",pronunciation=kana)
    ipa=tuple(_phones(unit)[0])
    path=folder/(kana+".wav")
    files={("local","1",path.name):(path,pin(path.read_bytes()),None)}
    aliases={("local","1",ipa):kana}
    args=(data,pin(data),"local","1",files,aliases,unit,key)
    _,original,anchor,cross=prepare_timed_alias(data,pin(data),kana,ipa,"local","1",
                                                files,encoding=encoding)
    source,root,vowel,end=original
    period=48000/(440*2**((root-69)/12))
    marks=_pitch_marks(source[24:],vowel,period)
    assert len(marks)>3 and 0<=marks[0]<marks[-1]<end-vowel
    assert all(.9*period<b-a<1.1*period for a,b in zip(marks,marks[1:]))
    if spectral:
        target,lead,count,pre,overlap = key,vowel,end,anchor,cross
        packet = subprocess.run([exe,"--transpose",str(root),str(vowel),str(key)],
                                input=source, capture_output=True,check=True).stdout
        assert packet[:24+2*vowel]==source[:24+2*vowel] and len(packet)==len(source)
        # All three decimated windows can agree on the same subharmonic.
        error=abs(_estimate_root(packet[24:],lead,count,full_rate=True)-key)*100
        assert error<=20,(kana,error)
        print("spectral",kana,root,key,round(error,3),"cents",flush=True)
        subprocess.run([exe,*map(str,(target,lead,count,pre,overlap))],input=packet,check=True)
    else:
        entry,prepared,pre,overlap=prepare_bank_note(*args,encoding=encoding)
        packet,target,lead,count=prepared
        assert (target,lead,count,pre,overlap)==(key,vowel,end,anchor,cross)
        assert source[:24+2*vowel]==packet[:24+2*vowel] and entry.ipa==ipa
        error=abs(_estimate_root(packet[24:],lead,count)-key)*100
        assert error<=20
        subprocess.run([exe,*map(str,(target,lead,count,pre,overlap))],input=packet,check=True)
    if synthetic and not spectral:
        manual=dict(unit,pronunciation="か",phonetics=[dict(alphabet="ipa",language="ja",
                                                         symbols=list(ipa))])
        assert prepare_bank_note(*args[:6],manual,key,encoding=encoding)[1]==prepared
        for i,bad in [(1,"0"*64),(2,"other"),(3,"2"),(4,{}),(5,{}),
                      (6,dict(unit,language="es")),(6,dict(unit,pronunciation="か")),
                      (6,dict(unit,phonetics=[dict(alphabet="x-sampa",symbols=["s","a"])])),
                      (7,80)]:
            changed=list(args)
            changed[i]=bad
            try:
                prepare_bank_note(*changed,encoding=encoding)
            except ValueError:
                continue
            raise AssertionError("invalid selection accepted")
    print("PASS",kana,key,len(marks),"marks",round(error,3),"cents")

    return (f"{key} {lead} {count} {pre} {overlap} {kana} {' '.join(ipa)}\n".encode()+packet)


clap_host=None
spectral=False
tracking=False


def ensemble(exe,items):
    if clap_host:
        if spectral:
            subprocess.run([*clap_host,"--recordings-tracking" if tracking else "--recordings-spectrum"],
                           input=f"{len(items)}\n".encode()+b"".join(items),check=True)
        from ostf_sdk._breath import texture
        air = struct.pack("<8sIIQ", b"OSTFPCM1", 48000, 3840, 0) + texture(b"bank-air", 3840, .8)
        subprocess.run([*clap_host,"--recordings-tracking-air" if tracking else "--recordings-air"],
                       input=f"{len(items)}\n".encode()+b"".join(items)+air,check=True)

    subprocess.run([exe,"--ensemble"],input=f"{len(items)}\n".encode()+b"".join(items),check=True)


def main(exe):
    # A late strong 13th harmonic makes the decimated detector prefer
    # a double or triple period. The underlying pitch remains constant.
    for hz in (310,311):
        tone=[round(8000*math.sin(math.tau*hz*i/48000)+
                    (10500 if i>15000 else 0)*math.sin(13*math.tau*hz*i/48000))
              for i in range(24000)]
        measured=_estimate_root(struct.pack("<24000h",*tone),0,24000)
        assert abs(measured-(69+12*math.log2(hz/440)))<.01
    # Real changes of pitch still fail the full-rate recheck.
    changing=[round(8000*math.sin(math.tau*(220 if i<15000 else 260)*i/48000))
              for i in range(24000)]
    try:
        _estimate_root(struct.pack("<24000h",*changing),0,24000)
    except ValueError:
        pass
    else:
        raise AssertionError("accepted an unstable recording")
    with TemporaryDirectory() as tmp:
        folder=Path(tmp)
        for rate,encoding in [(44100,"cp932"),(48000,"utf-8-sig")]:
            data="さ.wav=さ,0,50,0,40,10".encode(encoding)
            samples=[500]*(rate//20)
            for i in range(rate//2):
                phase=math.tau*220*i/rate+.14*math.sin(math.tau*7*i/rate)
                samples.append(round(8000*math.sin(phase)+3000*math.sin(3*phase)))
            with wave.open(str(folder/"さ.wav"),"wb") as w:
                w.setparams((1,2,rate,0,"NONE",""))
                w.writeframes(struct.pack(f"<{len(samples)}h",*samples))
            pair=[check(exe,data,folder,"さ",key,encoding,True) for key in (54,60)]
            ensemble(exe,pair)
            if tracking and clap_host and rate==48000:
                # Distinct alias bindings for the same calibration tone at
                # one key. A duplicate (IPA,key) in the bank is ambiguous.
                held=[pair[1]]
                for kana in ("か","た","い","し","な","ま"):
                    (folder/(kana+".wav")).write_bytes((folder/"さ.wav").read_bytes())
                    row=f"{kana}.wav={kana},0,50,0,40,10".encode(encoding)
                    held.append(check(exe,row,folder,kana,60,encoding,True))
                ensemble(exe,held)


def recorded_sequence(host,plugin,folder,mode="--nasal"):
    """Private optional fixture. Caller verifies the stable nasal region."""
    table=(folder/"oto.ini").read_bytes()
    payload=bytearray()
    cv=("な",("n","a")) if mode=="--nasal-n" else ("ま",("m","a"))
    sequence=(cv,("ん",("ɴ",)))
    if mode=="--english-nasals":
        sequence=(("ま",("m","a")),("な",("n","a")),("か",("k","a")),("ん",("ɴ",)))
    if mode=="--unvoiced":
        sequence=(("さ",("s","a")),("か",("k","a")),("は",("h","a")))
    if mode=="--stops":
        sequence=(("ば",("b","a")),("だ",("d","a")),("が",("ɡ","a")))
    for kana,ipa in sequence:
        path=folder/(kana+".wav")
        files={("local","1",path.name):(path,pin(path.read_bytes()),None)}
        aliases={("local","1",ipa):kana}
        args=(table,pin(table),"local","1",files,aliases,dict(id=kana,text=kana),65)
        if kana=="ん":
            for opts in ({},{"allow_nasal":1}):
                try:
                    prepare_bank_note(*args,encoding="cp932",**opts)
                except ValueError:
                    continue
                raise AssertionError("nasal needs explicit approval")
        row,(packet,key,vowel,end),pre,cross=prepare_bank_note(
            *args,encoding="cp932",allow_nasal=kana=="ん")
        assert row.ipa==ipa and key==65 and 0<=cross<=pre<=vowel<end
        payload.extend(f"{vowel} {end} {pre} {cross}\n".encode())
        payload.extend(packet)
    subprocess.run([host,plugin,mode],input=payload,check=True)


if __name__=="__main__":
    if len(sys.argv)==5 and sys.argv[1] in ("--nasal","--nasal-m","--nasal-n","--stops","--unvoiced","--english-nasals"):
        recorded_sequence(sys.argv[2],sys.argv[3],Path(sys.argv[4]),sys.argv[1])
        sys.exit(0)
    if "--tracking" in sys.argv:
        tracking=spectral=True
        sys.argv.remove("--tracking")
    if "--spectral" in sys.argv:
        spectral=True
        sys.argv.remove("--spectral")
    if len(sys.argv)>=5 and sys.argv[-3]=="--clap":
        clap_host=[Path(item).resolve() for item in sys.argv[-2:]]
        del sys.argv[-3:]
    executable=Path(sys.argv[1]).resolve()
    if len(sys.argv)==2:
        main(executable)
    elif len(sys.argv)==5:
        directory=Path(sys.argv[2])
        table=(directory/"oto.ini").read_bytes()
        items=[]
        failed=0
        for symbol in sys.argv[3]:
            try:
                items.append(check(executable,table,directory,symbol,int(sys.argv[4]),"cp932",False))
            except (ValueError,OSError,subprocess.CalledProcessError) as error:
                failed+=1
                print("REJECT",symbol,error)
        if failed:
            sys.exit(1)
        if items:
            ensemble(executable,items)
    else:
        sys.exit("check_bank_note.py EXE [PRIVATE_DIRECTORY KANA MIDI] [--spectral | --tracking] [--clap HOST PLUGIN]")
