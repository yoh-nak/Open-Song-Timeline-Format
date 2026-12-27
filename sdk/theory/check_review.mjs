import assert from "node:assert/strict";
import {execFileSync} from "node:child_process";
import {fileURLToPath} from "node:url";
import {runInNewContext} from "node:vm";
import {reviewScales,indexPitchGates} from "./plan.mjs";

const lane={tracks:[],harmony:{chords:["Dm7","G7","Cmaj7","N.C."].map((label,i)=>
  ({id:"c"+i,start:480*i,duration:480,label})),scales:[]},
  song:{key:{state:"tonal",mode:"major",tonic:{step:"C",alter:0}}}};
const original=JSON.stringify(lane);
let calls=0;
const review=reviewScales(lane,{},()=>{calls++;return 0;});
const evaluations=calls;
assert.ok(evaluations>0);
assert.equal(review.summaries[3].action,"unsupported");
assert.equal(review.candidates("c3").context,null);
const dominant=review.candidates("c1");
assert.ok(dominant.context.cadence);
assert.deepEqual(dominant.ranked.map(x=>x.originalIndex).sort((a,b)=>a-b),
                 dominant.ranked.map((_,i)=>i));
dominant.ranked.forEach((x,i)=>assert.equal(x.rankChange,x.originalIndex-i));
const mix=dominant.ranked.find(x=>x.scale.id==="mixolydian");
assert.ok(mix.flags.includes("natural-eleventh"));
assert.deepEqual(mix.notes.map(n=>n.name),["G","A","B","C","D","E","F"]);
assert.deepEqual(mix.intervals,[0,2,4,5,7,9,10]);
assert.deepEqual(review.inspect("c1","mixolydian",[7,11,2]).added,[9,0,4,5]);
assert.equal(JSON.stringify(lane),original);
dominant.ranked[0].scale.pcs.length=0;
review.summaries.length=0;
lane.harmony.chords[1].label="Ab7";
assert.ok(review.candidates("c1").ranked[0].scale.pcs.length>0);
assert.equal(review.candidates("c1").chord.root.step,"G");
assert.equal(calls,evaluations);
assert.throws(()=>review.candidates("absent"));
assert.throws(()=>reviewScales({...lane,version:"6.0.0"}));
assert.throws(()=>reviewScales({...lane,clipChoices:[]}));

const gates=[{pitch:61,startTick:40,endTick:60},{pitch:60,startTick:0,endTick:100},
             {pitch:64,startTick:10,endTick:20}];
const fit=indexPitchGates([{id:"lead",gates},{id:"rest",gates:[]}]);
gates[1].endTick=1;
assert.deepEqual(fit(50,80,[0]),[
  {id:"lead",inside:30,total:40,percent:75,outside:[1]},
  {id:"rest",inside:0,total:0,percent:-1,outside:[]}]);
assert.equal(fit(60,100,[0])[0].percent,100);
assert.equal(fit(100,200,[0])[0].total,0);
assert.throws(()=>fit(50,50,[0]));
assert.throws(()=>fit(0,1,[12]));
assert.throws(()=>indexPitchGates([{id:"a",gates:[]},{id:"a",gates:[]}]));
assert.throws(()=>indexPitchGates([{id:"a",gates:[{pitch:128,startTick:0,endTick:1}]}]));
const source=execFileSync(process.execPath,[fileURLToPath(new URL("embed.mjs",import.meta.url))],{encoding:"utf8"});
const api=runInNewContext(source+"\nostfTheory");
const clean=JSON.parse(original);
assert.equal(JSON.stringify(api.reviewScales(clean).candidates("c1")),JSON.stringify(review.candidates("c1")));
console.log("Lane snapshot, cached selection, spelling, gate overlap, script parity OK");
