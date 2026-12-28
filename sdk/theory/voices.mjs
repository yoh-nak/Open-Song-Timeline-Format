import {patternClasses,voicingDistance,placeChordTone} from "./scales.mjs";
// MIDI voice allocation. Instrument profiles and preference weights belong to callers.
function bounded(n,lo,hi) {
  if (!Number.isInteger(n)||n<lo||n>hi) throw RangeError("Invalid allocation parameter");
}
function pitches(notes,max=128) {
  if (!Array.isArray(notes)||notes.length>max) throw RangeError("Expected MIDI notes");
  for (const n of notes) bounded(n,0,127);
}
const sorted=notes=>[...new Set(notes)].sort((a,b)=>a-b);

// Compile caller-supplied interval bands once, keeping compound intervals distinct.
export function tonePolicy(bands,{below=0,limited=1}={}) {
  bounded(below,0,128);
  if (!Array.isArray(bands)||!bands.length||!Number.isFinite(limited)||limited<0||limited>1)
    throw RangeError("Invalid tone policy");
  const rules=Array.from(bands,({min=0,max=127,index=-1,priority,omit,low=0})=>{
    bounded(min,0,127);
    bounded(max,min,127);
    bounded(index,-1,127);
    if (![priority,omit,low].every(Number.isFinite)||omit<0||low<0||!Number.isFinite(low*below))
      throw RangeError("Invalid tone costs");
    return {min,max,index,priority,omit,low};
  });
  function match(interval,i) {
    bounded(interval,0,127);
    const rule=rules.find(r=>(r.index===-1||r.index===i)&&interval>=r.min&&interval<=r.max);
    if (!rule) throw RangeError("Uncovered interval");
    return rule;
  }
  return Object.freeze({
    weights(intervals,capacity=intervals.length) {
      pitches(intervals);
      bounded(capacity,0,128);
      const selected=intervals.map(match);
      return {priorities:selected.map(r=>r.priority),
        omission:selected.map(r=>r.omit*(capacity<intervals.length?limited:1))};
    },
    penalty(note,interval) {
      bounded(note,0,127);
      return Math.max(0,below-note)*match(interval,-1).low;
    }
  });
}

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

// Independent targets share one occupied-key set. A preferred interval is
// a soft constraint, so report actual pitches and unfilled slots separately.
export function placeRegisters(root,intervals,bands,{lo=0,hi=127,weights,
    defer=-1,count=intervals.length,tolerance=0,changeCost=0}={}) {
  pitches(intervals);
  bounded(root,0,11); bounded(lo,0,127); bounded(hi,lo,127);
  bounded(count,1,intervals.length);
  if (!Array.isArray(bands)||!bands.length||bands.length>32||
      !Array.isArray(weights)||weights.length!==intervals.length||
      ![tolerance,changeCost].every(x=>Number.isFinite(x)&&x>=0))
    throw RangeError("Invalid register plan");
  const order=orderTones(weights,{defer,count});
  const used=[],parts=[],unfilled=[],dropped=[];
  for (const [part,band] of bands.entries()) {
    const {size,start,step=0,offset=0,prefer=[],penalty,drop=0}=band;
    bounded(size,0,32-used.length); bounded(offset,0,127);
    if (![start,step].every(Number.isFinite)||!Array.isArray(prefer)||prefer.length>size||
        ![0,2,3].includes(drop)||(penalty!==undefined&&typeof penalty!=="function"))
      throw RangeError("Invalid register band");
    let notes=[];
    for (let i=0;i<size;i++) {
      const preferred=prefer[i]===undefined?order[(offset+i)%count]:prefer[i];
      bounded(preferred,-1,intervals.length-1);
      const hit=placeChordTone(root,intervals,start+i*step,{lo,hi,used,
        preferred,tolerance,changeCost,penalty});
      if (hit) {notes.push(hit.note); used.push(hit.note);}
      else unfilled.push({part,slot:i});
    }
    if (drop&&notes.length>=3) {
      const lowered=sorted(notes),index=notes.length-drop;
      const old=lowered[index],next=old-12;
      if (next>=lo&&!used.includes(next)) {
        used[used.indexOf(old)]=next;
        lowered[index]=next;
        notes=sorted(lowered);
        dropped.push(part);
      }
    }
    parts.push(notes);
  }
  return {parts,unfilled,dropped};
}

// Preserve each register's centre while searching octave-equivalent splits.
// With no complete assignment, keep a bounded, explicitly partial result.
export function balanceRegisters(lower,upper,{lo=0,hi=127,span=12,capacity=5,
    limit=200000,centers=[48,65],distance=1,crossing=0,empty=[0,0],reserve=2}={}) {
  pitches(lower,32); pitches(upper,32);
  const notes=sorted(lower.concat(upper));
  bounded(reserve,0,16);
  if (![centers,empty].every(x=>Array.isArray(x)&&x.length===2)||
      !Array.from(centers).every(Number.isFinite)||
      ![distance,crossing,...empty].every(x=>Number.isFinite(x)&&x>=0)||
      notes.some(n=>n<lo||n>hi)) throw RangeError("Invalid register balance");
  const mean=(a,i)=>a.length?a.reduce((x,y)=>x+y,0)/a.length:centers[i];
  const left=mean(lower,0),right=mean(upper,1);
  const result=splitVoicing(notes,{lo,hi,span,capacity,limit,cost:(a,b)=>{
    let score=0;
    for (const n of a) score+=Math.abs(n-left)*distance;
    for (const n of b) score+=Math.abs(n-right)*distance;
    if (a.length&&b.length&&a.at(-1)>b[0]) score+=crossing;
    if (!a.length) score+=empty[0];
    if (!b.length) score+=empty[1];
    return score;
  }});
  if (result.parts) return {...result,fallback:false,omitted:[]};
  const parts=[[],[]],omitted=[];
  for (const n of notes) {
    const first=parts[0].length<reserve?0:1;
    const dest=[parts[first],parts[1-first]].find(a=>
      a.length<capacity&&(!a.length||n-a[0]<=span));
    if (dest) dest.push(n);
    else omitted.push(n);
  }
  return {...result,parts,fallback:true,omitted};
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

// Depth-first search over physical courses. Muting is tried before sounding a
// course. A bounded shortlist and the visit budget both affect completeness.
export function searchCourses(pcs,tuning,options={}) {
  const {minNotes=1,maxNotes=tuning.length,stretch=127,courseSpan=11,
    target,perCourse=128,limit=100000,score}=options;
  const rows=courseOptions(pcs,tuning,options);
  bounded(minNotes,1,rows.length); bounded(maxNotes,minNotes,rows.length);
  bounded(stretch,0,127); bounded(courseSpan,0,11); bounded(perCourse,1,128);
  bounded(limit,1,10000000);
  if ((target!==undefined&&!Number.isFinite(target))||typeof score!=="function")
    throw RangeError("Expected target and scoring function");
  let best=null,visited=0,truncated=false,stopped=false;
  for (const row of rows) {
    if (target!==undefined) row.sort((a,b)=>Math.abs(a.note-target)-Math.abs(b.note-target));
    if (row.length>perCourse) {row.length=perCourse;truncated=true;}
  }
  const active=[],used=new Set();
  function visit(i,low,high) {
    if (visited===limit) {stopped=true;return;}
    visited++;
    if (active.length===maxNotes || i===rows.length) {
      if (active.length<minNotes) return;
      const notes=[...used].sort((a,b)=>a-b);
      const missing=pcs.filter(pc=>!notes.some(n=>n%12===pc));
      const snapshot=()=>active.map(x=>({...x}));
      const value=score({notes:notes.slice(),active:snapshot(),missing:missing.slice(),
        covered:pcs.length-missing.length,highestFret:high,stretch:Math.max(0,high-low)});
      if (value===null) return;
      if (!Number.isFinite(value)) throw RangeError("Invalid course score");
      if (!best||value>best.score) best={notes,active:snapshot(),missing,score:value};
      return;
    }
    if (active.length+rows.length-i<minNotes) return;
    visit(i+1,low,high);
    if (active.length&&i-active[0].course>courseSpan) return;
    for (const item of rows[i]) {
      if (stopped) return;
      if (used.has(item.note)) continue;
      const lo=item.fret?Math.min(low,item.fret):low,hi=Math.max(high,item.fret);
      if (hi-lo>stretch) continue;
      active.push(item); used.add(item.note);
      visit(i+1,lo,hi);
      used.delete(item.note); active.pop();
    }
  }
  visit(0,128,0);
  return {best,visited,truncated:truncated||stopped};
}

// Each target is an independent monophonic voice. Keep pitch order and count
// repeated classes separately from repeated MIDI keys.
export function voiceEnsemble(pcs,keys,targets,{width=40,perClass=3,score}={}) {
  pitches(pcs,12); pitches(keys);
  if (!pcs.length || pcs.some(n=>n>11) || new Set(pcs).size!==pcs.length ||
      !Array.isArray(targets)||!targets.length||targets.length>32||
      !Array.from(targets).every(Number.isFinite)||typeof score!=="function")
    throw RangeError("Invalid ensemble query");
  bounded(width,1,512); bounded(perClass,1,128);
  const groups=pcs.map(pc=>sorted(keys.filter(n=>n%12===pc)));
  let truncated=groups.some(group=>group.length>perClass);
  let states=[{notes:[],mask:0,score:0}];
  for (const [index,target] of targets.entries()) {
    const pool=groups.flatMap(row=>row.slice().sort((a,b)=>Math.abs(a-target)-Math.abs(b-target)||a-b).slice(0,perClass));
    const next=[];
    for (const state of states) for (const note of pool) {
      const previous=state.notes.at(-1);
      if (previous!==undefined&&note<=previous) continue;
      const pc=note%12,bit=1<<pc;
      const value=score({index,target,note,pc,distinct:!(state.mask&bit),
        gap:previous===undefined?0:note-previous,prior:state.score});
      if (!Number.isFinite(value)) throw RangeError("Invalid ensemble score");
      next.push({notes:[...state.notes,note],mask:state.mask|bit,score:value});
    }
    if (!next.length) return {best:null,truncated};
    next.sort((a,b)=>b.score-a.score||a.notes.join(",").localeCompare(b.notes.join(","),"en"));
    if (next.length>width) truncated=true;
    states=next.slice(0,width);
  }
  const {notes,score:value}=states[0];
  return {best:{notes,score:value,missing:pcs.filter(pc=>!notes.some(n=>n%12===pc))},truncated};
}

// Greedy assignment in performer order, with explicit permission to reuse a
// voicing. An unavailable part invalidates the whole assignment.
export function chooseParts(players,attempts,candidate,{first=false}={}) {
  bounded(players,1,32); bounded(attempts,1,256);
  if (typeof candidate!=="function"||typeof first!=="boolean") throw RangeError("Invalid part selector");
  const parts=[],seen=new Set();
  for (let player=0;player<players;player++) {
    let best=null;
    for (let attempt=0;attempt<attempts;attempt++) {
      const item=candidate(player,attempt);
      if (item===null) continue;
      pitches(item?.notes);
      const {notes,score=0,allowRepeat=false,repeatCost=0}=item;
      if (!notes.length||!Number.isFinite(score)||typeof allowRepeat!=="boolean"||
          !Number.isFinite(repeatCost)||repeatCost<0) throw RangeError("Invalid part candidate");
      const key=notes.slice().sort((a,b)=>a-b).join(","),repeated=seen.has(key);
      if (repeated&&!allowRepeat) continue;
      const value=score-(repeated?repeatCost:0);
      if (!best||value>best.score) best={notes:notes.slice(),attempt,score:value,repeated,key};
      if (first) break;
    }
    if (!best) return null;
    seen.add(best.key);
    const {notes,attempt,score,repeated}=best;
    parts.push({notes,attempt,score,repeated});
  }
  return parts;
}

export function ensembleProfile(parts) {
  if (!Array.isArray(parts)||parts.length>128) throw RangeError("Expected parts");
  const keys=[],seen=new Map(),sizes=[],spans=[];
  let occupied=0,overlap=0;
  for (const part of parts) {
    pitches(part);
    if (part.length) occupied++;
    sizes.push(part.length);
    spans.push(part.length?Math.max(...part)-Math.min(...part):0);
    for (const note of part) {keys.push(note);overlap+=seen.get(note)??0;}
    for (const note of new Set(part)) seen.set(note,(seen.get(note)??0)+1);
  }
  keys.sort((a,b)=>a-b);
  return {keys,sizes,spans,occupied,overlap,pcs:sorted(keys.map(n=>n%12)),
    gaps:keys.slice(1).map((n,i)=>n-keys[i])};
}

// Rank with directed nearest-note distance. Incrementally update only the
// distance to the most recent choice, retaining original indices for ties.
export function rankVoicings(items,{bonus=()=>0,epsilon=0}={}) {
  if (!Array.isArray(items)||items.length>512||typeof bonus!=="function"||
      !Number.isFinite(epsilon)||epsilon<0) throw RangeError("Invalid ranking");
  const pool=Array.from(items,(item,index)=>{
    pitches(item?.notes);
    const {notes,score,group="",tie=index}=item;
    if (!notes.length||!Number.isFinite(score)||typeof group!=="string"||!Number.isFinite(tie))
      throw RangeError("Invalid voicing");
    return {index,notes:notes.slice(),score,group,tie,distance:null};
  });
  const used=new Set(),order=[];
  let last;
  while (pool.length) {
    let best=0,high=-Infinity;
    for (const [i,row] of pool.entries()) {
      if (last) row.distance=Math.min(row.distance??Infinity,voicingDistance(row.notes,last.notes));
      const extra=bonus({index:row.index,rank:order.length,newGroup:!used.has(row.group),distance:row.distance});
      const value=row.score+extra;
      if (!Number.isFinite(value)) throw RangeError("Invalid adjusted score");
      if (value>high+epsilon || ((value===high||Math.abs(value-high)<epsilon)&&row.tie<pool[best].tie)) {
        best=i;high=value;
      }
    }
    last=pool.splice(best,1)[0];
    used.add(last.group);
    order.push({index:last.index,score:high,distance:last.distance});
  }
  return order;
}

// Structural limits are checked separately from a host's technique names.
export function checkParts(parts,{lo=0,hi=127,unique=false,limits=[],groups=[],maxNotes=16384}={}) {
  if (!Array.isArray(parts)||parts.length>128||!Array.isArray(limits)||limits.length>parts.length||
      !Array.isArray(groups)||typeof unique!=="boolean") throw RangeError("Invalid part constraints");
  bounded(lo,0,127); bounded(hi,lo,127); bounded(maxNotes,0,16384);
  const seen=new Set();
  let total=0;
  for (const [i,part] of parts.entries()) {
    const {min=0,max=128,span=127}=limits[i]??{};
    bounded(min,0,128); bounded(max,min,128); bounded(span,0,127);
    if (!Array.isArray(part)) throw RangeError("Expected a part");
    if (part.length<min||part.length>max) return {ok:false,reason:"size",part:i};
    for (const n of part) {
      if (!Number.isInteger(n)||n<lo||n>hi) return {ok:false,reason:"range",part:i};
      if (unique&&seen.has(n)) return {ok:false,reason:"duplicate",part:i};
      seen.add(n);
    }
    if (part.length&&Math.max(...part)-Math.min(...part)>span) return {ok:false,reason:"span",part:i};
    total+=part.length;
  }
  if (!total||total>maxNotes) return {ok:false,reason:"total"};
  for (const [i,group] of groups.entries()) {
    if (!Array.isArray(group)||!group.length) throw RangeError("Invalid performer group");
    for (const index of group) bounded(index,0,parts.length-1);
    if (!group.some(j=>parts[j].length)) return {ok:false,reason:"silent",group:i};
  }
  return {ok:true,total};
}

// Compare the original to independent octave shifts of one whole part.
// Return the move as well as the note arrays so hosts can preserve metadata.
export function improveRegister(parts,{lo=0,hi=127,epsilon=0,score}={}) {
  bounded(lo,0,127); bounded(hi,lo,127);
  if (typeof score!=="function"||!Number.isFinite(epsilon)||epsilon<0||
      !Array.isArray(parts)||!parts.length||parts.length>32) throw RangeError("Invalid register query");
  for (const part of parts) pitches(part);
  let best=null;
  function consider(index,delta) {
    const trial=parts.map((part,i)=>part.map(n=>n+(i===index?delta:0)));
    if (trial.some(part=>part.some(n=>n<lo||n>hi))) return;
    const value=score(trial.map(a=>a.slice()));
    if (value===null) return;
    if (!Number.isFinite(value)) throw RangeError("Invalid register score");
    if (!best||value>best.score+epsilon) best={parts:trial,index,delta,score:value};
  }
  consider(null,0);
  for (let i=0;i<parts.length;i++) if (parts[i].length) {
    consider(i,-12); consider(i,12);
  }
  return best;
}

// A data-only scoring contract. Keep raw evidence separate from penalties so a
// host can explain a ranking or change its weights without altering the source notes.
export function evaluateVoicing(pcs,parts,{omission=pcs.map(()=>0),lowBelow=0,
    lowGap=0,lowCost=0,wideGap=127,wideCost=0,center=63.5,radius=63.5,edgeCost=0}={}) {
  pitches(pcs,12);
  if (!pcs.length||pcs.some(n=>n>11)||new Set(pcs).size!==pcs.length||
      !Array.isArray(omission)||omission.length!==pcs.length||
      ![...omission,lowCost,wideCost,radius,edgeCost].every(n=>Number.isFinite(n)&&n>=0)||
      !Number.isFinite(center)||center<0||center>127) throw RangeError("Invalid voicing weights");
  bounded(lowBelow,0,128); bounded(lowGap,0,127); bounded(wideGap,0,127);
  const profile=ensembleProfile(parts);
  const {keys,gaps,pcs:sounded}=profile;
  if (!keys.length) throw RangeError("Expected sounding notes");
  const outside=sounded.filter(pc=>!pcs.includes(pc)),missing=[],penalties=[];
  let score=0;
  function charge(kind,index,amount) {
    if (!amount) return;
    score-=amount;
    if (!Number.isFinite(score)) throw RangeError("Voicing cost overflow");
    penalties.push({kind,index,amount});
  }
  pcs.forEach((pc,i)=>{
    if (!sounded.includes(pc)) {missing.push(pc);charge("omission",i,omission[i]);}
  });
  gaps.forEach((gap,i)=>{
    if (keys[i+1]<lowBelow&&gap<lowGap) charge("lowGap",i,(lowGap-gap)*lowCost);
    if (gap>wideGap) charge("wideGap",i,(gap-wideGap)*wideCost);
  });
  keys.forEach((key,i)=>{if (Math.abs(key-center)>radius) charge("edge",i,edgeCost);});
  return {profile,missing,outside,penalties,score:outside.length?null:score};
}

// Count sounding note slots separately from independently assigned lines.
export function techniqueCapacity(players,slots,{ceiling=16384,independent=false,target=0}={}) {
  bounded(players,1,128);
  bounded(slots,1,128);
  bounded(ceiling,0,16384);
  bounded(target,0,16384);
  if (typeof independent!=="boolean") throw RangeError("Expected line policy");
  const notes=Math.min(ceiling,players*slots);
  const lines=independent?Math.min(players,notes):notes;
  return {notes,lines,reason:target>notes?"notes":target>lines?"lines":null};
}

export function inspectTechnique(parts,{maxNotes=16384,target=0,independent=false,
  pairs=0,hand="any",count=parts.length,capacity=128,span=127}={}) {
  const {keys,sizes,spans}=ensembleProfile(parts);
  bounded(maxNotes,0,16384);
  bounded(target,0,16384);
  bounded(pairs,0,Math.floor(parts.length/2));
  bounded(count,0,parts.length);
  bounded(capacity,0,128);
  bounded(span,0,127);
  if (typeof independent!=="boolean"||!["any","left","right","both"].includes(hand)||
      (!pairs&&hand!=="any")) throw RangeError("Invalid technique policy");
  const total=keys.length,lines=independent?sizes.slice(0,count).filter(Boolean).length:total;
  const result=(reason=null,index=-1)=>({ok:reason===null,reason,index,total,lines});
  if (total>maxNotes) return result("notes");
  for (let i=0;i<2*pairs&&hand!=="any";i+=2) {
    if (!!sizes[i] !== (hand!=="right") || !!sizes[i+1] !== (hand!=="left")) return result("hand",i);
  }
  for (let i=0;i<count;i++) if (sizes[i]>capacity) return result("capacity",i);
  for (let i=0;i<count;i++) if (spans[i]>span) return result("span",i);
  return lines<target?result("lines"):result();
}

// Explicit display reduction is opt-in. Copy keeps original order and doublings.
export function routeParts(parts,routes,{size=routes.length,truncate=false}={}) {
  ensembleProfile(parts);
  bounded(size,1,128);
  if (!Array.isArray(routes)||routes.length>size||typeof truncate!=="boolean") throw RangeError("Invalid routes");
  const output=Array.from({length:size},()=>[]),dropped=[];
  for (const [i,{sources,merge=false,capacity=128}] of routes.entries()) {
    if (!Array.isArray(sources)||sources.length>128||typeof merge!=="boolean") throw RangeError("Invalid sources");
    bounded(capacity,0,128);
    for (const index of sources) bounded(index,0,parts.length-1);
    const raw=sources.flatMap(index=>parts[index]);
    const notes=merge?sorted(raw):raw;
    output[i]=notes.slice(0,capacity);
    if (notes.length>capacity) dropped.push({index:i,notes:notes.slice(capacity)});
  }
  return {parts:dropped.length&&!truncate?null:output,dropped};
}

export function allocateHands(parts,pairs,hand,range,options={}) {
  ensembleProfile(parts);
  bounded(pairs,1,Math.floor(parts.length/2));
  if (!["left","right"].includes(hand)) throw RangeError("Invalid hand");
  const output=parts.map(p=>p.slice());
  for (let i=0;i<pairs*2;i+=2) {
    const notes=compactVoicing(parts[i].concat(parts[i+1]),range,options);
    if (!notes) return null;
    output[i]=hand==="left"?notes:[];
    output[i+1]=hand==="right"?notes:[];
  }
  return output;
}

export function allocateStrikes(notes,players,capacity,{size=players,alternate=true}={}) {
  pitches(notes);
  bounded(players,1,128);
  bounded(capacity,1,128);
  bounded(size,players,128);
  if (typeof alternate!=="boolean") throw RangeError("Invalid distribution");
  const pool=sorted(notes);
  if (pool.length>players*capacity) return null;
  const parts=Array.from({length:size},()=>[]);
  pool.forEach((n,i)=>parts[alternate?i%players:Math.floor(i/capacity)].push(n));
  return parts;
}

export function selectVoicing(attempts,accept) {
  if (!Array.isArray(attempts)||attempts.length>128||typeof accept!=="function"||
      !Array.from(attempts).every(f=>typeof f==="function")) throw RangeError("Invalid voicing search");
  for (const [index,attempt] of attempts.entries()) {
    const parts=attempt();
    if (parts===null) continue;
    ensembleProfile(parts);
    if (accept(parts,index)) return {index,parts};
  }
  return null;
}

// Score a voiced chord against a caller's musical preferences. Keep the
// physical feasibility check independent of soft preferences.
export function scoreVoicing(parts,{root=0,base=0,wideGap=24,rules=[],
  constrained=[],intentional=[],omission=Array(12).fill(0)}={}) {
  bounded(root,0,11);
  bounded(wideGap,0,127);
  if (!Number.isFinite(base)||!Array.isArray(rules)||rules.length>128||
      !Array.isArray(omission)||omission.length!==12||!Array.from(omission).every(Number.isFinite))
    throw RangeError("Invalid voicing preferences");
  for (const list of [constrained,intentional]) {
    if (!Array.isArray(list)||list.length>12) throw RangeError("Invalid omitted tones");
    for (const n of list) bounded(n,0,11);
  }
  const {keys,occupied,overlap,pcs,sizes,gaps}=ensembleProfile(parts);
  const intervals=pcs.map(n=>(n-root+12)%12).sort((a,b)=>a-b);
  const missing=new Set([...constrained,...intentional]);
  if (missing.size!==constrained.length+intentional.length||intervals.some(n=>missing.has(n)))
    throw RangeError("Conflicting omitted tones");
  const both=!!(sizes[0]&&sizes[1]);
  const metrics={notes:keys.length,occupied,overlap,distinct:pcs.length,low:keys[0]??null,
    span:keys.length?keys.at(-1)-keys[0]:0,wide:gaps.filter(n=>n>wideGap).length,
    first:sizes[0]??0,second:sizes[1]??0,both:Number(both),
    crossed:Number(both&&Math.max(...parts[0])>Math.min(...parts[1])),
    root:Number(intervals.includes(0)),third:Number(intervals.includes(3)||intervals.includes(4)),
    intentional:intentional.length,constrained:constrained.length};
  for (let i=0;i<12;i++) metrics["tone"+i]=Number(intervals.includes(i));
  let score=base;
  const terms=[];
  function add(kind,index,amount) {
    score+=amount;
    if (!Number.isFinite(score)) throw RangeError("Score overflow");
    if (amount) terms.push({kind,index,amount});
  }
  for (const [index,rule] of rules.entries()) {
    const {metric,weight,mode="value",at=0,requireBoth=false}=rule??{};
    if (!Object.hasOwn(metrics,metric)||typeof metric!=="string"||!Number.isFinite(weight)||
        !Number.isFinite(at)||typeof requireBoth!=="boolean") throw RangeError("Invalid score rule");
    const v=metrics[metric];
    let factor;
    switch (mode) {
      case "value": factor=v; break;
      case "min": factor=Number(v>=at); break;
      case "max": factor=Number(v<=at); break;
      case "distance": factor=Math.abs(v-at); break;
      case "excess": factor=Math.max(0,v-at); break;
      case "shortfall": factor=Math.max(0,at-v); break;
      default: throw RangeError("Invalid score mode");
    }
    if (v!==null&&(!requireBoth||both)) add("rule",index,factor*weight);
  }
  for (const n of constrained) add("omission",n,-omission[n]);
  return {score:keys.length?score:null,metrics,intervals,terms};
}

// Rank one note per player. Keep chromatic classes separate from interval
// indices so a ninth and a second can carry different preferences.
export function planEnsemble(root,intervals,keys,targets,{fallback,...options}={}) {
  if (fallback===undefined) return ensembleAttempt(root,intervals,keys,targets,options);
  if (!fallback||typeof fallback!=="object"||Array.isArray(fallback)) throw RangeError("Invalid ensemble fallback");
  const {keys:otherKeys=keys,targets:otherTargets=targets,...policy}=fallback;
  if ((options.mode??"search")!=="search"||policy.mode!==undefined||
      policy.fallback!==undefined||otherTargets.length!==targets.length)
    throw RangeError("Invalid ensemble fallback");
  // Validate the alternate plan even when search succeeds.
  const alternate=ensembleAttempt(root,intervals,otherKeys,otherTargets,{...policy,mode:"greedy"});
  const result=ensembleAttempt(root,intervals,keys,targets,options);
  return result.best?result:{...alternate,truncated:result.truncated};
}

function ensembleAttempt(root,intervals,keys,targets,{
  weights=intervals.map(()=>1),width=40,perClass=3,distance=1,repeat=0,
  minGap=0,closeCost=0,maxGap=127,wideCost=0,rootCost=0,
  mode="search",coverage=0,bass=-1,bassBonus=0,crossing=0,crossStep=0
}={}) {
  bounded(root,0,11);
  pitches(intervals); pitches(keys);
  bounded(bass,-1,intervals.length-1);
  bounded(width,1,512); bounded(perClass,1,128);
  bounded(minGap,0,127); bounded(maxGap,minGap,127);
  if (!intervals.length||!Array.isArray(weights)||weights.length!==intervals.length||
      !Array.isArray(targets)||!targets.length||targets.length>32||
      !["search","greedy"].includes(mode)||
      ![...weights,...targets].every(x=>Number.isFinite(x)&&Math.abs(x)<=1e9)||
      ![distance,repeat,closeCost,wideCost,rootCost,coverage,bassBonus,crossing,crossStep]
        .every(x=>Number.isFinite(x)&&x>=0&&x<=1e9))
    throw RangeError("Invalid ensemble policy");
  const classes=intervals.map(n=>(root+n)%12),pcs=[...new Set(classes)];
  const bestWeight=new Map();
  classes.forEach((pc,i)=>bestWeight.set(pc,Math.max(bestWeight.get(pc)??-Infinity,weights[i])));
  if (mode==="search") {
    const result=voiceEnsemble(pcs,keys,targets,{width,perClass,score:({prior,distinct,pc,note,target,gap})=>{
      let value=prior+(distinct?bestWeight.get(pc):-repeat)-Math.abs(note-target)*distance;
      if (gap&&gap<minGap) value-=closeCost;
      if (gap>maxGap) value-=(gap-maxGap)*wideCost;
      if (pc===root&&pcs.length>targets.length) value-=rootCost;
      return value;
    }});
    return {mode,...result,unfilled:result.best?0:targets.length};
  }
  const pool=sorted(keys),notes=[],chosen=new Set();
  for (const [i,target] of targets.entries()) {
    const order=orderTones(classes.map((pc,j)=>weights[j]+(chosen.has(pc)?0:coverage)+
      (!i&&j===bass?bassBonus:0)-(!i&&pc===root?rootCost:0)));
    for (const [rank,j] of order.entries()) {
      let pick=null,cost=Infinity;
      for (const note of pool) {
        if (note%12!==classes[j]||notes.includes(note)) continue;
        const gap=i?note-notes.at(-1):0;
        const extra=!i||rank?0:gap<=0?crossing-gap*crossStep:gap>maxGap?gap*wideCost:0;
        const value=rank?note:Math.abs(note-target)*distance+extra;
        if (value<cost) {cost=value;pick=note;}
      }
      if (pick!==null) {notes.push(pick);chosen.add(classes[j]);break;}
    }
  }
  const best=notes.length?{notes:sorted(notes),score:null,missing:pcs.filter(pc=>!chosen.has(pc))}:null;
  return {mode,best,truncated:false,unfilled:targets.length-notes.length};
}

// Apply physical limits, note membership, fretting and technique in one pass.
// Distinct performers may share a pitch, but not twice within the same part.
export function checkVoicing(root,intervals,parts,{constraints={},keys,
    fretboard,technique}={}) {
  if (!Array.isArray(intervals)||!intervals.length||intervals.length>128||
      !Array.from(intervals).every(Number.isSafeInteger)) throw RangeError("Invalid intervals");
  bounded(root,0,11);
  if (keys!==undefined) pitches(keys);
  const result=checkParts(parts,constraints);
  if (!result.ok) return result;
  const allowed=new Set(intervals.map(x=>(root+(x%12)+12)%12));
  const playable=keys===undefined?null:new Set(keys);
  for (const [part,line] of parts.entries()) {
    const seen=new Set();
    for (const note of line) {
      if (seen.has(note)) return {ok:false,reason:"duplicate",part,note};
      if (playable&&!playable.has(note)) return {ok:false,reason:"unavailable",part,note};
      if (!allowed.has(note%12)) return {ok:false,reason:"outside",part,note};
      seen.add(note);
    }
  }
  if (fretboard!==undefined) {
    const {tuning,separate=false,...options}=fretboard;
    if (typeof separate!=="boolean") throw RangeError("Invalid fretboard grouping");
    for (const [i,line] of (separate?parts:[parts.flat()]).entries()) {
      if (line.length&&(line.length>8||!assignCourses(line,tuning,options)))
        return {ok:false,reason:"courses",part:separate?i:null};
    }
  }
  if (technique!==undefined) {
    const test=inspectTechnique(parts,technique);
    if (!test.ok) return {ok:false,reason:"technique",detail:test.reason};
  }
  return result;
}

// Compare windows in caller order. Equal cost retains the first physical grip.
// A sounding pitch may be present on multiple strings but needs one MIDI key.
export function selectGrip(pcs,tuning,{starts=[0],target=tuning.length,minimum=1,
    split=Math.floor(tuning.length/2),avoid=null,costs={},...options}={}) {
  if (!Array.isArray(starts)||!starts.length||starts.length>128)
    throw RangeError("Invalid fret windows");
  bounded(target,1,tuning.length); bounded(minimum,1,tuning.length);
  bounded(split,0,tuning.length);
  if (avoid!==null) bounded(avoid,0,11);
  const weights={coverage:1,size:1,pressed:0,missing:1,deviation:1,stretch:0,
    positions:0,open:0,full:0,avoided:0,extra:0};
  for (const [key,value] of Object.entries(costs)) {
    if (!Object.hasOwn(weights,key)||!Number.isFinite(value)||Math.abs(value)>1e9)
      throw RangeError("Invalid grip weight");
    weights[key]=value;
  }
  const w=weights;
  let best=null,truncated=false;
  for (const start of starts) {
    const result=rankGrips(pcs,tuning,{...options,start,
      priority:(covered,count,pressed)=>covered*w.coverage-Math.abs(count-target)*w.size-pressed*w.pressed});
    truncated||=result.truncated;
    for (const grip of result.grips) {
      const {active,covered,stretch,positions}=grip,n=active.length;
      if (n<minimum) continue;
      let cost=(pcs.length-covered)*w.missing+Math.abs(n-target)*w.deviation+
        stretch*w.stretch+positions*w.positions;
      cost+=active.filter(x=>!x.fret).length*w.open;
      if (n===target&&n===tuning.length) cost+=w.full;
      if (active.some(x=>x.note%12===avoid)) cost+=w.avoided;
      cost+=(n-1)*w.extra;
      if (best&&cost>=best.cost) continue;
      const parts=[[],[]],seen=new Set();
      for (const {course,note} of active) if (!seen.has(note)) {
        parts[course<split?0:1].push(note);
        seen.add(note);
      }
      best={start,cost,active,parts,covered};
    }
  }
  return {best,truncated};
}

// Physical order matters for courses. Musical bass is the lowest sounding
// pitch and can occur on a later course of a reentrant instrument.
function fretNotes(frets,tuning) {
  pitches(tuning,12);
  bounded(tuning.length,1,12);
  if (!Array.isArray(frets)||frets.length!==tuning.length) throw RangeError("Invalid fret layout");
  const notes=[];
  for (const [i,fret] of frets.entries()) if (fret!==null) {
    bounded(fret,0,127-tuning[i]);
    notes.push(tuning[i]+fret);
  }
  return notes;
}

export function compareGrips(a,b,tuning) {
  const from=fretNotes(a,tuning),to=new Set(fretNotes(b,tuning));
  return {sharedFrets:a.flatMap((fret,string)=>fret!==null&&fret===b[string]?[{string,fret}]:[]),
    sharedPitches:sorted(from.filter(n=>to.has(n)))};
}

function gripCheck(tuning,root,tones,{required=tones,bass=null,minimum=1,layout=planFingering}) {
  bounded(root,0,11); bounded(minimum,1,tuning.length);
  if (bass!==null) bounded(bass,0,11);
  for (const row of [tones,required]) {
    pitches(row,12);
    if (row.some(n=>n>11)||new Set(row).size!==row.length) throw RangeError("Invalid relative classes");
  }
  if (!tones.length||required.some(n=>!tones.includes(n))||typeof layout!=="function")
    throw RangeError("Invalid grip policy");
  return frets=>{
    const notes=fretNotes(frets,tuning);
    if (notes.length<minimum) return null;
    const lowest=Math.min(...notes),index=notes.indexOf(lowest);
    if (bass!==null&&lowest%12!==bass) return null;
    const relative=notes.map(n=>(n+12-root)%12);
    if (relative.some((d,i)=>!tones.includes(d)&&(bass===null||i!==index))||
        required.some(n=>!relative.includes(n))) return null;
    const plan=layout(frets.slice());
    if (plan==null) return null;
    if (!Number.isFinite(plan.stretch)||!Number.isFinite(plan.fingers))
      throw RangeError("Invalid fingering");
    const present=[...new Set(relative)];
    return {present,bass:lowest%12,coverage:tones.filter(n=>present.includes(n)).length,layout:plan};
  };
}

export function inspectGrip(frets,tuning,root,tones,options={}) {
  return gripCheck(tuning,root,tones,options)(frets);
}

// Search a bounded neighbourhood around an authored fingering. Muted
// courses search the same fret window as the active courses as a group.
export function gripVariants(source,tuning,root,tones,{reach=1,maxFret=24,exclude=[],
    limit=100000,keep=8,score,...options}={}) {
  const notes=fretNotes(source,tuning);
  bounded(reach,0,127); bounded(maxFret,0,127-Math.max(...tuning));
  bounded(limit,1,10000000); bounded(keep,1,512);
  if (!notes.length||typeof score!=="function"||!Array.isArray(exclude)||exclude.length>4096)
    throw RangeError("Invalid variant search");
  const check=gripCheck(tuning,root,tones,options);
  const blocked=new Set(exclude.map(row=>{fretNotes(row,tuning);return row.join();}));
  const used=source.filter(f=>f!==null),lo=Math.min(...used),hi=Math.max(...used);
  const choices=source.map((old,i)=>{
    const row=[null];
    for (let f=Math.max(0,(old??lo)-reach);f<=Math.min(maxFret,(old??hi)+reach);f++) {
      const pc=(tuning[i]+f)%12;
      if (tones.includes((pc+12-root)%12)||pc===options.bass) row.push(f);
    }
    return row;
  });
  const frets=[],items=[];
  let visited=0,truncated=false;
  function visit(i) {
    if (i<choices.length) {
      for (const fret of choices[i]) {
        frets.push(fret);visit(i+1);frets.pop();
        if (truncated) return;
      }
      return;
    }
    if (visited===limit) {truncated=true;return;}
    visited++;
    if (blocked.has(frets.join())) return;
    const fit=check(frets);
    if (!fit) return;
    let moves=0,added=0,omitted=0;
    const active=[];
    frets.forEach((f,j)=>{
      if (f===null) {if (source[j]!==null) omitted++;}
      else {
        active.push(j);
        if (source[j]===null) added++;
        else moves+=Math.abs(source[j]-f);
      }
    });
    const skipped=active.at(-1)-active[0]+1-active.length;
    const value=score({...fit,frets:frets.slice(),moves,added,omitted,skipped,count:active.length});
    if (!Number.isFinite(value)) throw RangeError("Invalid grip score");
    if (items.length===keep&&value<=items.at(-1).score) return;
    items.push({...fit,frets:frets.slice(),moves,score:value});
    items.sort((a,b)=>b.score-a.score);
    if (items.length>keep) items.pop();
  }
  visit(0);
  return {items,visited,truncated};
}

// Compare contiguous course ranges without moving notes. A valid window
// must retain every requested pitch class, but may include other notes.
export function compactGrip(frets,tuning,pcs,{minimum=3,layout=planFingering,score}={}) {
  const notes=fretNotes(frets,tuning);
  pitches(pcs,12); bounded(minimum,1,tuning.length);
  if (!pcs.length||pcs.some(n=>n>11)||typeof score!=="function"||typeof layout!=="function")
    throw RangeError("Invalid compact grip");
  if (notes.length<minimum) return null;
  let best=null;
  for (let start=0;start<tuning.length;start++) for (let end=start+minimum;end<=tuning.length;end++) {
    const row=frets.map((f,i)=>i>=start&&i<end?f:null);
    const active=row.filter(f=>f!==null);
    if (active.length<minimum) continue;
    const present=new Set(fretNotes(row,tuning).map(n=>n%12));
    if (!pcs.every(pc=>present.has(pc))||!layout(row.slice())) continue;
    const span=Math.max(...active)-Math.min(...active);
    const value=score({span,count:active.length,start,end});
    if (!Number.isFinite(value)) throw RangeError("Invalid compact score");
    if (!best||value>best.score) best={frets:row,score:value};
  }
  return best;
}

// Observe even incomplete or muted shapes without imposing fingering rules.
export function describeGrip(frets,tuning,root=0,tones=[]) {
  bounded(root,0,11);
  if (!Array.isArray(tones)||tones.length>32||!Array.from(tones).every(Number.isSafeInteger))
    throw RangeError("Invalid grip intervals");
  const notes=fretNotes(frets,tuning);
  const expected=[...new Set(tones.map(n=>(n%12+12)%12))];
  const present=[...new Set(notes.map(n=>(n+12-root)%12))];
  const bass=notes.length?Math.min(...notes)%12:null;
  return {notes,bass,present,missing:expected.filter(n=>!present.includes(n)),
          extra:present.filter(n=>!expected.includes(n))};
}

// Place a shape relative to a common anchor. Preserve out-of-range positions
// for neck diagrams, but never pass them to the playable candidate search.
export function transposeGrip(frets,sourceRoot,root,{anchor=sourceRoot,octaves=0,maxFret=24}={}) {
  for (const pc of [sourceRoot,root,anchor]) bounded(pc,0,11);
  bounded(octaves,-10,10); bounded(maxFret,0,127);
  if (!Array.isArray(frets)) throw RangeError("Expected grip");
  bounded(frets.length,1,12);
  const base=(root+12-anchor)%12+12*octaves;
  const delta=base-(sourceRoot+12-anchor)%12;
  const row=Array.from(frets,f=>{
    if (f===null) return null;
    bounded(f,0,127);
    return f+delta;
  });
  const used=row.filter(f=>f!==null);
  if (!used.length) throw RangeError("Empty grip");
  const low=Math.min(...used),high=Math.max(...used);
  return {frets:row,base,delta,low,high,complete:low>=0&&high<=maxFret};
}

// Profiles contain only caller-selected numeric weights. Positive values
// reward, negative values penalize. Unspecified factors contribute nothing.
export function gripProfile({fingers=4,span=4,upperSpan=span,upperFrom=0,barre="auto",
    target=4,edgeCount=5,openThreshold=7,weights={}}={}) {
  bounded(fingers,1,12); bounded(span,0,127); bounded(upperSpan,0,127);
  bounded(upperFrom,0,127); bounded(target,1,12); bounded(edgeCount,1,12);
  bounded(openThreshold,1,127);
  if (!["auto","prefer","avoid"].includes(barre)||!weights||typeof weights!=="object"||Array.isArray(weights))
    throw RangeError("Invalid grip profile");
  const w={coverage:0,count:0,moves:0,omitted:0,added:0,stretch:0,fingers:0,
    inversion:0,openHigh:0,skipped:0,bar:0,span:0,deviation:0,edge:0};
  for (const [key,value] of Object.entries(weights)) {
    if (!Object.hasOwn(w,key)||!Number.isFinite(value)) throw RangeError("Invalid grip weight");
    w[key]=value;
  }
  const layout=frets=>planFingering(frets,{fingers,barre,
    span:frets.some(f=>f>0&&f<upperFrom)?span:upperSpan});
  const compact=({span,count,start})=>w.span*span+w.deviation*Math.abs(count-target)+
    w.edge*(start===0&&count>=edgeCount);
  function score(root) {
    bounded(root,0,11);
    return ({coverage,count,moves,omitted,added,layout,bass,frets,skipped})=>
      w.coverage*coverage+w.count*count+w.moves*moves+w.omitted*omitted+w.added*added+
      w.stretch*layout.stretch+w.fingers*(layout.fingers-1)+w.inversion*(bass!==root)+
      w.openHigh*(frets.includes(0)&&frets.some(f=>f>=openThreshold))+w.skipped*skipped+
      w.bar*Number(!!layout.bar);
  }
  function inspect(frets) {
    const plan=layout(frets);
    const used=frets.filter(f=>f!==null);
    return {plan,low:used.length?Math.min(...used):null,high:used.length?Math.max(...used):null,
      exceedsFingers:barre==="avoid"&&used.filter(f=>f>0).length>fingers};
  }
  return {layout,compact,score,inspect};
}

// Keep authored order, then fill unused slots with distinct nearby variants.
// A returned index points into the caller's library, never copied metadata.
export function planGrips(source,tuning,root,tones,{library=[],anchor=root,octaves=0,
    search=true,keep=8,maxFret=24,reach=1,limit=100000,profile={},required=tones,
    minimum=1,bass=null}={}) {
  if (!Array.isArray(library)||library.length>4096||typeof search!=="boolean")
    throw RangeError("Invalid grip library");
  pitches(tuning,12); bounded(tuning.length,1,12);
  const {layout,score}=gripProfile(profile);
  const options={required,minimum,bass,layout};
  const check=gripCheck(tuning,root,tones,options);
  bounded(anchor,0,11); bounded(octaves,-10,10); bounded(keep,1,512);
  bounded(maxFret,0,127-Math.max(...tuning)); bounded(reach,0,127); bounded(limit,1,10000000);
  if (!fretNotes(source,tuning).length||source.some(f=>f>maxFret)) throw RangeError("Invalid starting grip");
  const items=[],seen=new Set();
  for (const [index,row] of library.entries()) {
    if (!Array.isArray(row?.frets)||row.frets.length!==tuning.length) throw RangeError("Invalid grip entry");
    const {complete,frets,delta}=transposeGrip(row.frets,row.root,root,{anchor,octaves,maxFret});
    const key=frets.join();
    if (!complete||seen.has(key)||items.length===keep) continue;
    const fit=check(frets);
    if (!fit) continue;
    seen.add(key);
    items.push({...fit,frets,index,delta});
  }
  if (!search||items.length===keep) return {items,visited:0,truncated:false};
  const result=gripVariants(source,tuning,root,tones,{...options,keep:keep-items.length,
    reach,limit,maxFret,score:score(root),exclude:items.map(row=>row.frets)});
  return {...result,items:items.concat(result.items)};
}

// A reusable numeric policy for catalogues whose first item and later
// discoveries use different bonuses. The caller controls group labels.
export function rankByDiversity(items,{first=0,newGroup=0,distance=0,cap=128,epsilon=0}={}) {
  if (![first,newGroup,distance,cap].every(Number.isFinite)||cap<0)
    throw RangeError("Invalid diversity profile");
  return rankVoicings(items,{epsilon,bonus:row=>
    (row.newGroup?(row.rank?newGroup:first):0)+Math.min(row.distance??0,cap)*distance});
}

// Rank physical course assignments for an ordered chord. A stopped/open
// pair may have zero hand stretch but a large position difference.
export function planCourses(root,intervals,tuning,{lo=0,hi=127,shift,bassIndex=0,
    positionGap=127,goal=1,weights={},assignment,...search}={}) {
  bounded(root,0,11); bounded(lo,0,127); bounded(hi,lo,127);
  bounded(positionGap,0,127); bounded(goal,1,12); bounded(bassIndex,0,127);
  if (!Array.isArray(intervals)||intervals.length>128||(shift!==undefined&&!Number.isFinite(shift))||
      !weights||typeof weights!=="object"||Array.isArray(weights))
    throw RangeError("Invalid course profile");
  const pcs=patternClasses(root,intervals);
  const bass=patternClasses(root,[intervals[bassIndex%intervals.length]])[0];
  const target=Math.max(lo,Math.min(hi,(lo+hi)/2+(shift??0)));
  const w={coverage:0,center:0,width:0,highest:0,bass:0,count:0,deviation:0,root:0};
  for (const [key,value] of Object.entries(weights)) {
    if (!Object.hasOwn(w,key)||!Number.isFinite(value)) throw RangeError("Invalid course weight");
    w[key]=value;
  }
  if (assignment!==undefined) assignCourses([],tuning,assignment);
  return searchCourses(pcs,tuning,{...search,lo,hi,target:shift===undefined?undefined:target,score:({notes,active,covered,highestFret})=>{
    if (positionGap<127) {
      const stops=active.map(a=>a.fret);
      if (Math.max(...stops)-Math.min(...stops)>positionGap) return null;
    }
    if (assignment!==undefined&&!assignCourses(notes,tuning,assignment)) return null;
    const low=notes[0],high=notes.at(-1);
    return covered*w.coverage+Math.abs((low+high)/2-target)*w.center+(high-low)*w.width+
      highestFret*w.highest+(low%12===bass?w.bass:0)+notes.length*w.count+
      Math.abs(notes.length-goal)*w.deviation+(notes.some(n=>n%12===root)?w.root:0);
  }});
}

// Allocate independent performers from a cyclic register palette. Share
// repeated searches and expose whether any shortlist or visit cap was hit.
export function planCourseParts(root,intervals,tuning,{variants=[{}],startIndex=0,
    playerStep=1,attemptStep=1,players=1,attempts=1,spacing=0,center,
    repeatCost=0,allowRepeat=true,...options}={}) {
  bounded(players,1,32); bounded(attempts,1,32);
  if (!Array.isArray(variants)||!variants.length||variants.length>128||
      typeof allowRepeat!=="boolean"||!Number.isFinite(repeatCost)||repeatCost<0||
      !Number.isFinite(spacing)) throw RangeError("Invalid course ensemble");
  bounded(startIndex,0,variants.length-1); bounded(playerStep,0,127); bounded(attemptStep,0,127);
  const middle=center===undefined?((options.lo??0)+(options.hi??127))/2:center;
  if (!Number.isFinite(middle)||middle<0||middle>127) throw RangeError("Invalid ensemble center");
  for (const row of variants) {
    if (!row||typeof row!=="object"||Array.isArray(row)||
        Object.keys(row).some(k=>k!=="shift"&&k!=="bassIndex")||
        (row.shift!==undefined&&!Number.isFinite(row.shift))) throw RangeError("Invalid course variant");
    if (row.bassIndex!==undefined) bounded(row.bassIndex,0,127);
  }
  let visited=0,truncated=false;
  const cache=new Map();
  const parts=chooseParts(players,attempts,(player,attempt)=>{
    const index=(startIndex+player*playerStep+attempt*attemptStep)%variants.length;
    if (!cache.has(index)) {
      const result=planCourses(root,intervals,tuning,{...options,...variants[index]});
      visited+=result.visited;
      truncated=truncated||result.truncated;
      cache.set(index,result.best);
    }
    const best=cache.get(index);
    if (!best) return null;
    const {notes}=best;
    const mean=notes.reduce((sum,n)=>sum+n,0)/notes.length;
    const aim=middle+(player-(players-1)/2)*spacing;
    return {notes,allowRepeat,repeatCost,score:-Math.abs(mean-aim)};
  });
  return {parts,visited,truncated};
}
