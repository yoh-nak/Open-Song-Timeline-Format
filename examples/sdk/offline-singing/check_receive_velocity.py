"""Run a standalone receiver with only the assets allowed for each mode."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

from remix_si import update


def check(folder,tmp):
    here=Path(__file__).resolve().parent
    edit=tmp/"edit"
    update(folder,"lead","clip.lead","lead.1",48,edit,then=[
        ("lead.2",48),("lead.3",32),("lead.4",64),("lead.5",72),("lead.6",32)])
    expected=(edit/"monitor.wav").read_bytes()
    assets=tmp/"assets"
    pin=subprocess.check_output([sys.executable,"-B","-X","utf8",here/"export_velocity.py",
                                 folder,edit,assets],text=True).strip()
    plan=(assets/"plan.json").read_bytes()
    assert hashlib.sha256(plan).hexdigest()==pin
    for mode,names in (("stored",["stored.wav"]),("replay",["base.pcm","lead.pcm","edited.ostf"])):
        isolated=tmp/mode
        isolated.mkdir()
        shutil.copyfile(here/"receive_velocity.mjs",isolated/"receive.mjs")
        for name in names:
            shutil.copyfile(assets/name,isolated/name)
        manifest=isolated/"plan.json"
        manifest.write_bytes(plan)

        def run(label,which,token,success):
            output=isolated/(label+".wav")
            result=subprocess.run(["node","receive.mjs",".",token,which,output.name],
                                  cwd=isolated,capture_output=True)
            if success:
                assert result.returncode==0 and output.read_bytes()==expected,result.stderr
            else:
                assert result.returncode!=0 and not output.exists(),label

        run("missing","stored" if mode=="replay" else "replay",pin,False)
        run("wrong-pin",mode,"0"*64,False)
        for name in names:
            path=isolated/name
            data=path.read_bytes()
            path.write_bytes(data[:-1]+bytes([data[-1]^1]))
            run("stale-"+name,mode,pin,False)
            path.write_bytes(data)
        if mode=="replay":
            for field,value in (("startFrame",57601),("joinedFrom","lead.9"),("gainDb",-2)):
                changed=json.loads(plan)
                changed["rows"][1][field]=value
                data=json.dumps(changed).encode()
                manifest.write_bytes(data)
                run(field,mode,hashlib.sha256(data).hexdigest(),False)
            manifest.write_bytes(plan)
        run("accepted",mode,pin,True)
        print(folder.name,mode,len(expected),"bytes identical",flush=True)


if __name__=="__main__":
    for name in ("original","reverse"):
        with TemporaryDirectory() as temp:
            check(Path(sys.argv[1]).resolve()/name,Path(temp))
