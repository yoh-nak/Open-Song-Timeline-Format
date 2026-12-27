// MIDI voice allocation. Instrument profiles and preference weights belong to callers.
function bounded(n,lo,hi) {
  if (!Number.isInteger(n)||n<lo||n>hi) throw RangeError("Invalid allocation parameter");
}
function pitches(notes,max=128) {
  if (!Array.isArray(notes)||notes.length>max) throw RangeError("Expected MIDI notes");
  for (const n of notes) bounded(n,0,127);
}
const sorted=notes=>[...new Set(notes)].sort((a,b)=>a-b);

export function orderTones(weights,{defer=-1,count=weights.length}={}) {
  if (!Array.isArray(weights)||!Array.from(weights).every(Number.isFinite)) throw RangeError("Expected weights");
  bounded(defer,-1,weights.length-1);
  bounded(count,0,weights.length);
  return weights.map((_,i)=>i).sort((a,b)=>Number(a===defer)-Number(b===defer)||
    weights[b]-weights[a]||a-b).slice(0,count);
}

export function distributeVoices(notes,players,voices=players) {
  pitches(notes);
  bounded(players,1,128);
  bounded(voices,1,128);
  const pool=sorted(notes);
  if (!pool.length) return [];
  const count=Math.min(pool.length,voices,players);
  return Array.from({length:players},(_,i)=>pool[Math.floor((i%count)*pool.length/count)]);
}

export function compactVoicing(notes,range,{capacity=5,span=12}={}) {
  pitches(notes);
  bounded(capacity,1,128);
  bounded(span,0,127);
  if (typeof range?.contains!=="function") throw RangeError("Expected pitch range");
  const src=sorted(notes);
  if (!src.length) return null;
  if (src.length<=capacity && src.at(-1)-src[0]<=span && src.every(n=>range.contains(n))) return src;
  const pcs=[...new Set(src.map(n=>n%12))];
  if (pcs.length>capacity) return null;
  const offsets=pcs.map(n=>(n-pcs[0]+12)%12).sort((a,b)=>a-b);
  if (offsets.at(-1)>span) return null;
  let best=null,loss=Infinity;
  for (let bass=pcs[0];bass<=127;bass+=12) {
    const test=offsets.map(n=>bass+n);
    if (!test.every(n=>n<=127&&range.contains(n))) continue;
    let sum=0;
    for (const n of test) sum+=Math.min(...src.filter(x=>x%12===n%12).map(x=>Math.abs(x-n)));
    if (sum<loss) {best=test;loss=sum;}
  }
  return best;
}

// Enumerate octave-equivalent partitions in a deterministic order. Never infer
// impossibility from exhaustion of the caller's search budget.
export function splitVoicing(notes,{lo=0,hi=127,span=12,capacity=5,limit=200000,cost}={}) {
  pitches(notes,32);
  bounded(lo,0,127); bounded(hi,lo,127); bounded(span,0,127);
  bounded(capacity,1,16); bounded(limit,1,10000000);
  if (typeof cost!=="function") throw RangeError("Expected allocation cost");
  const src=sorted(notes),hands=[[],[]],used=new Set();
  const options=src.map(n=>[n-12,n,n+12].filter(x=>x>=lo&&x<=hi));
  let parts=null,score=null,visited=0,truncated=false;
  function visit(i) {
    if (visited===limit) {truncated=true;return;}
    visited++;
    const last=hands[0].length+hands[1].length;
    if (last && hands.some(a=>a.length>capacity || (a.length>1&&Math.max(...a)-Math.min(...a)>span))) return;
    if (i===src.length) {
      const a=sorted(hands[0]),b=sorted(hands[1]);
      const value=cost(a.slice(),b.slice());
      if (!Number.isFinite(value)) throw RangeError("Invalid allocation cost");
      if (score===null||value<score) {score=value;parts=[a,b];}
      return;
    }
    for (const n of options[i]) {
      if (used.has(n)) continue;
      used.add(n);
      for (const hand of hands) {
        hand.push(n);
        visit(i+1);
        hand.pop();
        if (truncated) return;
      }
      used.delete(n);
    }
  }
  if (src.length<=2*capacity) visit(0);
  return {parts,score,visited,truncated};
}

// One pitch per physical course, including reentrant tunings. Open notes do not
// consume a stopped fret position. Distinct fret count is not a finger count.
export function assignCourses(notes,tuning,{maxFret=24,span=4,positions=4,openOnly=[]}={}) {
  pitches(notes); pitches(tuning,8);
  bounded(tuning.length,1,8); bounded(maxFret,0,127); bounded(span,0,127); bounded(positions,0,8);
  if (!Array.isArray(openOnly)) throw RangeError("Expected course indices");
  for (const i of openOnly) bounded(i,0,tuning.length-1);
  if (!notes.length||notes.length>tuning.length) return null;
  const frets=tuning.map(()=>null),courses=[];
  function search(i,min,max,pressed) {
    if (i===notes.length) return true;
    for (let s=0;s<tuning.length;s++) {
      const fret=notes[i]-tuning[s];
      if (frets[s]!==null||fret<0||fret>maxFret||(fret&&openOnly.includes(s))) continue;
      const low=fret?Math.min(min,fret):min,high=Math.max(max,fret);
      if (high-low>span) continue;
      const add=fret&&!pressed.has(fret);
      if (add && pressed.size>=positions) continue;
      if (add) pressed.add(fret);
      frets[s]=fret; courses.push(s);
      if (search(i+1,low,high,pressed)) return true;
      if (add) pressed.delete(fret);
      frets[s]=null; courses.pop();
    }
    return false;
  }
  return search(0,128,0,new Set())?{frets,courses}:null;
}

export function planFingering(frets,{fingers=4,span=4,barre="auto"}={}) {
  if (!Array.isArray(frets)) throw RangeError("Expected frets");
  bounded(frets.length,1,16); bounded(fingers,1,16); bounded(span,0,127);
  for (const f of frets) if (f!==null) bounded(f,0,127);
  if (!["auto","avoid","prefer"].includes(barre)) throw RangeError("Invalid barre preference");
  const pressed=frets.filter(f=>f>0);
  const stretch=pressed.length?Math.max(...pressed)-Math.min(...pressed):0;
  if (stretch>span) return null;
  const separate=pressed.length<=fingers?{fingers:pressed.length,bar:null,stretch}:null;
  if (barre==="avoid"||!pressed.length) return separate;
  const options=[];
  for (let first=0;first<frets.length;first++) {
    const fret=frets[first];
    if (!fret) continue;
    let covered=1;
    for (let last=first+1;last<frets.length;last++) {
      if (frets[last]===null||frets[last]<fret) break;
      if (frets[last]!==fret) continue;
      covered++;
      const count=pressed.length-covered+1;
      if (count<=fingers) options.push({fingers:count,stretch,
        bar:{first,last,fret,covered,width:last-first+1,required:!separate,optional:!!separate}});
    }
  }
  options.sort((a,b)=>a.fingers-b.fingers||a.bar.width-b.bar.width||a.bar.fret-b.bar.fret);
  if (barre==="auto"&&separate) return {...separate,bar:options[0]?.bar??null};
  return options[0]??separate;
}

// Per-course candidates retain physical order even for reentrant tuning.
export function courseOptions(pcs,tuning,{lo=0,hi=127,start=0,maxFret=24,span=maxFret,openOnly=[]}={}) {
  pitches(tuning,12); bounded(tuning.length,1,12);
  pitches(pcs,12);
  if (!pcs.length||new Set(pcs).size!==pcs.length||pcs.some(n=>n>11)) throw RangeError("Expected distinct classes");
  bounded(lo,0,127); bounded(hi,lo,127); bounded(maxFret,0,127); bounded(start,0,maxFret); bounded(span,0,127);
  if (!Array.isArray(openOnly)) throw RangeError("Expected course indices");
  for (const i of openOnly) bounded(i,0,tuning.length-1);
  return tuning.map((open,course)=>{
    const row=[];
    for(let fret=0;fret<=maxFret;fret++) {
      if (fret && (fret<start||fret>start+span||openOnly.includes(course))) continue;
      const note=open+fret;
      if (note>=lo&&note<=hi&&pcs.includes(note%12)) row.push({note,fret,course});
    }
    return row;
  });
}

// Stable beam search. A pruned beam is a shortlist, never proof of optimality.
export function rankGrips(pcs,tuning,options={}) {
  const {width=100,perGroup=width,positions=4,priority}=options;
  bounded(width,1,512); bounded(perGroup,1,width); bounded(positions,0,12);
  if (typeof priority!=="function") throw RangeError("Expected grip priority");
  const rows=courseOptions(pcs,tuning,options);
  let states=[{active:[],mask:0,pressed:0}],truncated=false;
  for (const row of rows) {
    const next=[];
    for (const state of states) for (const choice of [null,...row]) {
      const active=choice?[...state.active,choice]:state.active;
      const mask=choice?state.mask|(1<<pcs.indexOf(choice.note%12)):state.mask;
      let covered=0;
      for (let bits=mask;bits;bits&=bits-1) covered++;
      const pressed=state.pressed+Number(choice!==null&&choice.fret>0);
      const score=priority(covered,active.length,pressed);
      if (!Number.isFinite(score)) throw RangeError("Invalid grip priority");
      next.push({active,mask,covered,pressed,score});
    }
    next.sort((a,b)=>b.score-a.score);
    const counts=new Map();
    states=[];
    for (const state of next) {
      const key=state.active.length*4096+state.mask;
      const count=counts.get(key)??0;
      if (count>=perGroup) continue;
      counts.set(key,count+1);
      states.push(state);
      if (states.length===width) break;
    }
    if (states.length<next.length) truncated=true;
  }
  const grips=[];
  for (const state of states) {
    if (!state.active.length) continue;
    const frets=new Set(state.active.map(x=>x.fret).filter(f=>f>0));
    if (frets.size>positions) continue;
    const stretch=frets.size?Math.max(...frets)-Math.min(...frets):0;
    grips.push({active:state.active.map(x=>({...x})),covered:state.covered,
      positions:frets.size,stretch,score:state.score});
  }
  return {grips,truncated};
}
