// node tools/check_beam_regroup.mjs sdk/typescript PYTHON sdk/python/src
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { createHash } from "node:crypto";
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";

const [root, python, site] = process.argv.slice(2);
const sdk = await import(pathToFileURL(resolve(root, "dist/core-entry.js")).href);
const digest = bytes => createHash("sha256").update(bytes).digest("hex");
const decode = bytes => JSON.parse(Buffer.from(bytes));
const cases = [], results = [];
const boundaries = groups => groups.slice(0,-1).map((_,i) =>
  groups.slice(0,i+1).reduce((a,b)=>a+b,0)*240);
for (const choices of [[[3,2],[2,3]], [[3,2,2],[2,3,2],[2,2,3]]])
for (const before of choices) for (const after of choices) {
  if (before === after) continue;
  const n = after.reduce((a,b)=>a+b);
  const moved = boundaries(after).filter(t=>!boundaries(before).includes(t));
  for (const piano of [false,true]) for (const tied of [false,true]) {
    const start = piano ? 480 : 0;
    const count = start ? 2 : 1;
    const step = tied ? 120 : 240;
    const times = Array.from({length:n*240/step},(_,i)=>i*step);
    const ids = ["up","low"];
    const event = (v,t) => tied ? "event:"+ids[v]+":"+t/step : "event:"+ids[v]+t+":0";
    const notes = ids.map((id,v) => tied ? [[id,start,start+n*240,66-v*12]] :
      times.map(t=>[id+t,start+t,start+t+step,66-v*12]));
    const [a,b] = notes.map(hand=>hand.map(([id,startTick,endTickExclusive,pitch])=>
      ({id,startTick,endTickExclusive,pitch})));
    const splits = tied ? ids.flatMap(id=>times.slice(1).map(t=>[id,t])) : [];
    function stage(groups,source) {
      const meters = [[0,n,8,groups]];
      return (piano ? sdk.stagePianoScore(count,a,b,[],source,false,undefined,meters,start)
        : sdk.stageNotationMelody(count,a,source,true,b,false,undefined,meters,start)).copyBytes();
    }
    const raw = stage(before);
    const base = tied ? sdk.stageNotationSplits(raw,splits).copyBytes() : raw;
    if (!tied) assert.ok(!decode(stage(after,raw)).notation.spans.some(s=>s.kind==="beam"));
    const left = tied ? moved[0]-step : step;
    const right = tied ? moved[0]+step : n*240-step;
    for (const cuts of [[],[[0,left],[1,right]],...moved.map(t=>[[1,t]])]) {
      const breaks = cuts.map(([v,t])=>event(v,t));
      const source = sdk.stageNotationBeams(base,breaks).copyBytes();
      const conflict = cuts.find(([,t])=>moved.includes(t));
      const tick = conflict ? start+conflict[1] : null;
      cases.push({before,after,n,piano,start,count,notes,splits,breaks,tick});
      if (conflict) {
        assert.throws(()=>stage(after,source),e=>e.diagnostic.code==="SDK.INVALID_ARGUMENT" &&
          e.pointer==="/notation/spans" && e.message.endsWith("lower-voice at Source Tick "+tick+"."));
        results.push(null);
        continue;
      }
      const changed = stage(after,source);
      const doc = decode(changed);
      assert.deepEqual(doc.tracks,decode(source).tracks);
      assert.deepEqual(doc.timeline,decode(source).timeline);
      assert.deepEqual(stage(before,changed),source);
      // Build the expected groups directly from the requested subdivisions and cuts.
      const expected = [];
      for (const v of [0,1]) {
        const edges = [0,...boundaries(after),...cuts.filter(([i])=>i===v).map(([,t])=>t),n*240].sort((x,y)=>x-y);
        for (let i=1;i<edges.length;i++) {
          const group = times.filter(t=>t>=edges[i-1] && t<edges[i]).map(t=>event(v,t));
          if (group.length>1) expected.push(group);
        }
      }
      const spans = doc.notation.spans;
      for (const level of tied ? [1,2] : [1]) {
        assert.deepEqual(spans.filter(s=>s.kind==="beam" && s.beamLevel===level).map(s=>s.eventIds),expected);
      }
      assert.deepEqual(spans.filter(s=>s.kind==="tie"),decode(source).notation.spans.filter(s=>s.kind==="tie"));
      results.push([digest(source),digest(changed)]);
    }
  }
}

const replay = `
import json, sys
from hashlib import sha256
sys.path.insert(0,sys.argv[1])
from ostf_sdk.core import (CoreNotePlacement, SdkError, stage_notation_melody, stage_piano_score,
                           stage_notation_splits, stage_notation_beams)
def check(c):
    a,b = [[CoreNotePlacement(*row) for row in hand] for hand in c["notes"]]
    def stage(groups,source=None):
        opts = dict(meters=[(0,c["n"],8,groups)],pickup_ticks=c["start"],dotted=False)
        if c["piano"]:
            return stage_piano_score(c["count"],a,b,[],source,**opts).copy_bytes()
        return stage_notation_melody(c["count"],a,source,allow_chords=True,lower_voice=b,**opts).copy_bytes()
    base = stage(c["before"])
    if c["splits"]:
        base = stage_notation_splits(base,c["splits"]).copy_bytes()
    else:
        unmarked = json.loads(stage(c["after"],base))
        assert not any(s["kind"]=="beam" for s in unmarked["notation"]["spans"])
    source = stage_notation_beams(base,c["breaks"]).copy_bytes()
    try:
        changed = stage(c["after"],source)
    except SdkError as e:
        assert c["tick"] is not None and e.pointer=="/notation/spans" and e.diagnostic.code=="SDK.INVALID_ARGUMENT"
        assert str(e).endswith(f'lower-voice at Source Tick {c["tick"]}.')
        return None
    assert c["tick"] is None and stage(c["before"],changed)==source
    return [sha256(data).hexdigest() for data in (source,changed)]
print(json.dumps([check(c) for c in json.load(sys.stdin)]))
`;
const output = execFileSync(python,["-ISB","-c",replay,resolve(site)],
  {input:JSON.stringify(cases),encoding:"utf8"});
assert.deepEqual(JSON.parse(output),results);
console.log("PASS",results.filter(Boolean).length,"regroupings and reversals,",results.filter(x=>!x).length,"break conflicts");
