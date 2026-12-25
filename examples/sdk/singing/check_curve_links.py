"""Exercise explicit note-local cents at linked vowel boundaries."""
import json
import math
from pathlib import Path
import sys

from check_air import write_audio
from check_early_release import SOURCE, CAST, plan
from check_legato import rms
from ostf_sdk import validate_core_vocal_references
from ostf_sdk._singing import _plan, _render, _render_frames
from preview import midi
from refresh import PreviewSession

LINKS = [(track,track+".a",track+".1",120) for track in CAST]


def source(offset=-100, edge_step=False):
    doc = json.loads(SOURCE)
    for part in doc["tracks"]:
        track = part["id"]
        curves = part["clips"][0]["vocalPerformances"][0]["pitchCurves"]
        if edge_step and track == "lower":
            curves[0]["points"].append(dict(at=960,value=-100))
        curves.append(dict(id="bend."+track,targetNoteId=track+".1",unit="cents",
                           interpolation="linear" if track=="lead" else "step",
                           points=[dict(at=960,value=offset if track=="lead" else -100),
                                   dict(at=1080,value=offset if track=="lead" else -100),
                                   dict(at=1440,value=0)]))
    raw = json.dumps(doc,ensure_ascii=False).encode()
    validate_core_vocal_references(raw,len(raw))
    return raw


def measured(pcm, center, midi_note):
    # Fit the waveform period locally near the expected fundamental.
    period = round(24000/(440*2**((midi_note-69)/12)))
    data = pcm[center-360:center+360]
    def error(k):
        return sum((a-b)**2 for a,b in zip(data,data[k:])) / (len(data)-k)
    lag = min(range(period-6,period+7),key=error)
    a,b,c = [error(k) for k in (lag-1,lag,lag+1)]
    hz = 24000/(lag+.5*(a-c)/(a-2*b+c))
    return 69+12*math.log2(hz/440)

def check(directory=None):
    raw = source()
    linked = plan(raw,LINKS)
    separate = plan(raw,[])
    assert midi(json.loads(raw),linked,list(CAST)) == midi(json.loads(raw),separate,list(CAST))
    joined = _render(linked,CAST)
    assert joined == _render(plan(source(edge_step=True),LINKS),CAST)
    assert joined == _render(json.loads(json.dumps(linked)),CAST)
    for j,(track,singer) in enumerate(CAST.items()):
        solo = _plan(raw,[track],timed_ipa=True,vowel_links=[LINKS[j]])
        pcm = _render(dict(solo,independentAttacks=True),{track:singer})
        key = 70-12*j
        times = [24000,28200,29280,30000,30720,31800,45000]
        pitch = [measured(pcm,t,key) for t in times]
        print(track,[round(x,3) for x in pitch])
        expected = [69.75,69.925,69.975,70,70,70,71] if j==0 else [58]*6+[59]
        assert all(abs(x-y)<.04 for x,y in zip(pitch,expected))
        assert rms(pcm[29904:30096])>5000
    # With just the left curve, F0 must already change before the gate.
    left = _plan(SOURCE,["lead"],timed_ipa=True,vowel_links=LINKS[:1])
    pcm = _render(left,{"lead":"warm"})
    assert abs(measured(pcm,30000,70)-70.5)<.05
    assert measured(pcm,29280,70)>70.08
    # Only the right curve. The previous vowel anticipates it.
    doc = json.loads(raw)
    doc["tracks"][0]["clips"][0]["vocalPerformances"][0]["pitchCurves"].pop(0)
    right = _plan(json.dumps(doc).encode(),["lead"],timed_ipa=True,vowel_links=LINKS[:1])
    assert abs(measured(_render(right,{"lead":"warm"}),30000,70)-69.5)<.05
    session = PreviewSession()
    controls = {"lead":dict(rateHz=5,depthCents=28)}
    for data in [raw,source(0),raw]:
        result,report = session.render(data,CAST,timed_ipa=True,vowel_links=LINKS,vibrato=controls)
        current = dict(plan(data,LINKS),previewVibrato=controls)
        assert result == _render(current,CAST)
        for first in (28400,29600,30000,30800):
            assert _render_frames(current,CAST,first,1080) == result[first:first+1080]
        if not report["layoutReset"]:
            assert report["windows"] == [dict(startFrame=10500,frameCount=40500)]
            assert result[:28560] == previous[:28560]
            assert result[28560:30000] != previous[28560:30000]
            assert result[51000:] == previous[51000:]
        previous = result
    if directory:
        directory.mkdir(exist_ok=True,parents=True)
        (directory/"curves.ostf").write_bytes(raw)
        write_audio(directory/"separate.wav",_render(separate,CAST)[10500:54000])
        write_audio(directory/"linked.wav",joined[10500:54000])
    print("PASS dual and single-sided curves, endpoint step, MIDI, vibrato, windows and edits")


if __name__=="__main__":
    check(Path(sys.argv[1]) if len(sys.argv)>1 else None)
