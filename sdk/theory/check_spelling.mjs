import assert from "node:assert/strict";
import {execFileSync} from "node:child_process";
import {fileURLToPath} from "node:url";
import {runInNewContext} from "node:vm";
import {readPitch,scaleIds,scaleNotes,spellDegree,scalePattern,stackScale,modeTonics} from "./scales.mjs";
import {matchScale,savedScaleInfo} from "./plan.mjs";

const ctx={};
runInNewContext(execFileSync(process.execPath,[fileURLToPath(new URL("embed.mjs",import.meta.url))],{encoding:"utf8"}),ctx);
const api=ctx.ostfTheory;
for (const [value,name] of [["c♯","C#"],["E♭","Eb"],["Dx","D##"],["B\u{1D12B}","Bbb"],["G\u{1D12A}","G##"]]) {
  assert.equal(readPitch(value).name,name);
  assert.equal(api.readPitch(value).name,name);
}
assert.equal(spellDegree("G##","7"),"G#");
assert.equal(spellDegree("G##","7",11,6),"F###");
assert.equal(spellDegree("B","♭9"),"C");
assert.equal(spellDegree("C","3",3),"Eb");
let count=0;
for (const step of "CDEFGAB") for(let alter=-2;alter<=2;alter++) for(const id of scaleIds) {
  const root={step,alter};
  const pattern=scalePattern(id);
  const notes=scaleNotes(id,root,{root,intervals:[0,4,7]});
  assert.deepEqual(pattern.intervals,notes.map(n=>n.interval));
  notes.forEach(({degree,pc,name},i)=>{
    assert.equal(degree,pattern.degrees[i]);
    assert.equal(spellDegree(root,degree),name);
    assert.equal(api.spellDegree(root,degree),name);
    assert.equal(readPitch(name).pc,pc);
    count++;
  });
}
const major=[0,2,4,5,7,9,11];
scalePattern("ionian").intervals.pop();
assert.deepEqual(scalePattern("ionian").intervals,major);
assert.deepEqual(modeTonics("Eb",major,1),["Db","Eb","F","Gb","Ab","Bb","C"]);
assert.deepEqual(stackScale(major,4)[6],{indices:[6,1,3,5],offsets:[11,14,17,21]});
const c={id:"c",start:4,duration:8};
const e={...c,id:"e",tonic:{step:"C"},intervals:[12,4,-5,0]};
const candidates=[{pcs:[7,0,4]},{pcs:[0,4]},{pcs:[4,7,0]}];
const match={root:0,pcs:[0,4,7],indices:[0,2]};
assert.deepEqual(matchScale(e,candidates),match);
const foreign={...e,id:"other",targets:[{type:"chord",id:"b"}]};
const entries=[foreign,{...e,targets:[...foreign.targets,{type:"chord",id:"c"}]}];
const expected={status:"exact",indices:[1],match,protected:true};
assert.deepEqual(savedScaleInfo(c,entries,candidates),expected);
assert.deepEqual(JSON.parse(JSON.stringify(api.savedScaleInfo(c,entries,candidates))),expected);
assert.equal(savedScaleInfo(c,[foreign,{...e,start:12}]).status,"none");
assert.equal(savedScaleInfo(c,[{...e,start:3}]).status,"overlap");
assert.equal(savedScaleInfo(c,[e,{...e,id:"b"}]).status,"overlap");
const direction={...c,type:"improvisation"};
assert.equal(savedScaleInfo(c,[direction],[],"t").status,"custom");
const source={type:"explicitScale",scale:e};
assert.deepEqual(savedScaleInfo(c,[foreign,{...direction,parameters:{pitchSource:source}}],candidates,"t"),
  {...expected,protected:false});
for(const fail of [()=>readPitch("Db4"),()=>readPitch("D#b"),()=>readPitch("F####"),
  ()=>spellDegree("C",0),()=>spellDegree("C",2,1.5),()=>scalePattern("constructor"),
  ()=>stackScale([0,1,2,3,4,4,6]),()=>stackScale(major,5),()=>modeTonics("C",major,7),
  ()=>matchScale(e,[{pcs:[0,0]}]),()=>savedScaleInfo(c,[e,e])]) assert.throws(fail,RangeError);
console.log("Pitch spellings checked:",count,"and assignment scope, mode and stack cases passed");
