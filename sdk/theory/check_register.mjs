import assert from "node:assert/strict";
import {execFileSync} from "node:child_process";
import {fileURLToPath} from "node:url";
import {runInNewContext} from "node:vm";
import {spellMidi,writtenOctave,indexPitchRange,placeChordTone,patternClasses,degreeLabel} from "./scales.mjs";
import {selectScalePattern} from "./plan.mjs";

const ctx={};
runInNewContext(execFileSync(process.execPath,[fileURLToPath(new URL("embed.mjs",import.meta.url))],{encoding:"utf8"}),ctx);
const api=ctx.ostfTheory;
let checked=0;
for(let n=0;n<128;n++) for(const flats of [true,false]){
  for(const [semitones,letterSteps] of [[0,0],[2,1],[7,4],[9,5],[14,8],[21,12],[-24,-14],[-12,-7],[12,7]]){
    const settings={flats,semitones,letterSteps};
    const p=spellMidi(n,settings);
    assert.equal(api.spellMidi(n,settings).name,p.name);
    assert.equal(12*(p.octave+1)+"C D EF G A B".indexOf(p.step)+p.alter,n+semitones);
    if (n+semitones>=0 && n+semitones<=127)
      assert.equal(writtenOctave(n+semitones,p.name.replace(/-?[0-9]+$/,"")),p.octave);
    checked++;
  }
}
assert.equal(spellMidi(60,{root:"B#",intervals:[0]}).name,"B#3");
assert.equal(spellMidi(59,{root:"Cb",intervals:[0]}).name,"Cb4");
assert.equal(spellMidi(69,{root:"C",intervals:[0,3,6,9],degrees:[1,3,5,7]}).name,"Bbb4");
assert.equal(spellMidi(60,{semitones:-12}).name,"C3");
assert.equal(writtenOctave(60,"B#"),3);
assert.equal(writtenOctave(62,"Cx"),4);
assert.equal(degreeLabel(9,6),"bb7");
const mask=[1,0,1,1,0];
const range=indexPitchRange(59,64,{offset:60,mask});
mask[1]=1;
assert.deepEqual(range.keys,[60,62,63]);
assert.ok(range.inBounds(61)&&!range.contains(61));
assert.equal(indexPitchRange(21,108).keys.length,88);
assert.equal(indexPitchRange(21,108,{mask:[]}).lo,null);
assert.equal(placeChordTone(0,[0],61,{allowed:range.contains}).note,60);
assert.equal(placeChordTone(0,[0],61,{used:[60],allowed:range.contains}),null);
assert.equal(placeChordTone(0,[0,4],60,{preferred:1,tolerance:5}).note,64);
assert.equal(placeChordTone(0,[0,4],60,{preferred:1,tolerance:2}).note,60);
assert.equal(placeChordTone(0,[0,4],60,{preferred:1,changeCost:5}).note,64);
assert.equal(placeChordTone(0,[0],66).note,60);
assert.equal(placeChordTone(0,[0],60,{penalty:n=>n<70?20:0}).note,72);
for(let root=0;root<12;root++) for(let target=0;target<128;target++) {
  const result=placeChordTone(root,[0,3,7],target,{lo:35,hi:75,used:[48,51]});
  const choices=[];
  for(const interval of [0,3,7]) for(let n=35;n<=75;n++)
    if(n!==48&&n!==51&&(n-root-interval)%12===0) choices.push(n);
  choices.sort((a,b)=>Math.abs(a-target)-Math.abs(b-target));
  assert.equal(result.note,choices[0]);
}
const patterns={major:[0,2,4,5,7,9,11],dominant:[0,2,4,5,7,9,10],pent:[0,2,4,7,9]};
const rules=[{all:[4],any:[0,2],none:[11],prefer:["pent"]}];
const pcs=patternClasses(0,[0,4,7,12]);
assert.deepEqual(pcs,[0,4,7]);
assert.deepEqual(patternClasses(11,[0,4,7],0),[11,3,6,0]);
assert.equal(selectScalePattern(pcs,patterns),"major");
assert.equal(selectScalePattern(pcs,patterns,{rules}),"pent");
assert.equal(selectScalePattern(pcs,patterns,{rules,bass:10}),"dominant");
assert.equal(api.selectScalePattern(pcs,patterns,{rules,bass:10}),"dominant");
assert.equal(selectScalePattern(pcs,patterns,{bass:1}),null);
for(const fail of [()=>writtenOctave(60,"C#"),()=>spellMidi(128),()=>spellMidi(60,{semitones:2}),
  ()=>indexPitchRange(3,2),()=>indexPitchRange(0,100,{mask:[2]}),()=>degreeLabel(0,7),
  ()=>placeChordTone(0,[0],60,{penalty:()=>-1}),()=>selectScalePattern(pcs,patterns,{order:["constructor"]})])
  assert.throws(fail,RangeError);
console.log(checked,"written pitches, 1536 placements, masks, bass and pattern rules OK");
