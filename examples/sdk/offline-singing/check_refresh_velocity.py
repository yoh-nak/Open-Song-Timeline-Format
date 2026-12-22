"""Verify a lead.4 velocity change (64 to 24) against a complete target mix."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

from check_cache_velocity import receive
from refresh_velocity import digest,refresh


def check(before,after,root):
    old=digest((before/"plan.json").read_bytes())
    new=digest((after/"plan.json").read_bytes())
    index=refresh(before,old,after,new,root/"blocks.json")
    tokens=dict(old=old,new=new,index=index)
    tokens["all"]=receive(before,root,"all",28800,191280,"stored")
    tokens["partial"]=receive(before,root,"partial",28801,100801,"replay")
    tokens["delta"]=receive(after,root,"delta",85920,97200,"replay")
    (root/"pins.json").write_text(json.dumps(tokens),encoding="utf8")
    shutil.copyfile(Path(__file__).with_name("cache_velocity.mjs"),root/"cache.mjs")
    (root/"test.mjs").write_text(TEST,encoding="utf8")
    subprocess.run(["node","test.mjs"],cwd=root,check=True)
    x=(before/"stored.wav").read_bytes()
    y=(after/"stored.wav").read_bytes()
    assert (root/"unchanged.wav").read_bytes()==x
    assert (root/"updated.wav").read_bytes()==y
    changed=[28800+i//2 for i in range(0,len(x)-44,2) if x[44+i:46+i]!=y[44+i:46+i]]
    assert 85920<=min(changed)<86400<max(changed)<97200
    print(before.name,len(changed),"changed frames,",sum(t<86400 for t in changed),"before note",flush=True)


TEST="""import assert from 'node:assert/strict';
import {readFileSync,writeFileSync} from 'node:fs';
import {VelocityCache} from './cache.mjs';
const p=JSON.parse(readFileSync('pins.json'));
const old=new VelocityCache(p.old);
old.add('partial',p.partial,'partial.wav');
const partial=old.refresh('blocks.json',p.index,p.new);
assert.deepEqual(partial.missing(28800,191280),[[28800,29040],[85920,97200],[100800,191280]]);
old.add('all',p.all,'all.wav');
assert.throws(()=>old.refresh('blocks.json',p.old,p.new),/stale block index/);
assert.throws(()=>old.refresh('blocks.json',p.index,p.old),/incompatible/);
assert.throws(()=>new VelocityCache(p.new).refresh('blocks.json',p.index,p.new),/incompatible/);
const next=old.refresh('blocks.json',p.index,p.new);
assert.deepEqual(next.missing(28800,191280),[[85920,97200]]);
assert.throws(()=>next.wav(85919,85921),/missing frames/);
assert.throws(()=>next.add('all',p.all,'all.wav'),/wrong plan/);
assert.deepEqual(next.add('delta',p.delta,'delta.wav'),{accepted:11280,reused:0,total:162480});
assert.deepEqual(next.missing(28800,191280),[]);
assert.throws(()=>partial.wav(85920,97200),/missing frames/);
writeFileSync('updated.wav',next.wav(28800,191280));
writeFileSync('unchanged.wav',old.wav(28800,191280));
"""


if __name__=="__main__":
    with TemporaryDirectory() as temp:
        check(Path(sys.argv[1]).resolve(),Path(sys.argv[2]).resolve(),Path(temp))
