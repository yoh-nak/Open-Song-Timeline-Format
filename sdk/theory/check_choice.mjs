import assert from "node:assert/strict";
import {execFileSync,spawnSync} from "node:child_process";
import {fileURLToPath} from "node:url";
import {runInNewContext} from "node:vm";
import * as plan from "./plan.mjs";

const js=execFileSync(process.execPath,[fileURLToPath(new URL("./embed.mjs",import.meta.url))],{encoding:"utf8"});
const embedded=runInNewContext(js+"\nostfTheory");
const row=(id,pcs)=>({id,pcs,missing:[],extra:[],melOutside:[]});
const a=row("ionian",[0,4,7]),b=row("lydian",[7,4,0]),c=row("minor_pent",[0,3,7]);
const items=[a,b,c],saved=row("saved",[0,1,4,7]);
const snapshot=JSON.stringify(items);
for (const {reviewScaleChoice:review,selectScaleComparison:select,scaleRoles} of [plan,embedded]) {
  const eq=(x,y)=>assert.deepEqual(JSON.parse(JSON.stringify(x)),y);
  eq(select([]),{source:"none",index:null,contrast:null,difference:null});
  assert.equal(select([a,b]).contrast,null);
  eq(select(items,{pinned:b.id,saved}),{source:"pinned",index:1,contrast:2,
    difference:{added:[3],common:[0,7],removed:[4]}});
  assert.equal(select(items,{pinned:"old",saved}).source,"saved");
  assert.equal(select(items,{saved,selected:saved.id,preferred:[2]}).index,2);
  assert.equal(select([{...a,missing:[3]},b],{preferred:[0,1]}).index,1);
  assert.equal(select(items,{selected:a.id}).index,0);
  eq(scaleRoles("bebop_major"),["phrase","passing"]);
  eq(scaleRoles("blues"),["phrase","color"]);
  eq(scaleRoles("lydian"),["harmony","modal"]);
  eq(scaleRoles("song_mode"),["phrase","key"]);
  assert.equal(review(null).reason,"unsupported");
  assert.equal(review(null,{intervals:[0,4,7]}).reason,"no-scale");
  for (let mask=0;mask<256;mask++) {
    const intervals=mask&1?[0,3,7]:[0,7],authoredKey=!!(mask&2),keyChange=!!(mask&4);
    const scale={...c,missing:mask&8?[0]:[],extra:mask&16?[4]:[],melOutside:mask&32?[1]:[]};
    const result=review(scale,{intervals,authoredKey,keyChange,performance:!!(mask&64),allowExpressive:!!(mask&128)});
    assert.equal(result.tentative,(mask&3)===0);
    assert.equal(result.stable,(mask&3)===3);
    assert.equal(result.fit,(mask&56)===0);
    assert.equal(result.expressive,(mask&240)===192);
    assert.equal(result.reason,mask&4?"key-change":!(mask&3)?"ambiguous":mask&32?"melody":
      mask&24?"chord":(mask&3)===3?"clear":"provisional");
  }
  for (const fn of [()=>select([a,a]),()=>select([a],{preferred:[1]}),()=>select([a],{saved:{id:"x",pcs:[]}}),
    ()=>review({...a,missing:[12]}),()=>review(a,{intervals:[]}),()=>review(a,{authoredKey:1}),()=>scaleRoles("")])
    assert.throws(fn,{name:"RangeError"});
}
assert.equal(JSON.stringify(items),snapshot);
const cli=fileURLToPath(new URL("./preferences.mjs",import.meta.url));
const run=input=>spawnSync(process.execPath,[cli],{input:JSON.stringify(input),encoding:"utf8"});
const req={version:"ostf.preferences/3",chord:{label:"C5"},review:{saved:{id:saved.id,pcs:saved.pcs}}};
const output=run(req);
assert.equal(output.status,0,output.stdout);
const {result}=JSON.parse(output.stdout);
assert.equal(result.selection.source,"saved");
assert.ok(result.scales.length&&result.scales.every(s=>s.review.tentative));
assert.equal(run({...req,review:{allow:true}}).status,1);
assert.equal(run({...req,version:"ostf.preferences/2"}).status,1);
console.log("256 review combinations per build, reference precedence and JSON v3 passed");
