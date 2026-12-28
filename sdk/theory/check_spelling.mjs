import assert from "node:assert/strict";
import {execFileSync,spawnSync} from "node:child_process";
import {fileURLToPath} from "node:url";
import {runInNewContext} from "node:vm";
import {chordCatalog,harmonizeScale,chordMembers,chordDegreeLabel,scaleDegreeLabel,readPitch,scaleIds,scaleNotes,spellDegree,scalePattern,stackScale,modeTonics} from "./scales.mjs";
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

for (const lib of [{harmonizeScale,chordMembers,chordDegreeLabel,scaleDegreeLabel},api]) {
  const {harmonizeScale:h,chordMembers:m,chordDegreeLabel:c,scaleDegreeLabel:s}=lib;
  assert.deepEqual(Array.from(h(major),row=>row.suffix),["","m","m","","","m","dim"]);
  assert.deepEqual(Array.from(h(major,4),row=>row.suffix),["maj7","m7","m7","maj7","7","m7","m7b5"]);
  assert.equal(h([0,1,2,3,4,5,6])[0].suffix,null);
  assert.equal(c(3,"7#9"),"#9");
  assert.equal(c(6,"7b5#11"),"#11");
  assert.equal(c(9,"dim7"),"bb7");
  assert.equal(c(5,"7sus4",{extended:true}),"4");
  assert.equal(c(9,"6/9",{extended:true}),"6");
  assert.equal(c(3,"m",{tension:true}),"#9");
  assert.equal(s(6,[0,3,5,6,7,10],{overrides:{6:"b5"}}),"b5");
  assert.equal(s(1,major),null);
  assert.throws(()=>s(6,[0,6],{overrides:{6:"b3"}}),{name:"RangeError"});
  assert.throws(()=>m(0,[0,4,7],{required:[10]}),{name:"RangeError"});
  const result=m(11,[0,4,7],{added:[14,2],rootless:true,bass:5});
  assert.deepEqual(Array.from(result.required),[4,7,2]);
  assert.deepEqual(Array.from(result.pcs),[11,3,6,1,5]);
}
{
 const run=req=>spawnSync(process.execPath,[fileURLToPath(new URL("./preferences.mjs",import.meta.url))],
   {input:JSON.stringify(req),encoding:"utf8"});
 const query={version:"ostf.preferences/6",chord:{label:"C7"},members:{added:[6],bass:4},
   harmonization:{tonic:"F",intervals:major,size:4}};
 const reply=run(query);
 assert.equal(reply.status,0,reply.stdout);
 const {result}=JSON.parse(reply.stdout);
 assert.deepEqual(result.members.labels,["1","3","5","b7","#11"]);
 assert.deepEqual(result.harmonization.map(x=>x.label),["Fmaj7","Gm7","Am7","Bbmaj7","C7","Dm7","Em7b5"]);
 assert.equal(run({...query,version:"ostf.preferences/5"}).status,1);
 assert.equal(run({...query,harmonization:{...query.harmonization,size:5}}).status,1);
 assert.equal(run({...query,members:{wrong:true}}).status,1);
}
console.log("Chord and scale degree names, harmonization and JSON v6 passed");

const patterns=[{quality:"M",intervals:[0,4,7]},{quality:"sus",intervals:[0,5,7]}];
for(const catalog of [chordCatalog,api.chordCatalog]){
  const inside=catalog(major,patterns,{filter:"inside"});
  const outside=catalog(major,patterns,{filter:"outside"});
  assert.equal(inside.length+outside.length,24);
  assert(inside.some(x=>x.quality==="sus"));
  assert(outside.every(x=>x.outside.length));
  const rows=catalog([7,9,11,0,2,4,6],patterns,{filter:"stacked",order:"degree"});
  assert.deepEqual(Array.from(rows,x=>x.root),[7,0,2]);
  assert.equal(catalog(major,patterns,{order:"quality"})[11].quality,"M");
  assert.throws(()=>catalog(major,patterns.concat(patterns)),{name:"RangeError"});
  assert.throws(()=>catalog([0,0],patterns),{name:"RangeError"});
  assert.throws(()=>catalog(major,patterns,{filter:"unknown"}),{name:"RangeError"});
}
{
  const query={version:"ostf.preferences/7",chord:{label:"C7"},
    catalog:{pcs:major,patterns,filter:"stacked"},
    played:{frets:[null,3,2,0,1,0],tuning:[40,45,50,55,59,64]}};
  const run=req=>spawnSync(process.execPath,[fileURLToPath(new URL("./preferences.mjs",import.meta.url))],
    {input:JSON.stringify(req),encoding:"utf8"});
  const reply=run(query);
  assert.equal(reply.status,0,reply.stdout);
  const {result}=JSON.parse(reply.stdout);
  assert.deepEqual(result.catalog.map(x=>x.root),[0,5,7]);
  assert.deepEqual(result.played.missing,[10]);
  assert.deepEqual(JSON.parse(run({...query,members:{added:[6]}}).stdout).result.played.missing,[10,6]);
  assert.equal(run({...query,version:"ostf.preferences/6"}).status,1);
  assert.equal(run({...query,catalog:{pcs:major,patterns:[{...patterns[0],extra:0}]}}).status,1);
  assert.equal(run({...query,played:{frets:[0],tuning:[]}}).status,1);
}
console.log("Catalog filters, ordering and JSON v7 passed");
