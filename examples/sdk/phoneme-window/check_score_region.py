"""First offline region with no stored PCM, then independent full WAV comparisons."""
from pathlib import Path
from hashlib import sha256
from unittest.mock import patch
import json
import sys
import wave

from check_formant_bank import selection, fixture, revised, render, cast
from xsampa_host import render_score_region
import negotiate


def check(root):
    root.mkdir(parents=True)
    source, _ = fixture()
    alternate = root/"another.json"
    alternate.write_bytes(revised())
    first, second = selection(), selection(alternate, sha256(alternate.read_bytes()).hexdigest())
    start, end = 107125, 133000
    def take(options, **kw):
        return render_score_region(source, start=start, end=end, start_frame=12000, **options, **kw)
    def compare(folder, result):
        shape=result["pcm"]
        assert shape["startFrame"]==start and shape["frameCount"]==end-start
        for stem, file in (("voice.lead","0"), ("voice.lower","1"), ("mix","mix")):
            pcm=result["mix"] if stem=="mix" else result["stems"][stem]["audio"]
            with wave.open(str(folder/(file+".wav")),"rb") as w:
                w.setpos(start-12000)
                assert pcm==w.readframes(end-start) and len(pcm)==2*(end-start)

    a, audit = take(first)
    b, other = take(second)
    assert list(root.iterdir())==[alternate]
    assert a["stems"]["voice.lead"]["audio"]!=b["stems"]["voice.lead"]["audio"]
    assert a["stems"]["voice.lower"]["audio"]==b["stems"]["voice.lower"]["audio"]
    assert audit["reviewSha256"]!=other["reviewSha256"]
    assert audit["sourceSha256"]==sha256(source).hexdigest()
    print("bank switch",a["pcm"],flush=True)
    for label, config, result, record in (("first",first,a,audit),("second",second,b,other)):
        render(source,root/label,**config,start_frame=12000,reviewed_sha256=record["reviewSha256"])
        compare(root/label,result)
    with patch.object(negotiate,"exchange",wraps=negotiate.exchange) as calls:
        try:
            take(second,reviewed_sha256=audit["reviewSha256"])
        except ValueError as e:
            assert "stale render review" in str(e)
        else:
            raise AssertionError("stale review")
        try:
            take(cast("compact"))
        except negotiate.UnsupportedPhonemes as e:
            issues=e.notation["diagnostics"]
            assert any(i["symbol"]=="M" and i["ipa"]=="ɯ" and i["voiceId"]=="voice.lead" for i in issues)
            print("blocked",len(issues),flush=True)
        else:
            raise AssertionError("unsupported IPA")
        try:
            render_score_region(source,start=0,end=1,**first)
        except ValueError as e:
            assert "outside mix extent" in str(e)
        else:
            raise AssertionError("outside")
        assert all(call.args[1]["operation"]=="capabilities" for call in calls.call_args_list)
    doc=json.loads(source)
    doc["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"][1].update(
        alphabet="xsampa",symbol="unknown")
    with patch.object(negotiate,"exchange",side_effect=AssertionError):
        data, audit=render_score_region(json.dumps(doc).encode(),start=start,end=end,**first)
        assert data is None and audit["diagnostics"][0]["code"]=="unmapped-token"
    print("PASS",flush=True)


def ends(root):
    source,_ = fixture()
    doc=json.loads(source)
    clip=doc["tracks"][0]["clips"][0]
    clip["notes"][-1]["duration"]=720
    clip["vocalPerformances"][0]["phonemeEvents"][-1]["duration"]=720
    raw=json.dumps(doc).encode()
    options=dict(selection(),voice_ends=True)
    dest=root/"ends"
    plans,audit=render(raw,None,**options,inspect_only=True,review=True)
    pin=audit["reviewSha256"]
    assert not dest.exists()
    region,_=render_score_region(raw,start=240000,end=252480,reviewed_sha256=pin,**options)
    assert not dest.exists()
    assert region["stems"]["voice.lead"]["paddingFrames"]==12000
    assert region["stems"]["voice.lower"]["paddingFrames"]==0
    render(raw,dest,**options,reviewed_sha256=pin)
    for file,voice in (("0","voice.lead"),("1","voice.lower"),("mix",None)):
        with wave.open(str(dest/(file+".wav")),"rb") as w:
            w.setpos(240000-plans[0]["pcm"]["startFrame"])
            expected=w.readframes(12480).ljust(24960,b"\0")
        actual=region["mix"] if voice is None else region["stems"][voice]["audio"]
        assert actual==expected
    print("unequal ends PASS",flush=True)


if __name__=="__main__":
    root=Path(sys.argv[1]).resolve()
    check(root)
    ends(root)
