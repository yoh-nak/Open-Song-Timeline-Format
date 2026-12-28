import assert from "node:assert/strict";
import {execFileSync,spawnSync} from "node:child_process";
import {fileURLToPath} from "node:url";
import {runInNewContext} from "node:vm";
import {planEnsemble,evaluateVoicing,searchCourses,voiceEnsemble,chooseParts,ensembleProfile,checkParts,improveRegister,rankVoicings} from "./voices.mjs";

const ctx={};
runInNewContext(execFileSync(process.execPath,[fileURLToPath(new URL("embed.mjs",import.meta.url))],{encoding:"utf8"}),ctx);
const api=ctx.ostfTheory;
const plain=x=>JSON.parse(JSON.stringify(x));
const score=({covered,highestFret})=>covered*10-highestFret;
const pcs=Object.freeze([0,4,7]);
const tuning=Object.freeze([60,64]);
const partial=searchCourses(pcs,tuning,{score,maxFret:3});
assert.deepEqual(partial.best.notes,[60,64]);
assert.deepEqual(partial.best.missing,[7]);
assert.equal(partial.truncated,false);
assert.deepEqual(plain(api.searchCourses(pcs,tuning,{score,maxFret:3})),partial);
assert.equal(searchCourses(pcs,tuning,{score,limit:1}).truncated,true);
assert.equal(searchCourses(pcs,tuning,{score,perCourse:1}).truncated,true);
assert.equal(searchCourses(pcs,tuning,{score:()=>null}).best,null);
assert.equal(searchCourses([0],[60,60],{minNotes:2,maxFret:0,score}).best,null);
assert.equal(searchCourses([0,7],[60,61,67],{minNotes:2,maxFret:0,courseSpan:1,score}).best,null);
assert.equal(searchCourses([0,7],[59,62],{minNotes:2,maxFret:5,stretch:3,score}).best,null);
assert.deepEqual(searchCourses([0,7],[60,62],{minNotes:2,maxFret:5,stretch:0,score}).best.notes,[60,67]);
const options={score:({prior,distinct,note,target})=>prior+(distinct?4:-3)-Math.abs(note-target)};
let comparisons=0;
// Small independent exhaustive oracle for all ascending three-voice assignments.
for(let base=0;base<12;base++) for(let shift=0;shift<12;shift++){
  const keys=[48,52,55,60,64,67].map(n=>n+base);
  const tones=pcs.map(n=>(n+base)%12);
  const targets=[48,52,55].map(n=>n+shift);
  const result=voiceEnsemble(tones,keys,targets,options);
  let best=-Infinity;
  for(const x of keys) for(const y of keys) for(const z of keys) if(x<y&&y<z) {
    const distinct=new Set([x%12,y%12,z%12]).size;
    best=Math.max(best,distinct*4-(3-distinct)*3-Math.abs(x-targets[0])-Math.abs(y-targets[1])-Math.abs(z-targets[2]));
  }
  assert.equal(result.best.score,best);
  assert.equal(result.truncated,false);
  comparisons++;
}
assert.equal(voiceEnsemble(pcs,[60],[60,64],options).best,null);
assert.equal(voiceEnsemble(pcs,[60,64],[60],{...options,width:1}).truncated,true);
assert.deepEqual(voiceEnsemble(pcs,[60,64],[60],options).best.missing,[4,7]);
const tries=(p,i)=>i===0?{notes:[60,64]}:{notes:[64,60],allowRepeat:true,repeatCost:9};
const picked=chooseParts(2,2,tries);
assert.deepEqual(picked.map(x=>x.attempt),[0,1]);
assert.equal(picked[1].score,-9);
assert.equal(chooseParts(2,1,tries),null);
assert.equal(chooseParts(1,2,()=>null),null);
const parts=Object.freeze([Object.freeze([48,52]),Object.freeze([52,60])]);
const stats=ensembleProfile(parts);
assert.deepEqual(stats,{keys:[48,52,52,60],sizes:[2,2],spans:[4,8],occupied:2,overlap:1,pcs:[0,4],gaps:[4,0,8]});
assert.equal(checkParts(parts,{unique:true}).reason,"duplicate");
assert.equal(checkParts(parts,{limits:[{max:1}]}).reason,"size");
assert.equal(checkParts(parts,{limits:[{span:3}]}).reason,"span");
assert.equal(checkParts(parts,{lo:50}).reason,"range");
assert.equal(checkParts(parts,{maxNotes:3}).reason,"total");
assert.equal(checkParts([[60],[]],{groups:[[1]]}).reason,"silent");
assert.deepEqual(checkParts(parts,{groups:[[0,1]]}),{ok:true,total:4});
const move=improveRegister(parts,{score:p=>p[1][0]-p[0][0],lo:40});
assert.deepEqual(move.parts,[[48,52],[64,72]]);
assert.equal(move.delta,12);
assert.equal(improveRegister(parts,{score:()=>null}),null);
const rows=[{notes:[60],score:10},{notes:[61],score:9},{notes:[72],score:8,group:"high"}];
const diverse={bonus:({distance,newGroup})=>Number(newGroup)+(distance??0)};
assert.deepEqual(rankVoicings(rows,diverse).map(x=>x.index),[0,2,1]);
assert.deepEqual(plain(api.rankVoicings(rows,diverse)),rankVoicings(rows,diverse));
assert.deepEqual(rankVoicings(rows).map(x=>x.index),[0,1,2]);
assert.equal(rankVoicings([{notes:[60],score:1,tie:2},{notes:[72],score:1,tie:1}])[0].index,1);
const data=JSON.parse('{"omission":[3,5,8],"lowBelow":49,"lowGap":5,"lowCost":2,"wideGap":22,"wideCost":1,"center":54,"radius":15,"edgeCost":1.5}');
const evaluated=evaluateVoicing(pcs,[[36,40],[72]],data);
assert.deepEqual(evaluated.missing,[7]);
assert.equal(evaluated.score,-23);
assert.deepEqual(evaluated.penalties.map(p=>p.kind),["omission","lowGap","wideGap","edge","edge"]);
assert.deepEqual(plain(api.evaluateVoicing(pcs,[[36,40],[72]],data)),evaluated);
assert.equal(evaluateVoicing(pcs,[[36,40,74]]).score,null);
assert.equal(evaluateVoicing(pcs,[[36,40,43]]).score,0);
for(const fail of [()=>evaluateVoicing(pcs,[]),()=>evaluateVoicing(pcs,[[60]],{omission:[0]}),()=>searchCourses(pcs,tuning,{score,limit:0}),()=>voiceEnsemble([0],[],[],options),
  ()=>voiceEnsemble([0],[60],[60],{score:()=>NaN}),()=>chooseParts(1,1,()=>({notes:[]})),
  ()=>checkParts(parts,{groups:[[2]]}),()=>rankVoicings([{notes:[-1],score:0}]),
  ()=>improveRegister(parts,{score:()=>Infinity})]) assert.throws(fail,RangeError);
console.log(comparisons,"ensemble comparisons, recovery, constraints and ranking OK");

for (const plan of [planEnsemble,api.planEnsemble]) {
  const input=[0,[0,4,7],[48,52,55,60,64,67],[48,55,64]];
  const a=plan(...input);
  assert.deepEqual(plain(a.best.notes),[48,55,64]);
  assert.equal(a.unfilled,0);
  assert.equal(a.mode,"search");
  assert.equal(plan(0,[0,12,4],[60,64],[60],{weights:[1,10,5]}).best.score,10);
  const b=plan(0,[0,4,7],[60,64,67],[60,64],{mode:"greedy",weights:[5,3,1],bass:2,bassBonus:8});
  assert.deepEqual(plain(b.best.notes),[60,67]);
  assert.deepEqual(plain(b.best.missing),[4]);
  const partial=plan(0,[0,4],[60],[60,64],{fallback:{}});
  assert.equal(partial.mode,"greedy");
  assert.equal(partial.unfilled,1);
  assert.equal(partial.best.score,null);
  const rescued=plan(0,[0,4],[60],[60,64],{fallback:{keys:[60,64],coverage:5}});
  assert.deepEqual(plain(rescued.best.notes),[60,64]);
  assert.equal(plan(0,[0],[],[60]).best,null);
  assert.equal(plan(...input,{width:1}).truncated,true);
  for (const opts of [{weights:[1]},{bass:3},{mode:"greedy",fallback:{}},
    {fallback:{targets:[]}},{fallback:{weights:[1]}},{repeat:-1},{width:513}])
    assert.throws(()=>plan(...input,opts),{name:"RangeError"});
}
const cli=fileURLToPath(new URL("./preferences.mjs",import.meta.url));
const request={version:"ostf.preferences/4",chord:{label:"C"},ensemble:{
  keys:[48,52,55,60,64,67],targets:[48,55,64],weights:[3,5,2]}};
const run=req=>spawnSync(process.execPath,[cli],{input:JSON.stringify(req),encoding:"utf8"});
const reply=run(request);
assert.equal(reply.status,0,reply.stdout);
const {result}=JSON.parse(reply.stdout);
assert.deepEqual(result.ensemble.best.notes,[48,55,64]);
assert.equal(result.ensemble.best.score,10);
assert.ok(result.scales.length&&result.selection);
assert.equal(run({...request,version:"ostf.preferences/3"}).status,1);
assert.equal(run({...request,ensemble:{...request.ensemble,fallback:{foo:1}}}).status,1);
const explicit=run({...request,chord:{root:{step:"C",alter:0},intervals:[0,12,4]}});
assert.equal(explicit.status,0,explicit.stdout);
console.log("Ensemble search, greedy fallback, embedded and JSON v4 checks passed");
