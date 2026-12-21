"""A trusted adapter refuses empty contexts with exit 42. Test both routes."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import wave

from check_leading_audio import FULL, lower
from checkpoint_batch import batch
from checkpoint_excerpt import excerpt, previous, receipt, save


def adapter(mode):
    raw=sys.stdin.buffer.read()
    request=json.loads(raw)
    if request["operation"]=="render":
        if mode=="always" or not request["phonemes"]:
            sys.exit(42)
    result=subprocess.run(lower(FULL,True),input=raw,stdout=subprocess.PIPE,check=True)
    sys.stdout.buffer.write(result.stdout)


def check(folder,root):
    root.mkdir()
    command=[sys.executable,"-B",str(Path(__file__).resolve()),"adapter","empty"]
    job,pcm,points=previous(folder,1)
    early=(21001,24000)
    for code,cmd,bounds in ((None,command,early),(43,command,early),
                            (42,command[:-1]+["always"],(108000,109000))):
        try:
            excerpt(folder,1,*bounds,cmd,empty_exit_code=code)
        except subprocess.CalledProcessError as exc:
            assert exc.returncode==42
        else:
            raise AssertionError("render error was hidden")
    clip,report=excerpt(folder,1,*early,command,empty_exit_code=42)
    assert report["source"]=="verified-stem" and clip==pcm[2:6000]
    assert report["diagnostics"]==[dict(code="empty-context-refused",exitCode=42)]
    assert report["renderSha256"]==receipt(job,pcm,points)
    save(root/"saved",clip,report)
    ranges=[[108000,109000],[21001,24000],[22000,22500]]
    clips=batch(folder,1,ranges,command,empty_exit_code=42,share_context=True)
    assert [r["source"] for _,r in clips]==["resynthesized","verified-stem","verified-stem"]
    for i,((a,b),(audio,r)) in enumerate(zip(ranges,clips,strict=True)):
        assert audio==pcm[2*(a-21000):2*(b-21000)]
        save(root/str(i),audio,r)
    # An explicit test receipt with a nonzero pickup distinguishes playback
    # from a host silently manufacturing zeros. Never change the input files.
    test=root/"test-stem"
    test.mkdir()
    for suffix in ("request.json","report.json","wav"):
        shutil.copyfile(folder/("1."+suffix),test/("1."+suffix))
    modified=bytearray(pcm)
    modified[2:4]=b"\x34\x12"
    with wave.open(str(test/"1.wav"),"wb") as wav:
        wav.setparams((1,2,48000,0,"NONE","not compressed"))
        wav.writeframes(modified)
    try:
        excerpt(test,1,*early,command,empty_exit_code=42)
    except ValueError as exc:
        assert "stale singing PCM" in str(exc)
    else:
        raise AssertionError("accepted changed saved audio")
    path=test/"1.report.json"
    data=json.loads(path.read_bytes())
    data["renderSha256"]=receipt(job,modified,points)
    path.write_text(json.dumps(data),encoding="utf8")
    audio,r=excerpt(test,1,*early,command,empty_exit_code=42)
    assert audio==modified[2:6000] and r["source"]=="verified-stem"
    try:
        excerpt(test,1,*early,lower(FULL,True),empty_exit_code=42)
    except ValueError as exc:
        assert "differs from the verified stem" in str(exc)
    else:
        raise AssertionError("accepted mismatched synthesis")
    print("verified playback, separate synthesis, rejection and integrity checks passed")


if __name__=="__main__":
    if sys.argv[1]=="adapter":
        adapter(sys.argv[2])
    else:
        check(Path(sys.argv[1]),Path(sys.argv[2]))
