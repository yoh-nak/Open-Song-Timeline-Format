"""Exercise the JS cache across stored and replayed ranges from two casts."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

from slice_velocity import cut,digest


def receive(folder,root,name,a,b,mode):
    pin=digest((folder/"plan.json").read_bytes())
    token=cut(folder,pin,a,b,mode,root/name)
    subprocess.run(["node",Path(__file__).with_name("receive_velocity.mjs"),root/name,token,
                    mode,root/(name+".wav")],check=True,capture_output=True)
    return token


def changed(root,name,index):
    # Model a conflicting transfer with a consistent per-range digest.
    plan=json.loads((root/name/"plan.json").read_bytes())
    data=bytearray((root/(name+".wav")).read_bytes())
    data[44+2*index]^=1
    plan["monitorSha256"]=digest(data[44:])
    folder=root/(name+"-bad")
    folder.mkdir()
    shutil.copyfile(root/name/"parent.json",folder/"parent.json")
    (root/(name+"-bad.wav")).write_bytes(data)
    manifest=json.dumps(plan).encode()
    (folder/"plan.json").write_bytes(manifest)
    return digest(manifest)


def check(folder,other,root):
    tokens={}
    for name,a,b,mode in [("mid",86237,119037,"replay"),("head",28800,86401,"stored"),
                          ("tail",100799,191280,"replay"),("inside",86400,86401,"stored")]:
        tokens[name]=receive(folder,root,name,a,b,mode)
    tokens["other"]=receive(other,root,"other",28800,30000,"stored")
    tokens["head-bad"]=changed(root,"head",86400-28800)
    tokens["tail-bad"]=changed(root,"tail",191279-100799)
    tokens["parent"]=digest((folder/"plan.json").read_bytes())
    (root/"pins.json").write_text(json.dumps(tokens),encoding="utf8")
    shutil.copyfile(Path(__file__).with_name("cache_velocity.mjs"),root/"cache.mjs")
    (root/"test.mjs").write_text(TEST,encoding="utf8")
    subprocess.run(["node","test.mjs"],cwd=root,check=True)
    expected=(folder/"stored.wav").read_bytes()
    assert (root/"whole.wav").read_bytes()==expected
    assert (root/"loop.wav").read_bytes()[44:]==expected[44+2*(86100-28800):44+2*(119200-28800)]
    print(folder.name,"exact full and loop PCM",flush=True)


TEST="""import assert from 'node:assert/strict';
import {readFileSync,writeFileSync} from 'node:fs';
import {VelocityCache} from './cache.mjs';
const pins=JSON.parse(readFileSync('pins.json'));
const c=new VelocityCache(pins.parent);
const add=name=>c.add(name,pins[name],name+'.wav');
assert.deepEqual(add('mid'),{accepted:32800,reused:0,total:32800});
assert.deepEqual(add('mid'),{accepted:0,reused:32800,total:32800});
assert.deepEqual(add('inside'),{accepted:0,reused:1,total:32800});
assert.throws(()=>add('other'),/wrong plan/);
assert.throws(()=>c.add('head',pins.mid,'head.wav'),/wrong plan/);
assert.throws(()=>c.add('head',pins.head,'head-bad.wav'),/wrong WAV/);
assert.throws(()=>add('head-bad'),/conflicting sample at 86400/);
assert.deepEqual(c.missing(86100,119200),[[86100,86237],[119037,119200]]);
assert.throws(()=>c.wav(86236,86238),/missing frames/);
assert.deepEqual(add('head'),{accepted:57437,reused:164,total:90237});
assert.throws(()=>add('tail-bad'),/whole monitor mismatch/);
assert.deepEqual(c.missing(28800,191280),[[119037,191280]]);
assert.deepEqual(add('tail'),{accepted:72243,reused:18238,total:162480});
assert.deepEqual(c.missing(28800,191280),[]);
assert.throws(()=>c.wav(28800,28800),/invalid absolute frames/);
assert.throws(()=>c.wav(28800,191281),/invalid absolute frames/);
c.wav(86100,119200).fill(0);
writeFileSync('loop.wav',c.wav(86100,119200));
writeFileSync('whole.wav',c.wav(28800,191280));
"""


if __name__=="__main__":
    a,b=map(Path,sys.argv[1:])
    for folder,other in ((a,b),(b,a)):
        with TemporaryDirectory() as temp:
            check(folder.resolve(),other.resolve(),Path(temp))
