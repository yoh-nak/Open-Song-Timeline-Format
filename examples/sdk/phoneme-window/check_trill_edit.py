"""Use external pitch edits in IPA and X-SAMPA. Compare against an edited OSTF."""
from hashlib import sha256
from pathlib import Path
import json
import sys
import wave

from check_trill_curve import score, route, previous, run
from timed_notation import transcribe
from xsampa_host import render


def generate(root, old=None):
    root.mkdir(parents=True, exist_ok=False)
    for name, direction in (("compact","up"),("extended","down")):
        label = name+"-"+direction
        opts = route(name)
        opts["default"] += ["--trill-contrast","--trill-curve"]
        ipa = score(direction=="up")
        baseline = (old or root)/(label+"-curve")
        if old is None:
            run(ipa,baseline,strict=True,mix=True,**opts)
        edited = json.loads(ipa)
        point = edited["tracks"][0]["clips"][0]["vocalPerformances"][0]["pitchCurves"][1]["points"][0]
        prior = point["value"]
        point["value"] = -prior
        full = json.dumps(edited,ensure_ascii=False).encode()
        (root/(label+"-edited.ostf")).write_bytes(full)
        run(full,root/(label+"-full"),strict=True,mix=True,**opts)
        converted,issues = transcribe(json.loads(ipa),["unit.sa","unit.su"],"ipa","xsampa")
        assert not issues
        for alphabet,raw in (("ipa",ipa),("xsampa",json.dumps(converted,ensure_ascii=False).encode())):
            key = label+"-"+alphabet
            edit = dict(version=1,sourceSha256=sha256(raw).hexdigest(),clipId="clip.lead",
                        voiceId="voice.lead",noteId="lead.u",curveId="arrive",at=1320,
                        expectedCents=prior,cents=-prior)
            (root/(key+".json")).write_text(json.dumps(edit,indent=2),encoding="utf8")
            reports,audit = render(raw,root/key,reuse=baseline,pitch_edit=edit,**opts)
            assert [r["mode"] for r in reports] == ["partial","reused"]
            assert reports[0]["replacedFrames"] == [71664,92280]
            print(key,[(r["mode"],r.get("resumedAt"),r.get("replacedFrames"),r.get("verifiedOverlapFrames"))
                       for r in reports],flush=True)


def verify(root, old=None):
    from xsampa_host import render_score_region
    from unittest.mock import patch
    for name,direction in (("compact","up"),("extended","down")):
        label = name+"-"+direction
        opts = route(name)
        opts["default"] += ["--trill-contrast","--trill-curve"]
        baseline = (old or root)/(label+"-curve")
        full = root/(label+"-full")
        start,end = 74100,81000
        job,pcm,_ = previous(full,0)
        origin = job["pcm"]["startFrame"]
        prior = previous(baseline,0)[1]
        assert prior[:2*(73200-origin)] == pcm[:2*(73200-origin)]
        assert prior[2*(start-origin):2*(76800-origin)] != pcm[2*(start-origin):2*(76800-origin)]
        assert previous(baseline,1)[1] == previous(full,1)[1]
        with wave.open(str(full/"mix.wav")) as f:
            f.setpos(start-origin)
            expected_mix = f.readframes(end-start)
        ipa = score(direction=="up")
        xs,issues = transcribe(json.loads(ipa),["unit.sa","unit.su"],"ipa","xsampa")
        assert not issues
        for alphabet,raw in (("ipa",ipa),("xsampa",json.dumps(xs,ensure_ascii=False).encode())):
            key = label+"-"+alphabet
            for i in (0,1):
                assert previous(root/key,i) == previous(full,i)
            assert (root/key/"mix.wav").read_bytes() == (full/"mix.wav").read_bytes()
            edit = json.loads((root/(key+".json")).read_bytes())
            _,review = render(raw,None,inspect_only=True,review=True,pitch_edit=edit,**opts)
            args = dict(start=start,end=end,event_plan=True,reviewed_sha256=review["reviewSha256"],**opts)
            region,audit = render_score_region(raw,pitch_edit=edit,**args)
            assert region["mix"] == expected_mix
            for i,voice in enumerate(("voice.lead","voice.lower")):
                req,audio,_ = previous(full,i)
                left = 2*(start-req["pcm"]["startFrame"])
                assert region["stems"][voice]["audio"] == audio[left:left+13800].ljust(13800,b"\0")
            trill,vowel = region["stems"]["voice.lead"]["events"]
            assert trill["alphabet"]==alphabet and trill["scorePitchSegments"]==[]
            assert trill["frameCount"]==2700 and vowel["offsetFrames"]==2700
            assert vowel["scorePitchSegments"][0]["firstCents"] == edit["cents"]
            assert audit["pitchEdit"]["firstPhoneFrame"]==73200
            assert audit["pitchEdit"]["pointFrame"]==76800
            with patch("reuse.render",side_effect=AssertionError("render before review")):
                for changed,code in ((dict(edit,cents=0),"stale render review"),
                                     (dict(edit,sourceSha256="0"*64),"stale pitch source"),
                                     (dict(edit,at=1321),"missing or stale authored pitch point")):
                    try:
                        render_score_region(raw,pitch_edit=changed,**args)
                    except ValueError as exc:
                        assert code in str(exc),exc
                    else:
                        raise AssertionError(code)
            print(key,"partial, full, reviewed region, three refusals PASS",flush=True)


def compare(root):
    from check_trill import matched
    for label in ("compact-up","extended-down"):
        keys = [label+"-curve",label+"-ipa"]
        matched(root,keys)
        with wave.open(str(root/(label+"-ab.wav")),"wb") as out:
            out.setparams((1,2,48000,0,"NONE","NONE"))
            for key in keys:
                if out.tell():
                    out.writeframes(bytes(24000))
                with wave.open(str(root/(key+".wav"))) as f:
                    out.writeframes(f.readframes(f.getnframes()))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    generate(root)
    verify(root)
    compare(root)
