"""Offline worker integration with absolute PCM timing and explicit breaths."""
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import struct
import subprocess
import sys

HERE = Path(__file__).resolve().parent


def check(folder, singer):
    score = json.loads((HERE.parent/"duet.ostf").read_bytes())
    perf = score["tracks"][0]["clips"][0]["vocalPerformances"][0]
    def render(events, *args, voice="voice.lead", error=None):
        path = folder/"test.ostf"
        output = folder/"test.ostfpcm"
        if events is not None:
            perf["breathEvents"] = events
        path.write_bytes(json.dumps(score,ensure_ascii=False).encode())
        job = subprocess.run([sys.executable,"-I","-B","-X","utf8",HERE/"render_voice.py",
            "--score",path,"--voice="+voice,"--singer="+singer,"--output",output,*args],
            capture_output=True,timeout=90)
        if error:
            assert job.returncode and error in job.stderr.decode() and not output.exists(),job.stderr
            return
        assert not job.returncode,job.stderr
        buf = output.read_bytes()
        output.unlink()
        magic,hz,size,origin = struct.unpack_from("<8sIIQ",buf)
        assert (magic,hz,len(buf)) == (b"OSTFPCM1",48000,24+2*size)
        return origin,buf[24:]

    inhale = dict(id="in",start=-720,duration=480,intensity=.6,kind="inhale")
    exhale = dict(id="out",start=1200,duration=240,intensity=.4,kind="exhale")
    dry = render(None)
    lower = render([],voice="voice.lower")
    assert render([dict(inhale,intensity=0)]) == dry
    assert render([inhale,exhale],voice="voice.lower") == lower
    origin,pcm = render([inhale,exhale])
    assert origin == 6000 and len(pcm)==2*(84000-origin)
    offset = 2*(dry[0]-origin)
    assert pcm[offset:offset+len(dry[1])] == dry[1]
    for a,b in ((6000,18000),(72000,84000)):
        part = pcm[2*(a-origin):2*(b-origin)]
        assert any(part) and not any(part[:2]+part[-2:])
    assert render([inhale,exhale],"--start","9000","--frames","7000") == (9000,pcm[6000:20000])
    render([inhale,dict(inhale,id="second")],error="overlapping breaths")
    render([dict(exhale,start=120)],error="breath overlaps rendered voice")
    render([dict(inhale,intensity=2)],error="invalid or duplicate")
    for track in score["tracks"]:
        track["clips"][0]["vocalPerformances"][0].pop("phonemeEvents")
    timed = render([inhale,exhale])
    unit = score["lyrics"]["units"][0]
    unit.pop("phonetics")
    assert render([inhale,exhale]) == timed
    unit["pronunciation"] = "unsupported"
    render([],error="unsupported untimed pronunciation")
    score = json.loads((HERE.parent/"melisma.ostf").read_bytes())
    for track in score["tracks"]:
        track["clips"][0].pop("vocalPerformances")
    assert any(render(None)[1])
    print("PASS",singer,origin,len(pcm)//2,flush=True)


if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        for name in ("extended","compact-wide"):
            check(Path(tmp),name)
