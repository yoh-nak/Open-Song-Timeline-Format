"""Offline region tests for an external formant bank and unequal release tails."""
from copy import deepcopy
import json
from pathlib import Path
import sys
import struct
import wave
from unittest.mock import patch

from check_formant_bank import HOST, selection
from check_duet import EXTENDED, ROUTES, SOURCE, POLICY, HOLDS
from negotiate import run, SingerBindingError
from reuse import previous_by_voice
import render_region as host


def verify(folder, routes, **options):
    voices = previous_by_voice(folder)
    job = voices["voice.lead"][0]
    pin = job["sourceSha256"]
    origin = job["pcm"]["startFrame"]
    ends = {v: origin+len(pcm)//2 for v, (_, pcm, _) in voices.items()}
    first, last = sorted(ends.values())
    assert first < last
    print(folder.name, ends, flush=True)
    def region(a,b,**extra):
        return host.render_region(folder,pin,routes,a,b,**{**options,**extra})
    with patch.object(host,"exchange",side_effect=AssertionError):
        for args, extra in [((first-1,first+1),{}), ((last-1,last+1),dict(pad_ended=True)),
                            ((first,last),dict(pad_ended=1))]:
            try:
                region(*args,**extra)
            except ValueError:
                pass
            else:
                raise AssertionError("invalid extent or policy accepted")
        if "singer_bindings" in options:
            wrong = deepcopy(options["singer_bindings"])
            wrong["voice.lead"]["voicebank"]["sha256"] = "0"*64
            try:
                region(first,last,pad_ended=True,singer_bindings=wrong)
            except SingerBindingError as exc:
                assert exc.report["component"]=="voicebank"
            else:
                raise AssertionError("wrong bank accepted")
        else:
            try:
                region(first-1,first,allow_full=False)
            except ValueError as exc:
                assert "checkpoints" in str(exc)
            else:
                raise AssertionError("unnegotiated full render")
    for a,b in ((first-500,first+120),(first,last)):
        with patch.object(host,"exchange",wraps=host.exchange) as calls:
            result=region(a,b,pad_ended=True)
        rendered=[c.args[1]["voice"]["id"] for c in calls.call_args_list
                  if c.args[1]["operation"]=="render"]
        assert result["pcm"]==dict(job["pcm"],startFrame=a,frameCount=b-a)
        for v,(_,pcm,_) in voices.items():
            stem=result["stems"][v]
            raw=pcm[2*(a-origin):2*(b-origin)]
            assert stem["audio"]==raw.ljust(2*(b-a),b"\0")
            assert stem["paddingFrames"]==b-a-len(raw)//2
            assert (v in rendered)==(a<ends[v])==(stem["requestId"] is not None)
            if not raw:
                assert stem["renderStartFrame"] is None
        assert any(any(stem["audio"]) for stem in result["stems"].values())
        # Keep the original two-voice gain even after one singer stops.
        tracks=[struct.iter_unpack("<h",s["audio"]) for s in result["stems"].values()]
        mixed=b"".join(struct.pack("<h",(x[0]+y[0])//2) for x,y in zip(*tracks,strict=True))
        with wave.open(str(folder/"mix.wav"),"rb") as wav:
            wav.setpos(a-origin)
            assert mixed==wav.readframes(b-a)
        print(a,b,rendered,"mix PASS",flush=True)


def check(root):
    root.mkdir(parents=True)
    score=json.loads((HOST/"mixed.ostf").read_bytes())
    clip=score["tracks"][0]["clips"][0]
    clip["notes"][-1]["duration"]=720
    clip["vocalPerformances"][0]["phonemeEvents"][-1]["duration"]=720
    opts=selection()
    run(json.dumps(score).encode(),root/"bank",**opts,voice_ends=True,strict=True,mix=True)
    verify(root/"bank",{"voice.lead":opts["default"],**opts["routes"]},
           singer_bindings=opts["singer_bindings"])
    run(SOURCE,root/"duet",EXTENDED,routes=ROUTES,strict=True,ipa_choices=POLICY,holds=HOLDS,mix=True)
    verify(root/"duet",{"voice.lead":EXTENDED,**ROUTES},allow_full=True)


if __name__=="__main__":
    check(Path(sys.argv[1]).resolve())
