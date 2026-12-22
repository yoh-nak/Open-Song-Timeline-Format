"""Package the same score with the transfer/2 reference engine and verify stored PCM."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import zipfile

from check_stored_ranges import pcm
from make_transfer import package

HERE=Path(__file__).resolve().parent


def check(root):
    project=root/"moving.ostfp"
    pin=package(project,(root/"moving.ostf").read_bytes(),True)
    (root/"pin.txt").write_text(pin,encoding="ascii")
    cuts=[840,1440,2400,4080,4560,4800,5760]
    path=root/"ranges.json"
    path.write_text(json.dumps(dict(unit="tick",ppq=960,ranges=list(zip(cuts,cuts[1:])))),encoding="ascii")
    def run(src,key,dest):
        return subprocess.run(["node",HERE/"stored_ranges.mjs",src,key,"extended","compact",
                               "allow-approximation",path,dest],capture_output=True)
    dest=root/"received"
    ok=run(project,pin,dest)
    assert not ok.returncode,ok.stderr
    frames=[33600,57600,110444,189503,215685,228776,281139]
    for i,(a,b) in enumerate(zip(frames,frames[1:])):
        r=json.loads((dest/str(i)/"selection.json").read_bytes())
        assert r["route"]=="stored" and r["pcm"]["startFrame"]==a and r["pcm"]["frameCount"]==b-a
    with zipfile.ZipFile(project) as z:
        for voice,singer in (("lead","extended"),("lower","compact")):
            raw=pcm(z.read(f"assets/voice.{voice}.{singer}.wav"))
            chunks=[pcm((dest/str(i)/(voice+".wav")).read_bytes()) for i in range(6)]
            assert not any(chunks[4]) and b"".join(chunks)==raw[:-960]
    oversized=root/"too-large.ostfp"
    with oversized.open("xb") as stream:
        stream.write(project.read_bytes())
        stream.truncate(3000001)
    refused=run(oversized,hashlib.sha256(oversized.read_bytes()).hexdigest(),root/"denied")
    assert refused.returncode and b"SDK.RESOURCE_LIMIT" in refused.stderr and not (root/"denied").exists()
    print(project.stat().st_size,frames,flush=True)


if __name__=="__main__":
    check(Path(sys.argv[1]))
