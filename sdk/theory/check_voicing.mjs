import assert from "node:assert/strict";
import {execFileSync,spawnSync} from "node:child_process";
import {fileURLToPath} from "node:url";
import {runInNewContext} from "node:vm";
import {checkVoicing,selectGrip} from "./voices.mjs";
import {placeMembers,planDrop,stackedDegrees,chordShell,dropVoicing,toneDegree,voicingDistance,inspectVoicing} from "./scales.mjs";
import {rankScaleNeighbors} from "./plan.mjs";
import {chordLabelView,parseSymbol} from "./chart.mjs";

const ctx={};
runInNewContext(execFileSync(process.execPath,[fileURLToPath(new URL("embed.mjs",import.meta.url))],{encoding:"utf8"}),ctx);
const api=ctx.ostfTheory;
const source=Object.freeze({label:"Dbopen",id:"lead"});
const aliases=Object.freeze({open:"maj7",simple:""});
assert.deepEqual(chordLabelView(source,aliases),{label:"Dbmaj7",id:"lead"});
assert.equal(api.chordLabelView(source,aliases).label,"Dbmaj7");
assert.equal(chordLabelView({label:"F#simple"},aliases).label,"F#");
for (const row of [{...source,root:{step:"D"}},{...source,intervals:[]},{label:"Cadd2"},{label:"Cconstructor"}])
  assert.equal(chordLabelView(row,aliases),row);
assert.deepEqual(parseSymbol("Cadd11").intervals,[0,4,5,7]);

const base=[0,4,7],choices=[[7,0,4],[11,4,7],[2,4,7],[4,7],[0,3,7]];
const rank=(options)=>rankScaleNeighbors(base,choices,options);
assert.deepEqual(rank().map(r=>r.index),[1,4,2]);
assert.deepEqual(rank({maxChanges:1,tieBreak:(a,b)=>b-a}).map(r=>r.index),[4,1,2]);
assert.deepEqual(rank({sameSize:false,includeExact:true}).map(r=>r.index),[0,3,1,4,2]);
assert.deepEqual(rank()[0],{index:1,shared:[4,7],outgoing:[0],incoming:[11],changes:1,closest:1});
assert.deepEqual(JSON.parse(JSON.stringify(api.rankScaleNeighbors(base,choices))),rank());
for (let i=0;i<12;i++) for(let j=0;j<12;j++){
  const [r]=rankScaleNeighbors([i],[[j]],{includeExact:true});
  assert.equal(r.closest,Math.min(Math.abs(i-j),12-Math.abs(i-j)));
}
assert.equal(toneDegree(15),2);
assert.equal(toneDegree(3),3);
assert.equal(toneDegree(6,"#11"),4);
assert.equal(toneDegree(8,"b13"),6);
assert.equal(toneDegree(9,"dim7"),7);
assert.equal(toneDegree(9,"6"),6);
assert.equal(voicingDistance([60,64,67],[60,67]),1);
assert.equal(voicingDistance([60,67],[60,64,67]),0);
const intervals=[0,4,7,10];
for(let root=0;root<12;root++) for(let i=0;i<4;i++){
  const notes=intervals.map((n,j)=>48+root+n+(j<i?12:0));
  const info=inspectVoicing(root,intervals,notes);
  assert.equal(info.position,["root","first","second","third"][i]);
  assert.equal(info.bass,intervals[i]);
  assert.deepEqual(info.missing,[]);
  assert.deepEqual(JSON.parse(JSON.stringify(api.inspectVoicing(root,intervals,notes))),info);
}
const partial=inspectVoicing(0,intervals,[70,64,76],{rootless:true});
assert.deepEqual(partial,{missing:[0,7],intentional:[0],constrained:[7],outside:[],span:12,
  bass:4,bassMidi:64,position:"member",rootOmitted:true,intentionalRootless:true});
assert.deepEqual(inspectVoicing(0,intervals,[64],{partial:true}).intentional,[0,7,10]);
assert.equal(inspectVoicing(0,intervals,[64,67],{tertian:false}).position,"member");
assert.equal(inspectVoicing(0,[0,3,6,9],[57,60],{degrees:[1,3,5,7]}).position,"third");
assert.equal(inspectVoicing(0,intervals,[59,60]).position,"nonChord");
assert.deepEqual(inspectVoicing(0,intervals,[59,60,71]).outside,[11]);
for(const fail of [()=>chordLabelView(source,{open:"?!"}),()=>rank({maxChanges:-1}),
  ()=>rankScaleNeighbors([0],[[0,0]]),()=>toneDegree(0.1),()=>inspectVoicing(0,[0,12],[60]),
  ()=>inspectVoicing(0,[0],[60],{degrees:[8]}),()=>voicingDistance([],[60]),
  ()=>voicingDistance([128],[60])]) assert.throws(fail,RangeError);
assert.deepEqual(chordShell([0,4,7,10,15]),[0,4,10]);
assert.deepEqual(chordShell([0,3,6,9],true),[0,3,9]);
assert.equal(chordShell([0,3,6,9]),null);
assert.equal(chordShell([0,7,10,15]),null);
const close=Object.freeze([60,64,67,71]);
assert.deepEqual(dropVoicing(close,2),[55,60,64,71]);
assert.deepEqual(dropVoicing(close,3),[52,60,67,71]);
assert.equal(dropVoicing([0,4,7,11],2),null);
assert.equal(dropVoicing([60,64,67,72],3),null);
assert.equal(dropVoicing([60,67,64,71],2),null);
assert.throws(()=>dropVoicing(close,4),RangeError);
console.log("144 circular distances, 48 inversions, aliases, omissions and embedded parity OK");

for (const engine of [{stackedDegrees,planDrop,checkVoicing,selectGrip,placeMembers},api]) {
  assert.deepEqual([...engine.placeMembers(0,[0,4,10],[47,54,59])],[48,52,58]);
  assert.equal(engine.placeMembers(0,[0,4],[48,52],{hi:1}),null);
  const grip=engine.selectGrip([0,4,7],[48,52,55],{starts:[0,1],maxFret:1,minimum:3});
  assert.equal(grip.best.start,0);
  assert.equal(grip.best.covered,3);
  assert.deepEqual(Array.from(grip.best.parts.flat()),[48,52,55]);
  assert.equal(engine.selectGrip([0],[49],{maxFret:0}).best,null);
  assert.throws(()=>engine.selectGrip([0],[48],{costs:{typo:1}}),{name:"RangeError"});
  const {stackedDegrees:stack,planDrop:drop,checkVoicing:check}=engine;
  assert.deepEqual([...stack(4,4)],[1,4,7,3]);
  assert.deepEqual([...stack(3,5)],[1,5,2]);
  assert.deepEqual([...stack(3,4,{first:6})],[6,2,5]);
  assert.throws(()=>stack(0,5),{name:"RangeError"});
  const keys=[40,43,48,52,55,58],tones=[0,4,7,10,14];
  const query={lo:48,hi:72,keys};
  const plan=drop(0,tones,2,query);
  assert.deepEqual([...plan.close],[48,52,55,58]);
  assert.deepEqual([...plan.notes],[43,48,52,58]);
  assert.deepEqual([...drop(0,tones,3,query).notes],[40,48,55,58]);
  assert.equal(drop(0,tones,2,{...query,bassMax:47}),null);
  assert.equal(drop(0,tones,2,{...query,keys:keys.slice(2)}),null);
  assert.equal(drop(0,[0,4,7],2,query),null);
  assert.equal(check(0,tones,[[48],[48]]).ok,true);
  assert.equal(check(0,tones,[[48],[48]],{constraints:{unique:true}}).reason,"duplicate");
  assert.equal(check(0,tones,[[48,48]]).reason,"duplicate");
  assert.equal(check(0,tones,[[49]]).reason,"outside");
  assert.equal(check(0,tones,[[48]],{keys:[60]}).reason,"unavailable");
  assert.equal(check(0,tones,[[48,52]],{technique:{capacity:1}}).reason,"technique");
  assert.equal(check(0,tones,[[48],[52]],{fretboard:{tuning:[48]}}).reason,"courses");
  assert.ok(check(0,tones,[[48],[52]],{fretboard:{tuning:[48],separate:true}}).ok);
  assert.throws(()=>drop(0,tones,1,query),{name:"RangeError"});
}
{
 const cli=fileURLToPath(new URL("./preferences.mjs",import.meta.url));
 const run=req=>spawnSync(process.execPath,[cli],{input:JSON.stringify(req),encoding:"utf8"});
 const request={version:"ostf.preferences/5",chord:{label:"C7"},
   drop:{voice:2,lo:48,keys:[43,48,52,55,58]},parts:[[43],[48,52,58]],
   playability:{constraints:{unique:true},technique:{capacity:3}}};
 const reply=run(request);
 assert.equal(reply.status,0,reply.stdout);
 const {result}=JSON.parse(reply.stdout);
 assert.deepEqual(result.drop.notes,[43,48,52,58]);
 assert.equal(result.playability.ok,true);
 const extra=run({...request,chord:{label:"C9"},grip:{tuning:[48,52,55],maxFret:0}});
 assert.equal(extra.status,0,extra.stdout);
 const extended=JSON.parse(extra.stdout).result;
 assert.deepEqual(extended.drop.notes,[43,48,52,58]);
 assert.equal(extended.grip.best.covered,3);
 assert.equal(run({...request,grip:{tuning:[48],costs:{typo:1}}}).status,1);
 const stacked=run({version:request.version,chord:{root:{step:"C"},intervals:[0,5,10,15]},stack:{step:4}});
 assert.deepEqual(JSON.parse(stacked.stdout).result.degrees,[1,4,7,3]);
 assert.equal(run({...request,version:"ostf.preferences/4"}).status,1);
 assert.equal(run({...request,stack:{step:4}}).status,1);
 assert.equal(run({...request,playability:{constraints:{limits:[{typo:5}]}}}).status,1);
}
console.log("Drop plans, stacked degrees, playable parts and JSON v5 passed");
