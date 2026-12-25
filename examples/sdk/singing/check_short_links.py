"""Measure short vowel nuclei between two host glides on a timed score."""
import json
import math
from pathlib import Path
import sys

from check_air import write_audio
from check_early_release import SOURCE, CAST
from ostf_sdk import validate_core_vocal_references
from ostf_sdk._singing import _plan, _render, _render_frames
from preview import midi
from refresh import PreviewSession

LINKS = [(t,t+"."+str(i),t+"."+str(i+1),100) for t in CAST for i in (2,3)]


def source(ticks=30, low=48, cents=-50):
    doc = json.loads(SOURCE)
    for part in doc["tracks"]:
        track = part["id"]
        clip = part["clips"][0]
        perf = clip["vocalPerformances"][0]
        # 60 BPM and 960 PPQ. The final two vowels share the same note boundaries
        # across voices, with different pitches and different curve shapes.
        notes = clip["notes"]
        notes[3]["duration"] = ticks
        notes[3]["pitch"] = low if track=="lower" else 72
        notes[4]["start"] = 2880+ticks
        events = perf["phonemeEvents"]
        events[-2]["duration"] = ticks
        events[-1]["start"] = 2880+ticks
        points = [dict(at=2880,value=cents)]
        if track=="lead":
            points.append(dict(at=2880+ticks,value=-cents))
        perf["pitchCurves"].append(dict(id="short."+track,targetNoteId=track+".3",
            interpolation="step" if track=="lower" else "linear",unit="cents",points=points))
    raw = json.dumps(doc,ensure_ascii=False).encode()
    validate_core_vocal_references(raw,len(raw))
    return raw


def nucleus(plan, track):
    rows = [r for r in plan["events"] if r["track"] == track]
    return rows[3]["start"]+rows[3]["joinHalfFrames"], rows[3]["end"]-rows[4]["joinHalfFrames"]


def period_error(pcm, center, pitch):
    # Compare cycles in the same central 15 ms of the vowel before and after.
    data = pcm[center-180:center+180]
    period = 24000/(440*2**((pitch-69)/12))
    def diff(k):
        return sum((a-b)**2 for a,b in zip(data,data[k:]))/(len(data)-k)
    lag = min(range(round(period)-20, round(period)+21), key=diff)
    a,b,c = [diff(i) for i in (lag-1,lag,lag+1)]
    return 1200*math.log2(period/(lag+.5*(a-c)/(a-2*b+c)))

def chain():
    doc = json.loads(source(24))
    part = doc["tracks"][1]
    clip = part["clips"][0]
    # Three adjacent short vowels between two long notes.
    perf = clip["vocalPerformances"][0]
    for note, event, start, duration in zip(clip["notes"],perf["phonemeEvents"],
                                            [0,960,984,1008,1032],[960,24,24,24,960],strict=True):
        note.update(start=start,duration=duration,pitch=45)
        event.update(start=start,duration=duration)
    perf["pitchCurves"][-1]["points"][0]["at"] = 1008
    raw = json.dumps(doc,ensure_ascii=False).encode()
    validate_core_vocal_references(raw,len(raw))
    return raw


def check(directory=None):
    raw = source(24)
    p = _plan(raw,list(CAST),timed_ipa=True,vowel_links=LINKS)
    assert p == _plan(raw,list(CAST),timed_ipa=True,vowel_links=list(reversed(LINKS)))
    assert nucleus(p,"lower") == (78120,78480) and nucleus(p,"lead") == (78200,78400)
    assert [e["note"] for e in p["events"] if e.get("vowelCenterLimited")] == ["lower.3","lower.4"]
    assert midi(json.loads(raw),p,list(CAST)) == midi(json.loads(raw),_plan(raw,list(CAST),timed_ipa=True),list(CAST))
    for ticks, width in [(24,360),(30,510),(36,567),(48,567),(60,567),(96,800)]:
        candidate = _plan(source(ticks),["lower"],timed_ipa=True,vowel_links=LINKS[2:])
        a,b = nucleus(candidate,"lower")
        assert b-a == width
    # A short explicit link is preserved even if its neighbor is much longer.
    for edge in (0,1):
        asym = LINKS[2:]
        asym[edge] = (*asym[edge][:3],5)
        short = _plan(raw,["lower"],timed_ipa=True,vowel_links=asym)
        assert [e["joinHalfFrames"] for e in short["events"] if e.get("joinPrevious")] == (
            [60,120] if edge==0 else [120,60])
    ids = ["lower.a","lower.1","lower.2","lower.3","lower.4"]
    adjacent = [("lower",a,b,100) for a,b in zip(ids,ids[1:])]
    sequence = _plan(chain(),["lower"],timed_ipa=True,vowel_links=adjacent)
    assert [e["joinHalfFrames"] for e in sequence["events"][1:]] == [120]*4
    assert sequence == _plan(chain(),["lower"],timed_ipa=True,vowel_links=adjacent[::-1])
    for singer in ("warm","bright"):
        cast = {"lower":singer}
        solo = dict(_plan(raw,["lower"],timed_ipa=True,vowel_links=LINKS[2:]),independentAttacks=True)
        pcm = _render(solo,cast)
        # Reconstruct the old one-third cap on this 600-frame middle note.
        control = json.loads(json.dumps(solo))
        for row in control["events"][3:]:
            row["joinHalfFrames"] = 200
            row.pop("vowelCenterLimited")
        before = _render(control,cast)
        prior = period_error(before,78300,47.5)
        error = period_error(pcm,78300,47.5)
        print(singer, "cents",round(prior,3),round(error,3))
        assert abs(error)<.25 and abs(error)<abs(prior)
        assert pcm[:77800] == before[:77800]
        for first in [77800,78100,78400,78600]:
            assert _render_frames(solo,cast,first,560)==pcm[first:first+560]
        chain_pcm = _render(sequence,cast)
        assert _render_frames(sequence,cast,30123,2000) == chain_pcm[30123:32123]
        if directory:
            directory.mkdir(parents=True,exist_ok=True)
            write_audio(directory/(singer+"-before.wav"),before[51000:102600])
            write_audio(directory/(singer+".wav"),pcm[51000:102600])
    session = PreviewSession()
    motion = {"lower":dict(rateHz=5,depthCents=28)}
    for data in [raw,source(24,low=72),raw]:
        result, report = session.render(data,CAST,timed_ipa=True,vowel_links=LINKS,vibrato=motion)
        full = dict(_plan(data,list(CAST),timed_ipa=True,vowel_links=LINKS),
                    independentAttacks=True,previewVibrato=motion)
        assert result == _render(full,CAST)
        assert sum(r["vowelCenterLimited"] for r in report["vowelLinks"]) == (2 if data==raw else 0)
        if not report["layoutReset"]:
            assert report["windows"] == [dict(startFrame=54000,frameCount=48600)]
    if directory:
        (directory/"short.ostf").write_bytes(raw)
        (directory/"chain.ostf").write_bytes(chain())
    print("PASS short vowels, 6 lengths, asymmetric links, 4 joins, pitch edit, MIDI and slices")


if __name__ == "__main__":
    check(Path(sys.argv[1]) if len(sys.argv)>1 else None)
