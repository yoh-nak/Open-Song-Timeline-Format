import assert from "node:assert/strict";
import {execFileSync} from "node:child_process";
import {fileURLToPath} from "node:url";
import {runInNewContext} from "node:vm";
import {indexHarmony,parseSymbol} from "./chart.mjs";
import {keyProfile} from "./scales.mjs";
import {comparePitchClasses,scaleTransitions,reviewScales} from "./plan.mjs";

const key={state:"tonal",mode:"major",tonic:{step:"C"}};
const changes=[{at:1440,key:{state:"unspecified"}},{at:700,key:{...key,mode:"minor"}}];
const chords=["G7","Cm","Db7","C5","N.C."].map((label,i)=>({id:String(i),label,start:i*480,duration:480}));
const lanes={tracks:[],song:{key},timeline:{keyChanges:changes},harmony:{chords}};
const ix=indexHarmony(lanes);
assert.equal(ix.at("0").roman,"V7");
assert.equal(ix.at("0").targetDegree,1);
assert.equal(ix.at("0").minorResolution,true);
assert.equal(ix.at("0").role,"dominant-resolution");
assert.equal(ix.at("1").roman,"i");
assert.deepEqual(ix.at("1").keyChanges,[700]);
assert.equal(ix.at("2").role,"possible-substitution");
assert.equal(ix.at("2").degree,0);
assert.equal(ix.at("3").role,"open");
assert.equal(ix.at("4").role,"unsupported");
assert.equal(ix.keyAt(699).mode,"major");
assert.equal(ix.keyAt(700).mode,"minor");
assert.equal(ix.keyAt(1440),null);
assert.deepEqual(keyProfile(key).pcs,[0,2,4,5,7,9,11]);
assert.throws(()=>keyProfile({...key,mode:"invalid"}),RangeError);
assert.throws(()=>ix.keyAt(-1),RangeError);
assert.throws(()=>ix.at("missing"),RangeError);
assert.throws(()=>indexHarmony({...lanes,timeline:{keyChanges:[changes[0],changes[0]]}}),RangeError);
assert.deepEqual(comparePitchClasses([7,0,4],[0,3,7]),{added:[4],common:[7,0],removed:[3]});
assert.throws(()=>comparePitchClasses([0,0],[2]),RangeError);
assert.throws(()=>comparePitchClasses([0],[12]),RangeError);
const view=reviewScales(lanes);
const target=view.candidates("1").choice;
const top=ix.at("0").candidates[0];
const moves=scaleTransitions(parseSymbol("G7"),top.pcs,parseSymbol("Cm"),target.pcs);
assert.ok(moves.some(m=>m.from===11&&m.to===0&&m.kind==="guide"));
assert.deepEqual(moves,view.inspect("0",top.id).moves);
const script=execFileSync(process.execPath,[fileURLToPath(new URL("embed.mjs",import.meta.url))],{encoding:"utf8"});
const api=runInNewContext(script+"\nostfTheory");
for (const build of [indexHarmony,api.indexHarmony]) {
  const snapshot=build({...lanes,timeline:{keyChanges:[
    {at:10,key},{at:50,key:{...key,mode:"minor"}},{at:70,key},{at:90,key:{state:"unspecified"}}
  ]}});
  assert.equal(snapshot.sameKey(70,10),true);
  assert.equal(snapshot.sameKey(50,10),false);
  assert.equal(snapshot.sameKey(10,90),false);
  assert.equal(snapshot.sameKey(90,91),true);
  assert.equal(snapshot.hasKeyChange(0,9),false);
  assert.equal(snapshot.hasKeyChange(0,10),true);
  assert.equal(snapshot.hasKeyChange(10,10),false);
  assert.equal(snapshot.hasKeyChange(10,49),false);
  assert.equal(snapshot.hasKeyChange(10,70),true);
  assert.equal(snapshot.hasKeyChange(70,90),true);
  assert.throws(()=>snapshot.hasKeyChange(11,10),{name:"RangeError"});
  assert.throws(()=>snapshot.hasKeyChange(0,1.5),{name:"RangeError"});
}
assert.equal(JSON.stringify(api.indexHarmony(lanes).at("1")),JSON.stringify(ix.at("1")));
ix.at("0").candidates[0].pcs.length=0;
ix.keyAt(0).pcs.length=0;
key.tonic.step="E";
chords[0].duration=200;
assert.equal(indexHarmony(lanes).at("0").cadence,false);
assert.ok(ix.at("0").candidates[0].pcs.length);
assert.equal(ix.keyAt(0).pcs[0],0);
assert.equal(ix.at("0").cadence,true);
console.log("Key boundaries, local roles, independent selection, transitions and embedded parity OK");

for (const [label,interval] of [["Cadd2",2],["Cadd4",5],["Cadd11",5],["Cadd13",9]]) {
  const parsed=parseSymbol(label);
  assert.deepEqual(parsed.intervals,[0,4,7,interval].sort((a,b)=>a-b));
  assert.deepEqual(parsed.colors,[interval]);
  assert.deepEqual(api.parseSymbol(label).intervals.join(),parsed.intervals.join());
}
assert.deepEqual(parseSymbol("Cmadd2/G").intervals,[0,2,3,7]);
