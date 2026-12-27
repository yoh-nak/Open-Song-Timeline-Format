"""Compare native quantized waveform harmonics with the SDK vowel and nasal models."""
from pathlib import Path
import math
import subprocess
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[4]/"sdk/python/src"))
from ostf_sdk._singing import _onset_frames, _phones, _CV_KANA, _KANA, _spectrum, _SONORANTS, _STOPS


def check(exe):
    inventory={"example":("warm","aiueoɯɑyɛɴ"),"second":("bright","aiueoɴ")}
    missing={(bank,vowel,key) for bank,(_,symbols) in inventory.items()
             for vowel in (*symbols,"labial","velar") for key in range(36,97)}
    peak=0
    count=0
    for line in subprocess.check_output([exe,"--spectrum"]).decode("utf8").splitlines():
        bank,phone,note,*values=line.split()
        key=int(note)
        missing.remove((bank,phone,key))
        expected=_spectrum(phone,440*2**((key-69)/12),inventory[bank][0])
        assert len(values)==len(expected)
        for actual,target in zip(values,expected):
            error=abs(float(actual)-target)
            assert error<0.00002,(bank,phone,key,error)
            peak=max(peak,error)
            count+=1
    assert not missing
    print("PASS 1220 native tables,",count,"harmonics, max absolute error",peak)


def smooth(x):
    x=max(0,min(1,x))
    return x*x*(3-2*x)


def check_closures(exe):
    singers={"example":"warm","second":"bright"}
    missing={(bank,phone) for bank in singers for phone in "mnlɾbdɡ"}
    count=peak=0
    for line in subprocess.check_output([exe,"--closures"]).decode("utf8").splitlines():
        bank,phone,period,*values=line.split()
        missing.remove((bank,phone))
        steps=range(0,12000,23)
        assert len(values)==len(steps) and int(period)==1964
        spectra=[_spectrum((phone,"a",k*.25),440,singers[bank]) for k in range(4)]
        spectra.append(_spectrum("a",440,singers[bank]))
        if phone in _SONORANTS:
            level,hold=_SONORANTS[phone][-2:]
            end=12000
        else:
            closure,_,hold,_,_=_STOPS[phone]
            level=.16
            end=round(closure*12000)  # exclude the stochastic release
        for i,actual in zip(steps,values):
            if i>=end:
                break
            phase=math.tau*18*((i-12000)%1964)/1964
            tables=[round(24576*sum(w*math.sin(j*phase) for j,w in enumerate(weights,1)))
                    for weights in spectra]
            t=i/12000
            amount=smooth((t-hold)/(1-hold))
            x=4*amount
            k=min(3,int(x))
            cv=tables[k]+(tables[k+1]-tables[k])*(x-k)
            gain=level*(1-.91*smooth(1-abs(t-.42)/.19)) if phone=="ɾ" else level
            expected=round((gain*cv*(1-amount)+tables[4]*amount)*smooth(i/144))
            error=abs(int(actual)-expected)
            assert error<=1,(bank,phone,i,actual,expected)
            peak=max(peak,error)
            count+=1
    assert not missing
    print("PASS 14 voiced onsets,",count,"samples, max s16 error",peak)


def check_lyrics(exe):
    missing=set(_CV_KANA) | set(_KANA) | {"ん","ン"}
    total=len(missing)
    for line in subprocess.check_output([exe,"--lyrics"]).decode("utf8").splitlines():
        code,onset,nucleus,*frames=line.split()
        text=chr(int(code))
        missing.remove(text)
        phones,_,warning=_phones({"id":"unit","text":text})
        assert not warning and phones==([nucleus] if onset=="-" else [onset,nucleus]),text
        assert list(map(int,frames))==[2*_onset_frames({"phones":phones,"start":0,"end":g//2})
                                      for g in (1440,4327,24000)],text
    assert not missing,missing
    print("PASS native kana vs Python",total)


if __name__=="__main__":
    check(Path(sys.argv[1]).resolve())
    check_closures(Path(sys.argv[1]).resolve())
    check_lyrics(Path(sys.argv[1]).resolve())
