import assert from "node:assert/strict";
import {execFileSync,spawnSync} from "node:child_process";
import {fileURLToPath} from "node:url";
import {runInNewContext} from "node:vm";
import * as plan from "./plan.mjs";

const js=execFileSync(process.execPath,[fileURLToPath(new URL("./embed.mjs",import.meta.url))],{encoding:"utf8"});
const embedded=runInNewContext(js+"\nostfTheory");
for (const api of [plan,embedded]) {
  const {matchStyle,scoreScaleRules,comparisonTones,nearestPitch,approachPitch,selectChordTone}=api;
  const entries=[{id:"fine",words:["slow-jam"]},{id:"broad",words:["jam"],fragments:["\u30b8\u30e3\u30ba"]}];
  assert.equal(matchStyle("SLOW\u2014JAM",entries),"fine");
  assert.equal(matchStyle("jamming",entries),null);
  assert.equal(matchStyle("a \u30b8\u30e3\u30ba!",entries),"broad");
  const scale={id:"test",pcs:[0,2,4,7]};
  const context={family:"major",intervals:[0,4,7],cadence:true,minorResolution:true};
  const policy={rules:[{amount:4,ids:["test"],minorCadence:true},{amount:-5,authored:false},
    {amount:9,families:["major"],substitute:false,lenses:["chord"]}],maximum:6,requireThirdOrKey:true};
  const report=scoreScaleRules(scale,context,policy);
  assert.equal(report.raw,8);
  assert.equal(report.bonus,6);
  assert.equal(report.applied.join(),"0,1,2");
  const open={...context,intervals:[0,7],estimate:[0,2,4,7]};
  assert.ok(scoreScaleRules(scale,open,policy).uncertain);
  assert.equal(scoreScaleRules(scale,{...open,key:[0,2,4,7]},policy).raw,13);
  assert.equal(scoreScaleRules(scale,{...context,cadence:false,substitute:true},policy).raw,-5);
  const tones=comparisonTones([7,9,2,4],[4,7],[7,9]);
  assert.equal(tones.length,1);
  assert.equal(tones[0].pc,2);
  assert.equal(comparisonTones([7,9],[7],[9])[0].different,false);
  assert.equal(comparisonTones([7,4],[4,7])[0].chordTone,true);
  assert.equal(selectChordTone([0,4,7],[3,4]),4);
  assert.equal(selectChordTone([0,4,7],[10,11]),null);
  assert.equal(approachPitch(84,{turnAt:84}),85);
  assert.equal(approachPitch(0),1);
  assert.equal(approachPitch(60,{low:60,high:60}),null);
  for(let pc=-12;pc<24;pc++) for(let anchor=0;anchor<128;anchor++) {
    const lo=anchor%65,hi=lo+(anchor%32);
    const keys=Array.from({length:hi-lo+1},(_,i)=>lo+i).filter(n=>(n-pc)%12===0);
    keys.sort((a,b)=>Math.abs(a-anchor)-Math.abs(b-anchor)||a-b);
    assert.equal(nearestPitch(pc,anchor,lo,hi),keys[0]??null);
  }
  assert.equal(nearestPitch(0,66),60);
  for(const fn of [()=>scoreScaleRules(scale,context,{rules:[{amount:1,typo:true}]}),
    ()=>scoreScaleRules(scale,context,{rules:[{amount:Infinity}]}),()=>matchStyle("x",[{id:"x",words:[""]}]),
    ()=>nearestPitch(1,0,90,70),()=>approachPitch(128),()=>comparisonTones([0],[1],[1,1])])
    assert.throws(fn,{name:"RangeError"});
}
const cmd=fileURLToPath(new URL("./preferences.mjs",import.meta.url));
const request={version:"ostf.preferences/2",chord:{label:"C"},style:{policy:{rules:[{amount:3,families:["major"]}]}},
  comparison:{reference:[0,4,7],anchor:66,low:60,high:72}};
const run=data=>spawnSync(process.execPath,[cmd],{input:JSON.stringify(data),encoding:"utf8"});
const child=run(request);
assert.equal(child.status,0,child.stdout+child.stderr);
const output=JSON.parse(child.stdout);
assert.equal(output.version,request.version);
assert.ok(output.result.scales.length);
for (const s of output.result.scales) {
  assert.equal(s.preference.bonus,3);
  assert.ok(s.tones.every(t=>t.midi>=60&&t.midi<=72&&t.midi%12===t.pc));
}
assert.equal(run({...request,version:"ostf.preferences/1"}).status,1);
assert.equal(run({...request,comparison:{}}).status,1);
console.log("Style rules, 4608 register comparisons per build and JSON v2 passed");
