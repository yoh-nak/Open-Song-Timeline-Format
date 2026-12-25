"""Compare score gates, early vowel releases and voiced boundaries at two rates."""
from array import array
from hashlib import sha256
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import wave

from check_air import write_audio
from check_legato import rms
from import_smf import convert
from preview import midi
from refresh import PreviewSession
from ostf_sdk import validate_core_vocal_references
from ostf_sdk._singing import _plan, _render, _render_frames

OFFLINE = Path(__file__).resolve().parent.parent/"offline-singing"
sys.path.insert(0,str(OFFLINE))
from mixed_entries import FULL
from negotiate import run

SOURCE = (OFFLINE/"mixed.ostf").read_bytes()
CAST = {"lead":"warm","lower":"bright"}
LINKS = [("lead","lead.2","lead.3",80),("lead","lead.3","lead.4",80)]


def edit(index, duration):
    doc = json.loads(SOURCE)
    doc["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"][index]["duration"] = duration
    raw = json.dumps(doc,ensure_ascii=False).encode()
    validate_core_vocal_references(raw,len(raw))
    return raw


def plan(raw, links=LINKS):
    return dict(_plan(raw,list(CAST),timed_ipa=True,vowel_links=links),independentAttacks=True)


def check(directory):
    directory.mkdir(parents=True, exist_ok=True)
    linked = plan(SOURCE)
    rows = linked["events"]
    assert len(rows) == 10
    assert rows[1]["end"] == rows[2]["start"] == 51000
    assert rows[1]["noteEndFrame"] == rows[2]["vowelFrame"] == rows[6]["end"] == 54000
    assert rows[2]["phones"] == ["s","i"] and rows[7]["phones"] == ["i"]
    assert [r["phones"] for r in rows[3:5]] == [["y"],["ɛ"]]
    assert [r["note"] for r in rows if r.get("joinPrevious")] == ["lead.3","lead.4"]
    original = midi(json.loads(SOURCE),linked,list(CAST))
    reopened = json.loads(convert(original)[0])
    for track in reopened["tracks"]:
        clip, = track["clips"]
        assert [(clip["start"]+n["start"], n["duration"]) for n in clip["notes"]] == [
            (960*i,960) for i in range(1,6)]
    (directory/"notes.mid").write_bytes(original)

    with TemporaryDirectory() as tmp:
        output = Path(tmp)/"extended"
        run(SOURCE,output,FULL,strict=True,mix=True)
        meta = json.loads((output/"mix.json").read_bytes())
        assert meta["sourceSha256"] == sha256(SOURCE).hexdigest()
        assert meta["pcm"]["startFrame"] == 21000 and meta["bodyFrameCount"] == 231000
        for index,track in enumerate(CAST):
            request = json.loads((output/f"{index}.request.json").read_bytes())
            assert not request["unsupported"] and request["voice"]["trackId"] == track
            expected = []
            for row in rows:
                if row["track"] == track:
                    bounds = [row["start"],row["end"]]
                    if len(row["phones"]) == 2:
                        bounds.insert(1,row["vowelFrame"])
                    expected.extend((key,sym,2*a,2*b) for key,sym,a,b in
                                    zip(row["phonemeIds"],row["phones"],bounds[:-1],bounds[1:],strict=True))
            assert expected == [(p["id"],p["symbol"],p["startFrame"],p["endFrame"])
                                for p in request["phonemes"]]
        with wave.open(str(output/"mix.wav")) as f:
            assert f.getframerate()==48000 and f.getnframes()==meta["pcm"]["frameCount"]
            data = array("h")
            data.frombytes(f.readframes(meta["bodyFrameCount"]))
            if sys.byteorder=="big":
                data.byteswap()
            assert len(data)==231000 and any(data)
            gain = 3000/rms(data)
            scaled = array("h",(round(x*gain) for x in data))
            if sys.byteorder=="big":
                scaled.byteswap()
            with wave.open(str(directory/"extended48.wav"),"wb") as out:
                out.setparams((1,2,48000,len(scaled),"NONE","NONE"))
                out.writeframes(scaled.tobytes())

    for name,links in [("separate",[]),("linked",LINKS)]:
        pcm = _render(plan(SOURCE,links), CAST)
        assert not any(pcm[:10500]) and not any(pcm[126000:])
        write_audio(directory/(name+"24.wav"), pcm[10500:126000])
        lead = _render(dict(_plan(SOURCE,["lead"],timed_ipa=True,vowel_links=links),
                            independentAttacks=True),{"lead":"warm"})
        levels = [round(rms(lead[t-96:t+96])) for t in (78000,102000)]
        print(name,levels)
        assert min(levels)>8000 if links else max(levels)<3000
    for start in (50750,52500,53750,77750,101750):
        assert _render_frames(linked,CAST,start,1200) == pcm[start:start+1200]

    # A gap in the phoneme lane is a breath boundary even with adjacent MIDI gates.
    session = PreviewSession()
    dynamics = {"lead":dict(attackDb=4,releaseDb=6)}
    breath = {"lead":dict(amount=.5,durationMs=90)}
    for raw in (SOURCE,edit(2,720),SOURCE):
        result, report = session.render(raw,CAST,timed_ipa=True,vowel_links=LINKS,
                                        dynamics=dynamics,breath=breath)
        candidate = plan(raw)
        assert result == _render(dict(candidate,previewDynamics=dynamics,previewBreath=breath),CAST)
        assert midi(json.loads(raw),candidate,list(CAST)) == original
        if raw != SOURCE:
            solo = _render(_plan(raw,["lead"],timed_ipa=True),{"lead":"warm"})
            assert not any(solo[48000:51000])
            assert report["timedIpa"][1]["noteEndFrame"] == 54000
            assert report["timedIpa"][1]["endFrame"] == 48000
            (directory/"gap.ostf").write_bytes(raw)
    for raw,links in [(edit(2,850),[]),(edit(4,900),LINKS),(edit(6,970),[]),
                      (SOURCE,[("lead","lead.1","lead.2",80)])]:
        try:
            plan(raw,links)
        except ValueError:
            continue
        raise AssertionError("invalid timing or join accepted")
    print("PASS mixed IPA, 12 events, 10 MIDI gates, 5 slices, gap, edits and 48 kHz extended")


if __name__ == "__main__":
    if len(sys.argv)>1:
        check(Path(sys.argv[1]))
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
