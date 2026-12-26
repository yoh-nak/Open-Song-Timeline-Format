import assert from "node:assert/strict";
import {scaleIds, scaleNotes, voiceLeading, recommend, chartContext} from "./scales.mjs";
import {analyzeChart} from "./chart.mjs";

const pitch = (step,alter=0) => ({step,alter});
const major = [0,4,7], minor = [0,3,7], seventh = [0,4,7,10];
const c = {root:pitch("C"),intervals:major};
const g7 = {root:pitch("G"),intervals:seventh};
const cm = {...c,intervals:minor};
const key = {state:"tonal",tonic:c.root,mode:"major"};
assert.equal(scaleIds.length,24);
for (const id of scaleIds) {
  for (const step of "CDEFGAB") for (const alter of [-1,0,1]) {
    const notes = scaleNotes(id,pitch(step,alter),c);
    assert.equal(notes.length,new Set(notes.map(n=>n.pc)).size);
    assert.ok(notes.every(n=>n.pc>=0 && n.pc<12));
  }
}
assert.deepEqual(scaleNotes("locrian_2",c.root,c).map(x=>x.pc),[0,2,3,5,6,8,10]);
assert.equal(scaleNotes("ionian",c.root,c)[3].role,"Sustain caution");
assert.equal(scaleNotes("bebop_major",c.root,c)[5].role,"Passing tone");
assert.equal(scaleNotes("lydian",pitch("F",1),c)[3].name,"B#");
assert.deepEqual(voiceLeading(g7,c),[{from:"B",to:"C",step:1},{from:"F",to:"E",step:-1}]);
assert.equal(recommend(g7,{next:cm})[0].id,"phrygian_dominant");
assert.equal(recommend(g7,{next:c,key})[0].id,"mixolydian");
assert.ok(recommend(g7,{next:c,key}).some(s=>s.id==="song_mode" && s.root===0));
assert.throws(()=>scaleNotes("missing",c.root,c));
assert.throws(()=>recommend(c,{melody:[12]}));
const progression=[c,{root:pitch("F"),intervals:major},g7,c];
const positions=[0,480,960,1440];
const {estimates}=chartContext(progression,positions);
assert.equal(estimates[3].root,0);
assert.equal(estimates[3].mode,"major");
assert.equal(chartContext(progression,positions,[{start:960,duration:960}]).estimates[3],null);
const blues=Array.from("CCFFCCGG",s=>({root:pitch(s),intervals:seventh}));
assert.deepEqual(chartContext(blues,blues.map((_,i)=>i*480)).bluesTonic,c.root);
const chord=(label,i)=>({id:"h"+i,label,start:i*480,duration:480});
const score={format:"OSTF",version:"6.0.0",song:{key,melodyTrackIds:["lead"]},
  timeline:{keyChanges:[{at:600,key:{...key,mode:"minor"}}]},
  harmony:{chords:["G7","C","Cm"].map(chord)},
  tracks:[{id:"lead",clips:[{start:100,notes:[
    {pitch:61,start:300,duration:120},{pitch:62,start:300,duration:120,enabled:false},
    {pitch:63,start:300,duration:120,pitchRole:"fixedTrigger"}]}]}]};
const before=JSON.stringify(score);
const rows=analyzeChart(score);
assert.equal(JSON.stringify(score),before);
assert.deepEqual(rows.map(r=>r.melody),[[1],[1],[]]);
assert.deepEqual(rows[1].keyChanges,[600]);
assert.equal(rows[2].estimate,null);
assert.ok(rows[0].candidates.find(s=>s.id==="mixolydian").melOutside.includes(1));
score.harmony.chords[1].start=479;
assert.throws(()=>analyzeChart(score),/overlapping/);
score.harmony.chords[1].start=480;
score.harmony.chords[1].label="C???";
assert.throws(()=>analyzeChart(score),/Unsupported/);
console.log("24 scales, spelling, chord motion, key, melody, chart boundaries OK");
import {parseSymbol} from "./chart.mjs";
assert.deepEqual(parseSymbol("D♭7(b9,#11)/F").intervals,[0,1,4,6,7,10]);
assert.deepEqual(parseSymbol("F#m7b5").intervals,[0,3,6,10]);
assert.deepEqual(parseSymbol("C6/9").intervals,[0,2,4,7,9]);
assert.equal(recommend(parseSymbol("G7alt"))[0].id,"altered");
assert.throws(()=>parseSymbol("H7"));
