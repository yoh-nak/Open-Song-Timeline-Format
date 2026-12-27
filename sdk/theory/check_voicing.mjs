import assert from "node:assert/strict";
import {execFileSync} from "node:child_process";
import {fileURLToPath} from "node:url";
import {runInNewContext} from "node:vm";
import {chordShell,dropVoicing,toneDegree,voicingDistance,inspectVoicing} from "./scales.mjs";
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
