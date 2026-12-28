import {planCourses,planCourseParts,rankByDiversity,planGrips,gripProfile,transposeGrip,describeGrip,inspectGrip,compactGrip,compareGrips,gripVariants} from "./voices.mjs";
import assert from "node:assert/strict";
import {execFileSync,spawnSync} from "node:child_process";
import {fileURLToPath} from "node:url";
import {runInNewContext} from "node:vm";
import {indexPitchRange} from "./scales.mjs";
import {placeRegisters,balanceRegisters,tonePolicy,orderTones,distributeVoices,compactVoicing,splitVoicing,assignCourses,
        planFingering,courseOptions,rankGrips} from "./voices.mjs";

const ctx={};
runInNewContext(execFileSync(process.execPath,[fileURLToPath(new URL("embed.mjs",import.meta.url))],{encoding:"utf8"}),ctx);
const api=ctx.ostfTheory;
assert.deepEqual(orderTones([8,2,2,4],{defer:0,count:3}),[3,1,2]);
assert.deepEqual(distributeVoices([67,60,64,60,72],4,2),[60,67,60,67]);
assert.deepEqual(distributeVoices([],2),[]);
assert.deepEqual(compactVoicing([48,64,67],indexPitchRange(58,72)),[60,64,67]);
assert.equal(compactVoicing([48,64,67],indexPitchRange(58,63)),null);
const cost=(a,b)=>a.reduce((s,n)=>s+Math.abs(n-48),0)+b.reduce((s,n)=>s+Math.abs(n-66),0);
const source=Object.freeze([60,64,67,72]);
const allocation=splitVoicing(source,{cost});
assert.deepEqual(allocation.parts,[[48],[60,64,67]]);
assert.equal(allocation.truncated,false);
assert.deepEqual(JSON.parse(JSON.stringify(api.splitVoicing(source,{cost}))),allocation);
assert.equal(splitVoicing(source,{cost,limit:1}).truncated,true);
assert.equal(splitVoicing(source,{cost,capacity:1}).parts,null);
assert.equal(splitVoicing([60],{cost,lo:61,hi:64}).parts,null);
assert.equal(splitVoicing([60],{cost,limit:2}).truncated,true);

// Independent two-part enumeration checks costs for all three-note subsets.
let count=0;
for(let x=0;x<10;x++) for(let y=x+1;y<11;y++) for(let z=y+1;z<12;z++) {
  const notes=[60+x,60+y,60+z];
  let expected=Infinity;
  for(let k=0;k<216;k++) {
    const hands=[[],[]];
    notes.forEach((n,i)=>{
      const digit=Math.floor(k/6**i)%6;
      hands[digit%2].push(n+12*(Math.floor(digit/2)-1));
    });
    if (hands.every(a=>a.length<=2&&Math.max(...a)-Math.min(...a)<=7))
      expected=Math.min(expected,cost(...hands));
  }
  assert.equal(splitVoicing(notes,{cost,capacity:2,span:7}).score??Infinity,expected);
  count++;
}
assert.deepEqual(assignCourses([65,60],[60,64]),{frets:[0,1],courses:[1,0]});
assert.deepEqual(assignCourses([60,60],[60,60]),{frets:[0,0],courses:[0,1]});
assert.equal(assignCourses([61,60],[60]),null);
assert.equal(assignCourses([61],[60],{openOnly:[0]}),null);
assert.equal(assignCourses([61,79],[60,70],{span:3}),null);
assert.equal(planFingering([1,3,3,2,1,1]).bar.required,true);
assert.equal(planFingering([1,3,3,2,1,1],{barre:"avoid"}),null);
assert.equal(planFingering([1,null,1],{fingers:1}),null);
assert.equal(planFingering([1,0,1],{fingers:1}),null);
assert.equal(planFingering([1,2,1]).bar.optional,true);
assert.equal(planFingering([1,2,1],{barre:"prefer"}).fingers,2);
assert.equal(planFingering([0,1,7]),null);
const tuning=[67,60,64,69];
const rows=courseOptions([0,4,7],tuning,{start:4,maxFret:5,openOnly:[3]});
assert.deepEqual(rows[0],[{note:67,course:0,fret:0},{note:72,course:0,fret:5}]);
assert.deepEqual(rows[3],[]);
const options={priority:(coverage,size,pressed)=>coverage*8+size-pressed,maxFret:4,width:200};
const result=rankGrips([0,4,7],tuning,options);
assert.equal(result.truncated,false);
assert.equal(result.grips[0].covered,3);
assert.equal(result.grips[0].positions,0);
assert.equal(rankGrips([0,4,7],tuning,{...options,width:1}).truncated,true);
assert.deepEqual(JSON.parse(JSON.stringify(api.rankGrips([0,4,7],tuning,options))),result);
for (const fail of [()=>orderTones([NaN]),()=>distributeVoices([60],0),
  ()=>splitVoicing([60],{cost:()=>Infinity}),()=>planFingering([-1]),()=>assignCourses([60],[128]),
  ()=>courseOptions([0,0],tuning),()=>rankGrips([0],tuning,{priority:()=>NaN})]) assert.throws(fail,RangeError);
console.log(count,"part allocations, range, barre, tuning and beam checks OK");

for (const compile of [tonePolicy,api.tonePolicy]) {
  const rules=[{min:14,priority:7,omit:6,low:2},{priority:1,omit:2}];
  const policy=compile(rules,{below:50,limited:.5});
  rules[0].priority=0;
  const test=policy.weights([0,2,14],2);
  assert.deepEqual([...test.priorities],[1,1,7]);
  assert.deepEqual([...test.omission],[1,1,3]);
  assert.equal(policy.weights([14]).omission[0],6);
  assert.equal(policy.penalty(46,14),8);
  assert.equal(policy.penalty(46,2),0);
  assert.equal(policy.penalty(55,14),0);
  assert.throws(()=>compile([{priority:1,omit:-1}]));
  assert.throws(()=>compile([{min:3,priority:1,omit:2}]).weights([2]));
  assert.throws(()=>policy.weights([128]));
}

for (const engine of [{placeRegisters,balanceRegisters},api]) {
  const options={lo:36,hi:84,weights:[3,2,1],tolerance:12,changeCost:16};
  const bands=[{size:1,start:48,prefer:[1]},{size:3,start:60,step:4,drop:2}];
  const plan=engine.placeRegisters(0,[0,4,7],bands,options);
  const plain=x=>JSON.parse(JSON.stringify(x));
  // Lowering E4 would collide with E3, so retain the complete upper triad.
  assert.deepEqual(plain(plan.parts),[[52],[60,64,67]]);
  assert.deepEqual(plain(plan.dropped),[]);
  bands[0].prefer=[0];
  const drop=engine.placeRegisters(0,[0,4,7],bands,options);
  assert.deepEqual(plain(drop.parts),[[48],[52,60,67]]);
  assert.deepEqual(plain(drop.dropped),[1]);
  const narrow=engine.placeRegisters(0,[0,4,7],[{size:2,start:60}],{...options,lo:60,hi:60});
  assert.deepEqual(plain(narrow.unfilled),[{part:0,slot:1}]);
  const balanced=engine.balanceRegisters([48,52],[60,67],{span:12,crossing:30});
  assert(!balanced.fallback&&!balanced.truncated);
  assert.equal(balanced.score,9.5);
  assert.deepEqual(plain(balanced.parts),[[48],[60,64,67]]);
  const limited=engine.balanceRegisters([48,52],[60,67],{limit:1,span:5});
  assert(limited.fallback&&limited.truncated);
  assert.deepEqual(plain(limited.omitted),[67]);
  assert.throws(()=>engine.placeRegisters(0,[0,4,7],[{size:1,start:60,prefer:[3]}],options));
  assert.throws(()=>engine.balanceRegisters([48],[60],{hi:50}));
}

for (const lib of [{inspectGrip,compactGrip,compareGrips,gripVariants},api]) {
  const {inspectGrip:check,compactGrip:compact,compareGrips:compare,gripVariants:variants}=lib;
  const tuning=[48,52,55,60],row=[0,0,0,0],tones=[0,4,7];
  assert.equal(check(row,tuning,0,tones).coverage,3);
  assert.equal(check(row,tuning,0,tones,{bass:4}),null);
  assert.equal(check([0,0,0],[60,47,64],0,[0,4],{bass:11}).bass,11);
  assert.equal(check([0,0,0],[59,47,64],0,[4],{bass:11}),null);
  const short=compact(row,tuning,tones,{score:({count})=>-count});
  assert.deepEqual(Array.from(short.frets),[0,0,0,null]);
  assert.deepEqual(Array.from(compare(row,short.frets,tuning).sharedPitches),[48,52,55]);
  const options={reach:0,score:({count})=>count};
  const res=variants(row,tuning,0,tones,options);
  assert.equal(res.truncated,false);
  assert.deepEqual(Array.from(res.items[0].frets),row);
  assert.equal(variants(row,tuning,0,tones,{...options,limit:1}).truncated,true);
  assert.equal(variants(row,tuning,0,tones,{...options,exclude:[row]}).items[0].score,3);
  assert.throws(()=>variants(row,tuning,0,tones,{...options,score:()=>NaN}),{name:"RangeError"});
}
console.log("Grip windows, slash bass, coverage, pruning and bounded search passed");

for (const describe of [describeGrip,api.describeGrip]) {
  const report=describe([0,null,0,2],[64,59,48,50],0,[0,4,7,19]);
  assert.deepEqual(JSON.parse(JSON.stringify(report)),
    {notes:[64,48,52],bass:0,present:[4,0],missing:[7],extra:[]});
  assert.equal(describe([null],[40]).bass,null);
  assert.deepEqual(Array.from(describe([0],[48],11,[0]).extra),[1]);
  assert.throws(()=>describe([1],[127]),{name:"RangeError"});
  assert.throws(()=>describe([0],[60],0,[0.5]),{name:"RangeError"});
}
console.log("Sounding pitches, omissions and extra tones passed");

{
  const tuning=[40,45,50,55,59,64],source={root:0,frets:[null,3,2,0,1,0]};
  const moved=[null,5,4,2,3,2];
  const weights={coverage:30,moves:-2,added:-3,omitted:-4,stretch:-1,count:1,bar:-1};
  for (const lib of [{planGrips,gripProfile,transposeGrip},api]) {
    const shifted=lib.transposeGrip(source.frets,0,2);
    assert.deepEqual(Array.from(shifted.frets),moved);
    assert.equal(lib.transposeGrip([0],11,0,{anchor:0}).complete,false);
    assert.equal(lib.transposeGrip([0],11,0).delta,1);
    assert.equal(lib.transposeGrip([12],0,1,{octaves:1}).complete,false);
    assert.throws(()=>lib.transposeGrip([null],0,1),{name:"RangeError"});
    const profile=lib.gripProfile({span:2,upperFrom:8,upperSpan:4,barre:"avoid",weights:{span:-2,deviation:-1,edge:-3}});
    assert.equal(profile.layout([7,10]),null);
    assert.equal(profile.layout([8,11]).stretch,3);
    assert.equal(profile.inspect([1,1,1,1,1]).exceedsFingers,true);
    assert.equal(profile.compact({span:3,count:5,start:0}),-10);
    assert.throws(()=>lib.gripProfile({weights:{unrecognized:1}}),{name:"RangeError"});
    const opts={library:[source,source],anchor:0,profile:{weights},keep:5};
    const report=lib.planGrips(moved,tuning,2,[0,4,7],opts);
    assert.equal(report.items[0].index,0);
    assert.equal(report.items[0].delta,2);
    assert.equal(new Set(report.items.map(x=>x.frets.join())).size,report.items.length);
    assert(report.items.length>1);
    const manual=gripVariants(moved,tuning,2,[0,4,7],{keep:4,exclude:[moved],
      score:({coverage,count,moves,added,omitted,layout})=>30*coverage+count-2*moves-3*added-4*omitted-layout.stretch-Number(!!layout.bar)});
    assert.deepEqual(JSON.parse(JSON.stringify(report.items.slice(1))),manual.items);
    assert.equal(lib.planGrips(moved,tuning,2,[0,4,7],{...opts,search:false,bass:0}).items.length,0);
    assert.equal(lib.planGrips(moved,tuning,2,[0,4,7],{...opts,limit:1}).truncated,true);
    assert.throws(()=>lib.planGrips(moved,tuning,2,[0,4,7],{library:[{root:0,frets:[1]}]}),{name:"RangeError"});
  }
  const gripPlan={tuning,source,library:[source],profile:{weights},keep:3};
  const query={version:"ostf.preferences/8",chord:{label:"D"},gripPlan};
  const run=req=>spawnSync(process.execPath,[fileURLToPath(new URL("./preferences.mjs",import.meta.url))],
    {input:JSON.stringify(req),encoding:"utf8"});
  const reply=run(query);
  assert.equal(reply.status,0,reply.stdout);
  const {result}=JSON.parse(reply.stdout);
  assert.deepEqual(result.gripPlan.items[0].frets,moved);
  assert.equal(result.gripPlan.items.length,3);
  assert.equal(run({...query,version:"ostf.preferences/7"}).status,1);
  for(const invalid of [{limit:100001},{profile:{score:2}},{octaves:3},{source:{root:0,frets:[0],unknown:true}}])
    assert.equal(run({...query,gripPlan:{...gripPlan,...invalid}}).status,1);
}
console.log("Template transposition, profiled search and JSON v8 passed");

{
  const tuning=[48,55,62,69],tones=[0,4,7];
  const options={minNotes:2,maxNotes:2,maxFret:12,courseSpan:1,positionGap:7,
    weights:{coverage:30,center:-.65,width:-.3,highest:-.4,bass:4},lo:48,hi:81};
  const variants=[{shift:-6},{shift:6,bassIndex:1}];
  for(const lib of [{planCourses,planCourseParts,rankByDiversity},api]){
    const best=lib.planCourses(0,tones,tuning,{...options,...variants[0]}).best;
    assert.equal(best.notes.length,2);
    assert.equal(best.active[1].course-best.active[0].course,1);
    const two=lib.planCourseParts(0,tones,tuning,{...options,variants,attempts:2,players:2,spacing:12});
    assert.equal(two.parts.length,2);
    assert.equal(two.truncated,false);
    assert(two.parts[0].notes[0]<two.parts[1].notes[0]);
    const only={minNotes:2,maxNotes:2,start:8,maxFret:8,openOnly:[0]};
    assert.equal(lib.planCourses(0,[0,4],[48,56],{...only,positionGap:7}).best,null);
    assert.deepEqual(Array.from(lib.planCourses(0,[0,4],[48,56],only).best.notes),[48,64]);
    const tie=lib.planCourses(0,[0],[36],{maxFret:24,lo:36,hi:60});
    assert.equal(tie.best.notes[0],36);
    assert.equal(lib.planCourses(0,[0],[36],{maxFret:24,lo:36,hi:60,shift:0}).best.notes[0],48);
    assert.equal(lib.planCourseParts(0,[0],[48],{maxFret:0,players:2,allowRepeat:false}).parts,null);
    assert.equal(lib.planCourseParts(0,tones,tuning,{limit:1}).truncated,true);
    assert.throws(()=>lib.planCourses(0,tones,tuning,{weights:{unknown:4}}),{name:"RangeError"});
    assert.throws(()=>lib.planCourseParts(0,tones,tuning,{variants:[{shift:NaN}]}),{name:"RangeError"});
    const items=[{notes:[48],group:"a",score:5},{notes:[49],group:"a",score:4},{notes:[60],group:"b",score:2}];
    const ranked=lib.rankByDiversity(items,{first:1,newGroup:3,distance:.5,cap:2});
    assert.deepEqual(Array.from(ranked,x=>x.index),[0,2,1]);
    assert.equal(ranked[0].score,6);
    assert.throws(()=>lib.rankByDiversity(items,{cap:-1}),{name:"RangeError"});
  }
  const courseParts={...options,tuning,variants,attempts:2,players:2,spacing:12};
  const query={version:"ostf.preferences/9",chord:{label:"C"},courseParts};
  const run=req=>spawnSync(process.execPath,[fileURLToPath(new URL("./preferences.mjs",import.meta.url))],
    {input:JSON.stringify(req),encoding:"utf8"});
  const reply=run(query);
  assert.equal(reply.status,0,reply.stdout);
  assert.deepEqual(JSON.parse(reply.stdout).result.courseParts,planCourseParts(0,tones,tuning,courseParts));
  assert.equal(run({...query,version:"ostf.preferences/8"}).status,1);
  for(const invalid of [{limit:500001},{variants:[{unknown:true}]},{score:1},{tuning:[]}])
    assert.equal(run({...query,courseParts:{...courseParts,...invalid}}).status,1);
}
console.log("Course ranking, performers, diversity and JSON v9 passed");
