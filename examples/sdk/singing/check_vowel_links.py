"""Adjacent lyric vowels with explicit, track-scoped host transitions."""
import json
from pathlib import Path
import sys
import subprocess
from tempfile import TemporaryDirectory
import wave

from check_air import write_audio
from check_legato import pitch, rms
from ostf_sdk._singing import _plan, _render, _render_frames
from preview import midi
from refresh import PreviewSession

HERE = Path(__file__).resolve().parent
SOURCE = (HERE/"voices.ostf").read_bytes()
LINKS = [("lead","lead0","lead1",100), ("lead","lead6","lead7",60)]


def plan(links, tracks=("lead",), source=SOURCE):
    return dict(_plan(source, tracks, vowel_links=links), independentAttacks=True)


def check(directory=None):
    original = plan([])
    linked = plan(LINKS)
    assert [r["note"] for r in linked["events"] if r.get("joinPrevious")] == ["lead1","lead7"]
    score = json.loads(SOURCE)
    assert midi(score, original, ["lead"]) == midi(score, linked, ["lead"])
    assert midi(score, linked, ["lead"]).count(b"\xff\x05") == 8
    assert plan(LINKS, ("lead","upper"))["events"][8:] == plan([], ("upper",))["events"]
    for singer in ["warm","bright"]:
        cast = {"lead":singer}
        separate, joined = (_render(p,cast) for p in [original,linked])
        assert separate[:13800] == joined[:13800] and separate[30000:104280] == joined[30000:104280]
        for t in (15000,105000):
            left, right = t-96, t+96
            a,b = rms(separate[left:right]),rms(joined[left:right])
            print(singer, t, round(a),round(b))
            assert b > 3*a
            assert _render_frames(linked,cast,t-200,900) == joined[t-200:t+700]
        pitches = [pitch(joined,i) for i in (13500,14400,15000,15600,16500)]
        print(singer,[round(p,2) for p in pitches])
        assert all(abs(a-b)<.1 for a,b in zip(pitches,(62,62.47,63.5,64.53,65)))
        if directory:
            directory.mkdir(parents=True,exist_ok=True)
            write_audio(directory/(singer+"-separate.wav"),separate)
            write_audio(directory/(singer+"-linked.wav"),joined)
    session = PreviewSession()
    cast = {"lead":"warm","upper":"bright"}
    def render(links):
        result, report = session.render(SOURCE,cast,vowel_links=links)
        assert result == _render(plan(links,list(cast)),cast)
        return report
    render([])
    report = render(LINKS)
    assert report["windows"] == [dict(startFrame=t,frameCount=30000) for t in (0,90000)]
    assert [(v["startFrame"],v["frameCount"]) for v in report["vowelLinks"]] == [(13800,2400),(104280,1440)]
    shorter = [("lead","lead0","lead1",20), LINKS[1]]
    assert render(shorter)["windows"] == [dict(startFrame=0,frameCount=30000)]
    for invalid in [LINKS*2, [("lead","lead1","lead2",40)], [("upper","lead0","lead1",40)],
                    [("lead","lead0","lead7",40)], [("lead","lead0","lead1",float("nan"))],
                    [("lead","lead0","lead1",121)], [("lead","lead0","lead1",4)]]:
        try:
            session.render(SOURCE,cast,vowel_links=invalid)
        except ValueError:
            continue
        raise AssertionError(invalid)
    assert render(shorter)["windows"] == []
    assert render([])["windows"] == report["windows"]
    for mode in ("rest","unknown","short"):
        doc = json.loads(SOURCE)
        notes = doc["tracks"][0]["clips"][0]["notes"]
        if mode == "short":
            notes[0].update(start=912,duration=48)
            row = plan(LINKS,source=json.dumps(doc).encode())["events"][1]
            assert row["joinHalfFrames"] == 250
            continue
        if mode == "rest":
            notes[0]["duration"] -= 1
        else:
            doc["lyrics"]["units"][1]["phonetics"][0]["symbols"] = ["θ"]
        try:
            plan(LINKS,source=json.dumps(doc).encode())
        except ValueError as error:
            assert "touching vowel" in str(error)
        else:
            raise AssertionError(mode)
    with TemporaryDirectory() as tmp:
        output = Path(tmp)
        args = ["--tracks","lead","--vowel-link","lead","lead0","lead1","100"]
        subprocess.run([sys.executable,"-B",HERE/"preview.py",output/"preview",*args,
                        "--independent-attacks","--frames","14000","2000"],check=True)
        subprocess.run([sys.executable,"-B",HERE/"refresh.py",output/"edit",HERE/"voices.ostf",*args],check=True)
        replay = json.loads((output/"preview/plan.json").read_bytes())
        pcm = _render(replay,{"lead":"warm"})
        if sys.byteorder == "big":
            pcm.byteswap()
        with wave.open(str(output/"edit/000.wav")) as full, wave.open(str(output/"preview/warm.wav")) as window:
            full.setpos(14000)
            assert full.readframes(2000) == window.readframes(2000) == pcm.tobytes()
    print("PASS host controls, MIDI, pitch, two voices, edit ranges, bounds, rejection and CLI replay")


if __name__ == "__main__":
    check(Path(sys.argv[1]) if len(sys.argv)>1 else None)
