import assert from "node:assert/strict";
import {execFileSync} from "node:child_process";
import {fileURLToPath} from "node:url";
import {runInNewContext} from "node:vm";
import {diatonicChords} from "./scales.mjs";
import {groupChordContexts,indexHarmony,parseSymbol} from "./chart.mjs";
import {planScaleRange,subtractRanges,inspectScaleRange,scaleConnection,
        indexNoteEvidence,scaleFocus,reviewScales} from "./plan.mjs";

const window={start:10,end:90};
const span=(start,end)=>({start,end});
const entries=[{id:"main",start:0,duration:100,locked:false},
               {id:"hold",start:30,duration:10,locked:true},
               {id:"hold2",start:35,duration:10,locked:true}];
const source=JSON.stringify(entries);
const layout=planScaleRange(window,entries,"replace");
assert.deepEqual(layout.writable,[span(10,30),span(45,90)]);
assert.deepEqual(layout.retained,[{id:"main",pieces:[span(0,10),span(30,45),span(90,100)]}]);
assert.equal(layout.protectedTicks,15);
assert.equal(layout.writtenTicks,65);
assert.equal(planScaleRange(window,entries).writtenTicks,0);
assert.equal(JSON.stringify(entries),source);
assert.throws(()=>planScaleRange(window,[{id:"x",start:0,duration:10}]),RangeError);
assert.throws(()=>planScaleRange(window,[entries[0],entries[0]]),RangeError);
assert.throws(()=>subtractRanges(span(0,1),[span(5,5)]),RangeError);
assert.deepEqual(subtractRanges(window,[span(0,10),span(90,100)]),[window]);
for (let seed=0;seed<256;seed++) {
  const ranges=Array.from({length:6},(_,i)=>({id:String(i),start:(seed*(i+1)+i*7)%22,
    duration:1+(seed+i)%9,locked:!!(seed&(1<<i))}));
  for (const mode of ["fill","replace"]) {
    const x=planScaleRange(span(3,20),ranges,mode);
    for(let t=0;t<32;t++) {
      const contains=r=>r.start<=t && t<r.end;
      const expected=t>=3 && t<20 && !ranges.some(r=>r.start<=t&&t<r.start+r.duration&&(mode==="fill"||r.locked));
      assert.equal(x.writable.some(contains),expected);
      for (const r of ranges) {
        const pieces=x.retained.find(k=>k.id===r.id)?.pieces??[span(r.start,r.start+r.duration)];
        assert.equal(pieces.some(contains),r.start<=t && t<r.start+r.duration && !expected);
      }
    }
  }
}

const chords=["G7","C","N.C.","G7","C","N.C.","D5"].map((label,i)=>({label,id:String(i),start:i*10,duration:10}));
const lanes={tracks:[],harmony:{chords}};
const index=indexHarmony(lanes);
const groups=groupChordContexts(chords,index.keyAt);
assert.deepEqual(groups.repeated.map(g=>g.ids),[["1","4"]]);
const key={mode:"major",tonic:{step:"C"}};
assert.equal(groupChordContexts(chords,t=>t<30?key:null).repeated.length,0);
assert.throws(()=>groupChordContexts([chords[0],chords[0]],index.keyAt));
const summary=inspectScaleRange(index,span(10,61),[0,7]);
assert.equal(summary[0].id,"1");
assert.deepEqual(summary[0].missing,[4]);
assert.equal(summary[1].issue,"unsupported");
assert.equal(summary.at(-1).issue,"open");
assert.equal(summary.at(-1).end,61);
const view=reviewScales(lanes,{strategy:"tension"});
const first=view.candidates("0").ranked[0], next=view.candidates("1").choice;
const edge=scaleConnection(parseSymbol("G7"),first.scale,parseSymbol("C"),next,"tension");
assert.equal(edge.total,first.right);
assert.equal(edge.dominant,true);
assert.equal(scaleFocus({id:"blues",pcs:[0,3,5,6,7,10]},"performance").bonus,17);
assert.throws(()=>scaleFocus(first.scale,"bad"));
assert.throws(()=>inspectScaleRange(index,window,[0,0]));

const gates=[[0,15,60,"a"],[15,20,61,"a"],[20,40,62,"a"],[40,44,63,"b"],
             [44,48,64,"c"],[50,70,65,"c"]].map(([start,end,pitch,clipId])=>({start,end,pitch,clipId,trackId:"t"}));
const query=indexNoteEvidence(gates,24);
gates[0].pitch=99;
const hits=query(span(10,50),[0,4],[0,2]);
assert.deepEqual(hits.notes.map(n=>n.status),["inside","approach","inside","outside","chordGap"]);
assert.equal(hits.notes[0].carried,true);
assert.equal(hits.notes[0].overlapStart,10);
assert.deepEqual(hits.missingChordTones,[4]);
assert.equal(query(span(10,11),null,null).counts.unresolved,1);
assert.equal(query(window,null,[0],"other").notes.length,0);
assert.throws(()=>indexNoteEvidence(gates,0));
const script=execFileSync(process.execPath,[fileURLToPath(new URL("embed.mjs",import.meta.url))],{encoding:"utf8"});
const embedded=runInNewContext(script+"\nostfTheory");
assert.equal(JSON.stringify(embedded.planScaleRange(window,entries,"replace")),JSON.stringify(layout));
console.log("512 edit cases, clipped harmony, repeated contexts, pair weights and approach notes OK");

for (const mode of ["major","minor","dorian","mixolydian","lydian","phrygian","locrian","harmonic minor","melodic minor"]) {
  for (let root=0;root<12;root++) {
    const rows=diatonicChords(root,mode);
    assert.equal(rows.length,14);
    const pcs=rows.filter(r=>r.intervals.length===3).map(r=>r.root);
    assert.equal(pcs[0],root);
    for (const row of rows) {
      assert.ok(row.pcs.every(pc=>pcs.includes(pc)));
      assert.equal(row.pcs[0],row.root);
      assert.deepEqual(row.intervals.map(n=>(n+row.root)%12),row.pcs);
    }
  }
}
assert.deepEqual(diatonicChords(0,"major").filter(r=>r.pcs.length===3).map(r=>r.roman),
                 ["I","ii","iii","IV","V","vi","vii°"]);
assert.equal(diatonicChords(9,"minor")[3].quality,"halfDiminished7");
assert.throws(()=>diatonicChords(12,"minor"),RangeError);
console.log("108 key and mode combinations OK");
