"""DAW boundary preview across a tempo change with a shorter harmony stem."""
from hashlib import sha256
from pathlib import Path
import json
import sys
import wave
from unittest.mock import patch

from check_language_limits import HOST, example
from timed_notation import transcribe
from xsampa_host import RegionCache, render_score_region, render
from reuse import previous_by_voice
from negotiate import run


def encode(doc):
    return json.dumps(doc,ensure_ascii=False).encode()


def inputs():
    doc = json.loads((HOST/"mixed.ostf").read_bytes())
    doc["timeline"]["tempoChanges"].append(dict(at=2784,bpm=120))
    lyrics = doc["lyrics"]
    lyrics["alignments"] = lyrics["alignments"][:5]
    lyrics["units"] = lyrics["units"][:3]
    lyrics["phrases"][0]["text"] = "す ah sí"
    for i,t in enumerate(doc["tracks"]):
        clip = t["clips"][0]
        clip["notes"] = clip["notes"][:3-i]
        events = clip["vocalPerformances"][0]["phonemeEvents"]
        del events[2 if i else 5:]
    mixed,issues = transcribe(doc,["unit.sa","u.1"],"ipa","xsampa")
    assert not issues
    return encode(doc),encode(mixed)


def request(source, target=103500):
    return dict(sourceSha256=sha256(source).hexdigest(),rateHz=48000,moves=[
        dict(voiceId="voice.lead",left="a.lead.1",right="s.lead.2",fromFrame=102000,toFrame=target)])


def setup(root):
    root.mkdir(parents=True,exist_ok=False)
    ipa,raw = inputs()
    (root/"mixed.ostf").write_bytes(raw)
    (root/"move.json").write_bytes(encode(request(raw)))
    opts = example()
    run(ipa,root/"original",strict=True,mix=True,voice_ends=True,**opts)
    doc = json.loads(ipa)
    events = doc["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
    events[2]["duration"] += 36
    events[3]["start"] += 36
    events[3]["duration"] -= 36
    run(encode(doc),root/"fresh",strict=True,mix=True,voice_ends=True,**opts)
    events[4]["symbol"]="e"
    doc["lyrics"]["units"][2]["phonetics"].append(dict(alphabet="ipa",language="es",symbols=["s","e"]))
    opts["language_policies"]["voice.lead"]["ipaByLanguage"]["es"].append("e")
    run(encode(doc),root/"vowel",strict=True,mix=True,voice_ends=True,**opts)


def verify(root):
    ipa,raw = inputs()
    cache = RegionCache(root/"original")
    opts = example()
    args = dict(start=100000,end=114000,cache=cache,voice_ends=True,event_plan=True,**opts)
    exact = request(raw)
    _,review = render(raw,None,frame_moves=exact,inspect_only=True,review=True,
                      pitch_plan=True,voice_ends=True,**opts)
    digest = review["reviewSha256"]
    region,audit = render_score_region(raw,frame_moves=exact,reviewed_sha256=digest,**args)
    lead,lower = "voice.lead","voice.lower"
    assert audit["regionReuse"][lead]["mode"] == "partial"
    assert audit["regionReuse"][lower]["mode"] == "reused"
    assert audit["frameEdits"]["moves"][0]["toTick"] == 2796
    events = region["stems"][lead]["events"]
    assert [(e["language"],e["alphabet"],e["offsetFrames"],e["frameCount"]) for e in events] == [
        ("en","xsampa",0,3500),("es","ipa",3500,2100),("es","ipa",5600,8400)]
    assert region["stems"][lower]["paddingFrames"] == 7920
    assert region["stems"][lower]["audio"][6080*2:] == bytes(7920*2)
    prior = cache._read()
    for v,(job,pcm,states) in previous_by_voice(root/"fresh").items():
        current,body,points = prior[v]
        assert body == pcm and points == states
        normalized = json.loads(json.dumps(current))
        assert all(job[k]==normalized[k] for k in job if k not in ("sourceSha256","requestId"))
        assert region["stems"][v]["audio"] == pcm[79000*2:93000*2].ljust(28000,b"\0")
    with wave.open(str(root/"fresh"/"mix.wav")) as f:
        f.setpos(79000)
        assert f.readframes(14000)==region["mix"]
    ticks = dict(version=1,sourceSha256=exact["sourceSha256"],moves=[
        dict(voiceId=lead,left="a.lead.1",right="s.lead.2",fromTick=2760,toTick=2796)])
    rounded = dict(frame_moves=request(raw,103501),tolerance_frames=1)
    for params in (dict(boundaries=ticks),rounded):
        same,info = render_score_region(raw,**params,**args)
        assert same==region and info["reviewSha256"]!=digest
        assert all(row["mode"]=="reused" for row in info["regionReuse"].values())
    assert info["frameEdits"]["moves"][0]["errorFrames"]==-1
    with patch("reuse.render",side_effect=AssertionError("unreviewed synthesis")):
        for params,message in [
            (dict(frame_moves=request(raw,103501)), "outside frame tolerance"),
            (dict(frame_moves=request(ipa)), "stale frame boundary source"),
            (dict(frame_moves=exact,boundaries=ticks),"choose frame or tick"),
            (dict(tolerance_frames=1),"tolerance requires"),
            (dict(**rounded,reviewed_sha256=digest),"stale render review"),
            (dict(boundaries=ticks,reviewed_sha256=digest),"stale render review")]:
            try:
                render_score_region(raw,**params,**args)
            except ValueError as exc:
                assert message in str(exc),exc
            else:
                raise AssertionError(message)
    assert cache._read()==prior
    # The host explicitly changes one timed vowel. Keep the original lyric candidate alongside the new alternative.
    changed = json.loads(raw)
    changed["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"][4]["symbol"]="e"
    changed["lyrics"]["units"][2]["phonetics"].append(dict(alphabet="ipa",language="es",symbols=["s","e"]))
    updated = encode(changed)
    from negotiate import SingerLanguageError
    try:
        render_score_region(updated,frame_moves=request(updated),**args)
    except SingerLanguageError as exc:
        assert any(row["eventId"]=="a.lead.2" and row["language"]=="es" for row in exc.issues)
    else:
        raise AssertionError("unsupported Spanish vowel accepted")
    assert cache._read()==prior
    args["language_policies"][lead]["ipaByLanguage"]["es"].append("e")
    changed_region,report = render_score_region(updated,frame_moves=request(updated),**args)
    assert report["regionReuse"][lead]["mode"]=="partial"
    assert report["regionReuse"][lower]["mode"]=="reused"
    assert changed_region["stems"][lead]["events"][-1]["requestedIPA"]=="e"
    assert changed_region["mix"]!=region["mix"]
    for v,(_,pcm,states) in previous_by_voice(root/"vowel").items():
        assert cache._read()[v][1:] == (pcm,states)
    print("PASS explicit Spanish vowel after language refusal and fresh comparison")
    print("PASS mixed notation, partial lead, padded harmony, tick and frame reuse, six refusals")


if __name__=="__main__":
    root=Path(sys.argv[1])
    setup(root)
    verify(root)
