import assert from "node:assert/strict";
import {execFileSync,spawnSync} from "node:child_process";
import {fileURLToPath} from "node:url";
import {runInNewContext} from "node:vm";
import {scoreScaleFit} from "./plan.mjs";
import {resolveChord} from "./chart.mjs";
import {scoreVoicing} from "./voices.mjs";

const js=execFileSync(process.execPath,[fileURLToPath(new URL("./embed.mjs",import.meta.url))],{encoding:"utf8"});
const embedded=runInNewContext(js+"\nostfTheory");
for (const api of [{resolveChord,scoreVoicing,scoreScaleFit},embedded]) {
  const resolve=api.resolveChord,score=api.scoreVoicing;
  const equal=(a,b)=>assert.deepEqual(JSON.parse(JSON.stringify(a)),b);
  const fit=api.scoreScaleFit;
  const key=[0,2,4,5,7,9,11],estimate=[0,2,3,5,7,8,10];
  const options={key,estimate,weight:12,outsideCost:0.5,estimateFactor:0.25};
  equal(fit([0,3,7],options),{source:"key",inside:2,outside:1,fit:2,raw:2,bonus:2});
  assert.equal(fit([0,3,7],{...options,key:null}).fit,3);
  assert.equal(fit([0],{base:1.65,maximum:1.52,decimals:1}).bonus,1.5);
  assert.equal(fit([0],{estimate}).fit,0);
  assert.throws(()=>fit([0,0]),{name:"RangeError"});
  assert.throws(()=>fit([0],{estimateFactor:2}),{name:"RangeError"});
  const aliases={tri:"",rich:"maj7"};
  const copy=Object.freeze({label:"Dbrich"});
  const view=resolve(copy,{aliases});
  assert.equal(view.label,copy.label);
  assert.equal(view.resolvedLabel,"Dbmaj7");
  equal(view.profile.pcs,[1,5,8,0]);
  const authored=resolve({...copy,root:"F#",intervals:[0,3,7]},{aliases});
  assert.equal(authored.authored,true);
  equal(authored.profile.pcs,[6,9,1]);
  for (const row of [{label:"?"},{label:"C",intervals:[]},{label:"C",root:"D"},
    {root:"F###",intervals:[0,4,7]},{label:"Dbrich",root:"C",intervals:null}])
    assert.equal(resolve(row,{aliases,maxAlter:2}).supported,false);
  assert.equal(resolve({label:"G7alt"}).altered,true);
  assert.throws(()=>resolve({label:"C"},{maxAlter:7}),{name:"RangeError"});
  const rules=[{metric:"root",weight:2},{metric:"third",weight:5},
    {metric:"crossed",weight:-8},{metric:"low",mode:"shortfall",at:55,weight:-2},
    {metric:"notes",mode:"distance",at:3,weight:-1},{metric:"notes",mode:"min",at:2,weight:3,requireBoth:true},
    {metric:"span",mode:"max",at:12,weight:1},{metric:"overlap",mode:"excess",at:0,weight:-4}];
  for (let root=0;root<12;root++) for (let x=48;x<60;x++) for (let y=48;y<72;y++) {
    const tones=[(x-root)%12,(y-root)%12];
    const expected=2*Number(tones.includes(0))+5*Number(tones.some(n=>n===3||n===4))
      -8*Number(x>y)-2*Math.max(0,55-Math.min(x,y))-1+3+Number(Math.abs(x-y)<=12)-4*Number(x===y);
    const result=score([[x],[y]],{root,rules});
    assert.equal(result.score,expected);
    assert.equal(result.terms.reduce((s,t)=>s+t.amount,0),expected);
  }
  const omission=Array(12).fill(0);
  omission[7]=4;
  const r=score([[60,64],[]],{base:5,constrained:[7],intentional:[10],omission,
    rules:[{metric:"first",weight:10,requireBoth:true}]});
  equal(r.terms,[{kind:"omission",index:7,amount:-4}]);
  assert.equal(r.score,1);
  assert.equal(score([[]],{rules}).score,null);
  for(const opts of [{rules:[{metric:"constructor",weight:1}]},{rules:[{metric:"notes",weight:Infinity}]},
    {rules:[{metric:"low",weight:2,mode:"unknown"}]},{intentional:[0]},{constrained:[2,2]},{root:12}])
    assert.throws(()=>score([[60]],opts),{name:"RangeError"});
}
console.log("Chord resolution and 3456 preference comparisons per module and embedded build passed");
const cli=fileURLToPath(new URL("./preferences.mjs",import.meta.url));
const request={version:"ostf.preferences/1",chord:{label:"G7"},next:{label:"Cm"},scaleFit:{key:[0,2,3,5,7,8,11]},
  parts:[[55],[59,65]],preferences:{rules:[{metric:"third",weight:5}]}};
function run(input,status) {
  const child=spawnSync(process.execPath,[cli],{input,encoding:"utf8"});
  assert.equal(child.status,status,child.stderr);
  return JSON.parse(child.stdout);
}
const {result}=run(JSON.stringify(request),0);
assert.equal(result.scales[0].id,"phrygian_dominant");
assert.equal(result.scales[0].fit.inside,7);
assert.equal(result.evaluation.score,5);
assert.deepEqual(result.structure.constrained,[7]);
assert.equal(run(JSON.stringify({...request,parts:undefined,preferences:undefined}),0).result.view.profile.base,7);
for(const input of ["{"," ".repeat(65537),...[{version:"invalid"},{parts:[]},{path:"file"},
  {chord:{label:"?"}},{preferences:{root:4}},{preferences:{rules:[{metric:"notes",weight:2,code:"x"}]}}]
  .map(patch=>JSON.stringify({...request,...patch}))]) assert.ok(run(input,1).error);
console.log("Read-only JSON chord, scale and preference requests passed");
