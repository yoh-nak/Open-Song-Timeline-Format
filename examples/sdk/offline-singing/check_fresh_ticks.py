"""Require fresh audio for both voices, even in windows containing only silence."""
import json
from pathlib import Path
import subprocess
import sys

from check_stored_ticks import check


def compare(folder):
    command=["node",Path(__file__).with_name("stored_ranges.mjs"),folder/"voices.ostfp",
             (folder/"pin.txt").read_text("ascii"),"extended","extended","exact",folder/"ticks.json"]
    fail=folder/"missing"
    proc=subprocess.run([*command,fail,"--require-fresh",folder/"missing-python.exe"],capture_output=True)
    assert proc.returncode and b"range 0 " in proc.stderr and not fail.exists(),proc.stderr
    fresh=folder/"fresh"
    subprocess.run([*command,fresh,"--require-fresh",sys.executable],check=True)
    resumed=0
    for i in range(11):
        a,b=[folder/name/str(i) for name in ("ticks","fresh")]
        expected=json.loads((a/"selection.json").read_bytes())
        actual=json.loads((b/"selection.json").read_bytes())
        assert actual.pop("route")=="resynthesized" and expected.pop("route")=="stored"
        render=actual.pop("render")
        assert actual==expected and len(render)==2
        start=actual["pcm"]["startFrame"]
        count=actual["pcm"]["frameCount"]
        for stem,r in zip(actual["stems"],render):
            assert r["route"]=="resynthesized" and r["voice"]==stem["voiceId"]
            assert r["startFrame"]==start and r["frameCount"]==count
            ctx=r["contextPcm"]
            assert ctx["startFrame"]<=start and ctx["startFrame"]+ctx["frameCount"]>=start+count
            if r["resumedAt"] is not None:
                assert r["resumedAt"]==ctx["startFrame"]
                resumed+=1
        for name in ("lead.wav","lower.wav","mix.wav"):
            assert (a/name).read_bytes()==(b/name).read_bytes()
    assert resumed>0
    print(folder.name,"22 stems, 11 mixes, resumed",resumed,flush=True)


if __name__=="__main__":
    root=Path(sys.argv[1])
    root.mkdir()
    for ppq in (960,960000):
        folder=root/str(ppq)
        check(folder,ppq)
        compare(folder)
