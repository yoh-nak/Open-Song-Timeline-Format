"""Review the negotiated score, pitch, bank and PCM before reusing a render."""
from unittest.mock import patch
from check_singer_nasal_release import score,route,transcribe,render
from pathlib import Path
from hashlib import sha256
import json,sys

def encode(s):
    return json.dumps(s,ensure_ascii=False).encode()

def fixture():
    ipa=score()
    xs,issues=transcribe(ipa,[u["id"] for u in ipa["lyrics"]["units"]],"ipa","xsampa")
    assert not issues
    source=encode(xs)
    edit=dict(version=1,sourceSha256=sha256(source).hexdigest(),clipId="clip.lead",
              voiceId="voice.lead",noteId="lead.6",curveId="c.lead.6",at=2880,
              expectedCents=-50,cents=70)
    ipa["tracks"][0]["clips"][0]["vocalPerformances"][0]["pitchCurves"][6]["points"][0]["value"]=70
    return source,edit,encode(ipa)


def check(root):
    import negotiate
    source,edit,ipa=fixture()
    root.mkdir(parents=True,exist_ok=False)
    (root/"input.ostf").write_bytes(source)
    (root/"edited.ostf").write_bytes(ipa)
    bank=route("alto.demo",True)
    preview=root/"preview"
    plans,audit=render(source,preview,**bank,pitch_edit=edit,inspect_only=True,review=True)
    assert not preview.exists() and audit["renderSourceSha256"]==sha256(ipa).hexdigest()
    digest=audit["reviewSha256"]
    (root/"review.json").write_text(json.dumps(audit,ensure_ascii=False,indent=2),"utf8")
    assert plans[0]["singerBinding"]==bank["singer_bindings"]["voice.lead"]
    alt=source+b" "
    for case in ("singer","lower","pitch","engine","origin","notation","digest"):
        opts=route("extended" if case=="singer" else "alto.demo",case!="engine")
        if case=="lower":
            other=route("compact-wide",True)
            opts["routes"]["voice.lower"]=other["default"]
            opts["singer_bindings"]["voice.lower"]=other["singer_bindings"]["voice.lead"]
        raw=alt if case=="notation" else source
        proposal=dict(edit,sourceSha256=sha256(raw).hexdigest(),cents=60 if case=="pitch" else 70)
        with patch.object(negotiate,"exchange",wraps=negotiate.exchange) as calls, \
             patch.object(negotiate,"previous_by_voice",side_effect=AssertionError("cache read")):
            try:
                render(raw,preview,**opts,pitch_edit=proposal,reuse=root/"missing",
                       start_frame=0 if case=="origin" else None,
                       reviewed_sha256="0"*64 if case=="digest" else digest)
            except ValueError as exc:
                assert str(exc)=="stale render review",(case,exc)
            else:
                raise AssertionError(case)
            assert all(c.args[1]["operation"]=="capabilities" for c in calls.call_args_list)
            assert not preview.exists()
    print("seven stale reviews rejected before cache or render",flush=True)
    prior=None
    for label,raw,opts,extra in (
        ("original",source,route("extended",True),{}),
        ("joint",source,bank,dict(pitch_edit=edit,reviewed_sha256=digest)),
        ("restore",source,bank,{}),
        ("partial",source,bank,dict(pitch_edit=edit,reviewed_sha256=digest)),
        ("fresh",ipa,bank,{})):
        dest=root/label
        reports,log=render(raw,dest,**opts,**extra,pitch_plan=True,
                           reuse=prior if label!="fresh" else None)
        if extra:
            assert log==audit
        modes=[r["mode"] for r in reports]
        print(label,modes,reports[0].get("resumedAt"),flush=True)
        assert modes=={"original":["full","full"],"joint":["full","reused"],
                       "restore":["partial","reused"],"partial":["partial","reused"],
                       "fresh":["full","full"]}[label]
        prior=dest
    for f in ("0.wav","1.wav","mix.wav"):
        data=(root/"fresh"/f).read_bytes()
        assert all(data==(root/name/f).read_bytes() for name in ("joint","partial"))
        for name in ("restore","original"):
            assert (data==(root/name/f).read_bytes())==(f=="1.wav")
    print("fresh IPA matches both reviewed renders")


if __name__=="__main__":
    check(Path(sys.argv[1]).resolve())
