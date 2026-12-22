"""Exercise isolated receivers in reverse delivery order and compare every frame."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

from slice_velocity import cut,digest


def check(folder,tmp):
    pin=digest((folder/"plan.json").read_bytes())
    reference=(folder/"stored.wav").read_bytes()[44:]
    assert len(reference)==324960
    js=tmp/"receive.mjs"
    shutil.copyfile(Path(__file__).with_name("receive_velocity.mjs"),js)
    edges=[28800,28801,43199,43201,57599,57600,57601,86237,86400,86401,
           100799,100800,100801,118800,119037,132299,186780,190800,191279,191280]

    def receive(dest,token,mode,ok=True):
        output=dest/("output.wav" if ok else "invalid.wav")
        r=subprocess.run(["node",js, dest,token,mode,output],cwd=tmp,capture_output=True)
        if not ok:
            assert r.returncode!=0 and not output.exists()
            return
        assert r.returncode==0,r.stderr
        return output.read_bytes()

    for mode in ("stored","replay"):
        chunks={}
        for a,b in reversed(list(zip(edges,edges[1:]))):
            dest=tmp/(mode+str(a))
            token=cut(folder,pin,a,b,mode,dest)
            expected={"parent.json","plan.json"}
            expected.update(["stored.wav"] if mode=="stored" else ["base.pcm","lead.pcm","edited.ostf"])
            assert {p.name for p in dest.iterdir()}==expected
            for name in ("lead.pcm","base.pcm") if mode=="replay" else ():
                assert (dest/name).stat().st_size==2*(b-a)
            manifest=json.loads((dest/"plan.json").read_bytes())
            assert manifest["pcm"]["startFrame"]==a and manifest["pcm"]["frameCount"]==b-a
            wav=receive(dest,token,mode)
            assert int.from_bytes(wav[40:44],"little")==2*(b-a)
            assert wav[44:]==reference[(a-28800)*2:(b-28800)*2]
            chunks[a]=wav[44:]
        assert b"".join(chunks[t] for t in sorted(chunks))==reference
        print(folder.name,mode,len(chunks),"chunks identical",flush=True)
        receive(dest,token,"stored" if mode=="replay" else "replay",False)
        plan=dest/"plan.json"
        for field,value in (("startFrame",28799),("frameCount",0),("frameCount",162481)):
            altered=dict(manifest,pcm=dict(manifest["pcm"],**{field:value}))
            data=json.dumps(altered).encode()
            plan.write_bytes(data)
            receive(dest,digest(data),mode,False)
        plan.write_bytes(json.dumps(manifest).encode())
        token=digest(plan.read_bytes())
        (dest/"parent.json").write_bytes(b"{}")
        receive(dest,token,mode,False)
    for a,b in ((28800,28800),(28799,28800),(191279,191281),(86401,86400)):
        try:
            cut(folder,pin,a,b,"replay",tmp/"bad")
        except ValueError:
            assert not (tmp/"bad").exists()
        else:
            raise AssertionError("invalid range")


if __name__=="__main__":
    with TemporaryDirectory() as temp:
        check(Path(sys.argv[1]).resolve(),Path(temp))
