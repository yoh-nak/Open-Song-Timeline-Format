"""Compare bounded renders, an edit splice and direct full-song PCM."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from time import perf_counter
import wave

from check_air import write_audio
from check_legato import source_bytes
from check_voiced import expressive, song
from ostf_sdk._singing import _plan, _render, _render_frames


def check(directory=None):
    cast = {"lead":"warm","upper":"bright","lower":"warm"}
    doc = json.loads(source_bytes())
    for unit in doc["lyrics"]["units"]:
        unit["phonetics"] = [dict(alphabet="ipa", language="es", symbols=["s","a"])]
    raw = json.dumps(doc).encode()
    plan = expressive(_plan(raw,list(cast)))
    for independent in (False,True):
        plan["independentAttacks"] = independent
        full = _render(plan,cast)
        # A cut inside the first noise burst also checks the remaining
        # random draws of that track before mixing the second and third.
        for first, count in [(0,1),(301,517),(14949,133),(32000,2700),
                             (84901,3400),(88125,1875),(119999,1)]:
            assert _render_frames(plan,cast,first,count) == full[first:first+count]
        print("three voices",independent,"7 windows")
    solo = dict(expressive(_plan(raw,["lead"])), independentAttacks=True)
    assert not any(_render_frames(solo,cast,88125,1875))
    for first,count in [(-1,1),(0,0),(119999,2),(True,3),(0,2.5)]:
        try:
            _render_frames(solo,cast,first,count)
        except ValueError:
            continue
        raise AssertionError("invalid window accepted")

    # Change only /ɡo/ to /ko/ within a fixed gate. No alignment, onset
    # duration or phrase-envelope change. Do not generalize to other edits.
    doc = json.loads(song())
    unit = doc["lyrics"]["units"][5]
    unit["phonetics"][0]["symbols"][0] = "k"
    updated = json.dumps(doc,ensure_ascii=False).encode()
    original = dict(expressive(_plan(song(),["lead"])),independentAttacks=True)
    edited = dict(expressive(_plan(updated,["lead"])),independentAttacks=True)
    note = edited["events"][5]
    first,end = note["start"],note["end"]
    before = _render(original,cast)
    t = perf_counter()
    whole = _render(edited,cast)
    t1 = perf_counter()
    patch = _render_frames(edited,cast,first,end-first)
    t2 = perf_counter()
    print("edit",first,end-first,"full/partial ms",round(1000*(t1-t)),round(1000*(t2-t1)))
    assert before[first:end] != patch and before[:first]+patch+before[end:] == whole
    if directory:
        directory.mkdir(parents=True,exist_ok=True)
        (directory/"original.ostf").write_bytes(song())
        (directory/"edited.ostf").write_bytes(updated)
        write_audio(directory/"original.wav",before)
        write_audio(directory/"edited.wav",whole)
        # Separate from the RMS-matched listening pair. Splice at raw gain.
        for name,samples in [("base",before),("patched",before[:first]+patch+before[end:])]:
            data = samples[:]
            if sys.byteorder == "big":
                data.byteswap()
            with wave.open(str(directory/(name+".wav")),"wb") as w:
                w.setparams((1,2,24000,len(data),"NONE","NONE"))
                w.writeframes(data.tobytes())

    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        path = root/"edit.ostf"
        path.write_bytes(updated)
        out = root/"take"
        cmd = [sys.executable,"-B",str(Path(__file__).with_name("preview.py")),str(out),
               "--score",str(path),"--tracks","lead","--independent-attacks",
               "--vibrato","lead","5.5","20","--breath","lead","170",".7",
               "--dynamics","lead","3","6","--frames"]
        for args in [["119999","2"],["0","0"],["-1","5"]]:
            assert subprocess.run(cmd+args,capture_output=True).returncode == 2
            assert not out.exists()
        subprocess.run(cmd+[str(first),str(end-first)],check=True)
        saved = json.loads((out/"plan.json").read_bytes())
        assert saved["frames"]==120000 and saved["pcmWindow"]==dict(startFrame=first,frameCount=end-first)
        assert (out/"source.ostf").read_bytes()==updated
        assert _render(saved,cast)==patch
        with wave.open(str(out/"warm.wav")) as w:
            assert (w.getframerate(),w.getnframes(),w.getnchannels())==(24000,len(patch),1)
            data = patch[:]
            if sys.byteorder=="big":
                data.byteswap()
            assert w.readframes(len(patch))==data.tobytes()
        if directory:
            for file in ("warm.wav","plan.json"):
                (directory/file).write_bytes((out/file).read_bytes())
    print("PASS rest, bounds, splice, plan replay and raw WAV")


if __name__ == "__main__":
    check(Path(sys.argv[1]) if len(sys.argv)>1 else None)
