"""Repeated previews, singer replacement and failure recovery on one 48 kHz score."""
from hashlib import sha256
import json
from pathlib import Path
import sys
from unittest.mock import patch
import wave

from check_trill_curve import score, route, run
from xsampa_host import RegionCache, render_score_region
import negotiate


def bank(name):
    opts = route(name)
    opts["default"] += ["--trill-contrast","--trill-curve"]
    return opts


def preview(cache, name, cents, start=74100, end=81000, review=None):
    raw = score(True)
    edit = dict(version=1,sourceSha256=sha256(raw).hexdigest(),clipId="clip.lead",
                voiceId="voice.lead",noteId="lead.u",curveId="arrive",at=1320,
                expectedCents=-100,cents=cents)
    calls = []
    exchange = negotiate.exchange
    def count(command,message):
        if message.get("operation") != "capabilities":
            calls.append(message["voice"]["id"])
        return exchange(command,message)
    with patch.object(negotiate,"exchange",count):
        region,audit = render_score_region(raw,**bank(name),pitch_edit=edit,cache=cache,
            event_plan=True,start=start,end=end,reviewed_sha256=review)
    modes = audit["regionReuse"]
    assert modes["voice.lower"]["mode"] in ("full","reused")
    mode = modes["voice.lead"]["mode"]
    assert calls == [voice for voice in ("voice.lead","voice.lower") if modes[voice]["mode"]!="reused"]
    print(name,cents,start,mode,calls,flush=True)
    return region,audit


def reference(root,name,cents):
    # Independently edit the OSTF itself, without the preview edit or any reuse.
    doc = json.loads(score(True))
    doc["tracks"][0]["clips"][0]["vocalPerformances"][0]["pitchCurves"][1]["points"][0]["value"] = cents
    raw = json.dumps(doc,ensure_ascii=False).encode()
    folder = root/f"{name}-{cents}"
    run(raw,folder,strict=True,mix=True,**bank(name))
    return folder


def compare(region,folder,cache):
    from reuse import previous_by_voice
    prior = previous_by_voice(folder)
    cached = cache._read()
    assert cached.keys() == prior.keys()
    for voice,(job,audio,points) in cached.items():
        # Tuple-valued alignment IDs serialize as arrays in the offline protocol.
        assert (json.loads(json.dumps(job)),audio,points) == prior[voice]
    shape = region["pcm"]
    start = shape["startFrame"]-prior["voice.lead"][0]["pcm"]["startFrame"]
    for key,data in (("mix",region["mix"]),("0",region["stems"]["voice.lead"]["audio"]),
                     ("1",region["stems"]["voice.lower"]["audio"])):
        with wave.open(str(folder/(key+".wav"))) as f:
            f.setpos(start)
            assert f.readframes(shape["frameCount"]) == data


def verify(root):
    cold = RegionCache()
    new,info = preview(cold,"compact",100)
    assert [row["mode"] for row in info["regionReuse"].values()] == ["full","full"]
    compare(new,root/"compact-100",cold)
    cache = RegionCache(root/"original")
    first,a = preview(cache,"compact",100)
    assert a["regionReuse"]["voice.lead"]["mode"]=="partial"
    assert first == new and a["reviewSha256"] == info["reviewSha256"]
    assert a["regionReuse"]["voice.lower"]["mode"] == "reused"
    compare(first,root/"compact-100",cache)
    second,b = preview(cache,"compact",40)
    assert b["regionReuse"]["voice.lead"]["mode"]=="partial"
    assert b["regionReuse"]["voice.lower"]["mode"] == "reused"
    assert first["mix"] != second["mix"]
    compare(second,root/"compact-40",cache)
    review = b["reviewSha256"]
    with patch("reuse.render",side_effect=AssertionError("unreviewed render")):
        for name,cents in (("compact",100),("extended",40)):
            try:
                preview(cache,name,cents,review=review)
            except ValueError as exc:
                assert "stale render review" in str(exc),exc
            else:
                raise AssertionError("stale review accepted")
    with patch.object(negotiate,"_mix_pcm",side_effect=ValueError("mix failure")):
        try:
            preview(cache,"extended",40)
        except ValueError as exc:
            assert str(exc)=="mix failure"
        else:
            raise AssertionError("missing simulated failure")
    moved,m = preview(cache,"compact",40,73500,85000,review)
    assert m["regionReuse"]["voice.lead"]["mode"]=="reused"
    assert m["regionReuse"]["voice.lower"]["mode"]=="reused"
    compare(moved,root/"compact-40",cache)
    changed,c = preview(cache,"extended",40)
    assert c["regionReuse"]["voice.lead"]["mode"]=="full"
    assert c["regionReuse"]["voice.lower"]["mode"]=="reused"
    assert changed["mix"] != second["mix"]
    compare(changed,root/"extended-40",cache)
    cache._entries["voice.lead"][0][0]["requestId"] = "damaged"
    try:
        preview(cache,"extended",40)
    except ValueError as exc:
        assert "stale region cache" in str(exc)
    else:
        raise AssertionError("damaged entry reused")
    print("PASS two edits, seek, switch, two stale reviews, rollback and damaged entry")


if __name__=="__main__":
    root=Path(sys.argv[1])
    root.mkdir(parents=True,exist_ok=False)
    run(score(True),root/"original",strict=True,mix=True,**bank("compact"))
    for name,cents in (("compact",100),("compact",40),("extended",40)):
        reference(root,name,cents)
    verify(root)
