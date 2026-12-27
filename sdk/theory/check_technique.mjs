import assert from "node:assert/strict";
import {execFileSync} from "node:child_process";
import {fileURLToPath} from "node:url";
import {runInNewContext} from "node:vm";
import * as api from "./voices.mjs";
const js=execFileSync(process.execPath,[fileURLToPath(new URL("./embed.mjs",import.meta.url))],{encoding:"utf8"});
const embedded=runInNewContext(js+"\nostfTheory");
for(const lib of [api,embedded]){
  const {techniqueCapacity,inspectTechnique,allocateHands,allocateStrikes,routeParts,selectVoicing}=lib;
  const equal=(a,b)=>assert.deepEqual(JSON.parse(JSON.stringify(a)),b);
  for(let mask=0;mask<16;mask++){
    const parts=Array.from({length:4},(_,i)=>mask&(1<<i)?[60]:[]);
    for(const [hand,wanted] of [["left",5],["right",10],["both",15],["any",mask]]){
      assert.equal(inspectTechnique(parts,{pairs:2,hand}).ok,mask===wanted);
    }
  }
  equal(techniqueCapacity(2,4,{independent:true,target:3}),{notes:8,lines:2,reason:"lines"});
  assert.equal(techniqueCapacity(3,2,{ceiling:4,target:5}).reason,"notes");
  assert.equal(inspectTechnique([[60,60],[]],{independent:true,target:2}).reason,"lines");
  assert.equal(inspectTechnique([[60],[60]],{independent:true,target:2}).ok,true);
  assert.equal(inspectTechnique([[40,60],[40,41,42]],{capacity:2,span:19}).reason,"capacity");
  assert.equal(inspectTechnique([[40,60]],{span:19}).reason,"span");
  assert.equal(inspectTechnique([[60],[],[64]],{independent:true,count:2,target:2}).reason,"lines");
  const src=[[64,60,60],[67]];
  equal(routeParts(src,[{sources:[0],capacity:2}]),{parts:null,dropped:[{index:0,notes:[60]}]});
  equal(routeParts(src,[{sources:[0,1],merge:true,capacity:2}],{truncate:true,size:2}),
    {parts:[[60,64],[]],dropped:[{index:0,notes:[67]}]});
  equal(allocateHands(src,1,"right",{contains:()=>true}),[[],[60,64,67]]);
  assert.equal(allocateHands(src,1,"left",{contains:()=>false}),null);
  equal(src,[[64,60,60],[67]]);
  equal(allocateStrikes([67,60,64,64],2,2),[[60,67],[64]]);
  equal(allocateStrikes([67,60,64],2,2,{size:3,alternate:false}),[[60,64],[67],[]]);
  assert.equal(allocateStrikes([60,64,67],2,1),null);
  const result=selectVoicing([()=>null,()=>[[]],()=>src,()=>assert.fail()],x=>x[0].length>0);
  assert.equal(result.parts,src);
  assert.equal(result.index,2);
  assert.equal(selectVoicing([],()=>true),null);
  for(const fail of [()=>routeParts(src,[{sources:[2]}]),()=>allocateStrikes([128],1,1),
    ()=>techniqueCapacity(0,1),()=>inspectTechnique(src,{pairs:2}),()=>selectVoicing([1],()=>true)])
    assert.throws(fail,{name:"RangeError"});
}
console.log("Technique policies passed in module and embedded builds");
