import {chordProfile,scaleNotes} from "./scales.mjs";
import {analyzeChart,analyzeHarmony,analyzeLanes} from "./chart.mjs";

const phrase = new Set(["major_pent","minor_pent","blues","blues_tonic","song_mode","bebop_major","bebop_dominant"]);
const inside = new Set(["ionian","dorian","mixolydian","aeolian","locrian","major_pent","minor_pent"]);
const tense = new Set(["altered","phrygian_dominant","half_whole","whole_half","whole_tone"]);
const chromatic = new Set([...tense,"lydian_dominant","lydian_augmented","mixolydian_b6","dorian_b2"]);
const mod = x => (x%12+12)%12;
const distance = (a,b) => Math.abs(mod(a-b+6)-6);
const conflicts = s => s.missing.length+s.extra.length+s.melOutside.length;

function rootOf({step,alter=0}) {
  if (typeof step !== "string" || step.length !== 1 || !"CDEFGAB".includes(step) ||
      !Number.isInteger(alter) || Math.abs(alter)>2) throw RangeError("Invalid tonic");
  return mod("C D EF G A B".indexOf(step)+alter);
}

function describe(row) {
  if (!row.context.chord) return {base:null,pcs:[],guides:[]};
  const {base,pcs,offsets,family} = chordProfile(row.context.chord);
  const guides = offsets.filter(n=>[3,4,10,11].includes(n)).map(n=>mod(base+n));
  return {base,pcs,guides,offsets,family,dominant:family==="dominant",
          third:offsets.includes(3)||offsets.includes(4),minor:["minor","minorMajor","halfDim"].includes(family)};
}

function styleContext(row) {
  const {chord,key}=row.context;
  const id=key?.mode==="major"?"ionian":key?.mode==="minor"?"aeolian":key?.mode.replace(" ","_");
  return {id:row.id,family:row.harmony.family,intervals:[...row.harmony.offsets],cadence:row.cadence,
    substitute:row.substitute,minorResolution:row.minorResolution,
    blues:row.harmony.dominant && !!row.bluesTonic && [0,5,7].includes(mod(row.harmony.base-rootOf(row.bluesTonic))),
    key:key?{mode:key.mode,root:rootOf(key.tonic),pcs:scaleNotes(id,key.tonic,chord).map(x=>x.pc)}:null,
    estimate:row.estimate?{confidence:row.estimate.confidence,pcs:[...row.estimate.pcs]}:null};
}

function approachBonus(row,s,approach) {
  if (approach==="key") {
    const outside = row.context.key ? s.keyOutside.length :
      row.estimate ? s.pcs.filter(p=>!row.estimate.pcs.includes(p)).length : null;
    if (outside===null) return 0;
    const amount = (s.pcs.length-outside)/s.pcs.length*16-outside*(row.minorResolution?1.5:2.2);
    if (!row.context.key) return amount*(row.estimate.confidence==="moderate"?0.55:0.25);
    return amount+(s.id==="song_mode"?12:0);
  }
  if (approach==="performance") {
    if (s.id==="song_mode") return 25;
    if (phrase.has(s.id)) return s.id.endsWith("_pent")?19:s.id.startsWith("bebop")?18:17;
    if (row.cadence && chromatic.has(s.id)) return 2;
  }
  return 0;
}

function local(row,s,strategy) {
  let value = s.score-10*conflicts(s);
  if (strategy==="smooth") {
    value -= Math.min(5,s.keyOutside.length)*1.5;
    if (inside.has(s.mode)) value++;
  }
  if (strategy==="tension" && row.harmony.dominant && tense.has(s.mode)) {
    value += row.cadence || row.substitute ? (s.id==="altered"?10:7) : -4;
  }
  return value;
}

function connection(left,right,a,b,strategy) {
  if (!left || !right || !a.pcs.length || !b.pcs.length || left.endTick!==right.startTick || left.context.keyEvent!==right.context.keyEvent)
    return 0;
  return connectionMetrics(left,right,a,b,strategy).total;
}

function connectionMetrics(left,right,a,b,strategy) {
  const shared = a.pcs.filter(p=>b.pcs.includes(p)).length;
  const near = (p,d) => right.harmony.pcs.some(q=>distance(p,q)===d);
  const approaches = a.pcs.filter(p=>!left.harmony.pcs.includes(p)&&near(p,1)).length;
  const resolved = left.harmony.guides.filter(p=>right.harmony.pcs.some(q=>distance(p,q)<=2)).length;
  const continuity = (shared-3)*({smooth:2.1,balanced:1.3,tension:0.75})[strategy];
  const moving = left.cadence && strategy==="tension";
  const pull = Math.min(3,approaches)*(moving?2.7:left.cadence?1.5:0.55) + (moving&&tense.has(a.mode)?2:0);
  const total=Math.max(-9,Math.min(15,continuity+pull+Math.min(2,resolved)*0.6));
  const sharedChord=left.harmony.pcs.filter(p=>right.harmony.pcs.includes(p)).length;
  return {total,shared,sharedChord,chromatic:approaches,resolved,dominant:left.cadence};
}

// A host can compare a manual pair without modifying the optimized path.
export function scaleConnection(chord,scale,next,nextScale,strategy="balanced") {
  if (!["smooth","balanced","tension"].includes(strategy)) throw RangeError("Unknown strategy");
  if (!chord || !next || !scale || !nextScale) throw RangeError("Expected a pair of chords and scales");
  requireClasses(scale.pcs);
  requireClasses(nextScale.pcs);
  const a=describe({context:{chord}}), b=describe({context:{chord:next}});
  const cadence=a.dominant && mod(a.base-b.base)===7;
  return connectionMetrics({harmony:a,cadence},{harmony:b},scale,nextScale,strategy);
}

function inScope(e,row,target) {
  return e.start<row.endTick && row.startTick<e.start+e.duration &&
    (target!=="harmony" || !e.targets?.length || e.targets.some(t=>t.type==="chord" && t.id===row.id));
}

function identify(scale,candidates) {
  const root = rootOf(scale.tonic);
  const pcs = [...new Set(scale.intervals.map(n=>mod(root+mod(n))))].sort((a,b)=>a-b);
  const indices=[];
  candidates.forEach((s,i)=>{
    if (s.pcs.length===pcs.length && s.pcs.every(p=>pcs.includes(p))) indices.push(i);
  });
  return {root,pcs,indices};
}

export function matchScale(scale,candidates) {
  if (!scale?.tonic || !Array.isArray(scale.intervals) || !scale.intervals.length ||
      !Array.from(scale.intervals).every(Number.isSafeInteger) || !Array.isArray(candidates))
    throw RangeError("Expected scale and candidates");
  for (const s of candidates) requireClasses(s?.pcs);
  return identify(scale,candidates);
}

export function savedScaleInfo(chord,entries,candidates=[],target="harmony") {
  if (!chord || !Array.isArray(entries) || typeof target!=="string" || !target)
    throw RangeError("Expected a chord, placements and target");
  validateEntries([chord]);
  const row={id:chord.id,startTick:chord.start,endTick:chord.start+chord.duration};
  const indices=[], active=[];
  entries.forEach((e,i)=>{
    if (target==="harmony" || e?.type==="improvisation") {
      if (!e) throw RangeError("Invalid placement");
      active.push(e);
      if (inScope(e,row,target)) indices.push(i);
    }
  });
  validateEntries(active);
  if (!indices.length) return {status:"none",indices};
  const e=entries[indices[0]];
  if (indices.length!==1 || e.start!==chord.start || e.duration!==chord.duration)
    return {status:"overlap",indices};
  const scale=target==="harmony"?e:e.parameters?.pitchSource?.scale;
  if (!scale?.tonic || !Array.isArray(scale.intervals) || !scale.intervals.length ||
      !Array.from(scale.intervals).every(Number.isSafeInteger)) return {status:"custom",indices};
  return {status:"exact",indices,match:matchScale(scale,candidates),protected:protectedScale(e,target)};
}

function protectedScale(e,target) {
  return target==="harmony" ? !!(e.targets?.length>1) : e.parameters?.pitchSource?.type!=="explicitScale";
}

function savedAt(row,entries,target) {
  const matching = entries.filter(e=>inScope(e,row,target));
  if (!matching.length) return {status:"none"};
  const e = matching[0];
  if (matching.length!==1 || e.start!==row.startTick || e.start+e.duration!==row.endTick)
    return {status:"overlap"};
  const scale = target==="harmony"?e:e.parameters?.pitchSource?.scale;
  if (!scale?.tonic || !Array.isArray(scale.intervals) || !scale.intervals.length ||
      !scale.intervals.every(Number.isSafeInteger)) return {status:"custom",id:e.id};
  const {root,pcs,indices}=identify(scale,row.candidates);
  const match=row.candidates[indices[0]];
  const protectedScope=protectedScale(e,target);
  return {status:"exact",id:e.id,protected:protectedScope,scale:match??{id:"fixed",root,tonic:{...scale.tonic},pcs,score:64,
    missing:[],extra:[],melOutside:[],keyOutside:[]}};
}

function eligible(s,options) {
  if (s.extra.length || s.melOutside.length) return false;
  if (options.target==="harmony" && phrase.has(s.id)) return false;
  const expressive = options.target!=="harmony" && options.approach==="performance" && options.allowExpressive;
  if (s.id==="song_mode") return expressive && !s.missing.length;
  return !s.missing.length || (expressive && phrase.has(s.id));
}

function optimize(rows,opts) {
  // Keep a predecessor for each candidate. Local winners can lose once the
  // following chord supplies evidence for a different resolution.
  const layers = [];
  for (const [i,row] of rows.entries()) {
    const prior = layers[i-1];
    const safe = row.scored.filter(x=>eligible(x.scale,opts));
    let pool = safe.length?safe:row.scored.filter(x=>opts.target!=="harmony" || !phrase.has(x.scale.id));
    if (opts.lockExisting && row.saved.scale) {
      const scale = row.saved.scale;
      pool = [pool.find(x=>x.scale===scale) ?? {scale,value:local(row,scale,opts.strategy)}];
    }
    if (!pool.length) pool=[{scale:{id:null,pcs:[],missing:[],extra:[],melOutside:[]},value:0}];
    const layer = [...pool].sort((a,b)=>b.value-a.value).map(({scale,value})=>{
      let total = prior?-Infinity:value, parent = -1;
      prior?.forEach((option,j)=>{
        const trial = option.total+connection(rows[i-1],row,option.scale,scale,opts.strategy)+value;
        if (trial>total) { total=trial; parent=j; }
      });
      return {total,parent,scale};
    });
    layers.push(layer);
  }
  let index = -1;
  for (let i=layers.length-1;i>=0;--i) {
    const layer = layers[i];
    if (index<0) index=layer.reduce((j,x,k)=>x.total>layer[j].total?k:j,0);
    rows[i].choice=layer[index].scale;
    index=layer[index].parent;
  }
}

function assignment(row,opts,referenced) {
  const {saved,choice:s} = row;
  if (opts.mode==="fill" && saved.status!=="none")
    return saved.status==="overlap"?"overlap":"preserved";
  if (!row.candidates.length) return "unsupported";
  if (row.keyChanges.length || (!row.context.key && !row.harmony.third)) return "caution";
  if (saved.status==="overlap") return "overlap";
  if (saved.status==="custom" || saved.protected || (opts.lockExisting && saved.scale)) return "preserved";
  if (referenced.has(saved.id)) return "referenced";
  if (!eligible(s,opts) || (opts.adherence==="strict" && (s.missing.length || s.id==="song_mode")))
    return "caution";
  return saved.id?"replace":"apply";
}

function selectEntries(score,target) {
  if (target==="harmony") return score.harmony.scales??[];
  const matches = score.tracks.filter(t=>t.id===target);
  const drums = ["drum","drums","percussion"];
  if (matches.length!==1 || [matches[0].trackType,matches[0].type,matches[0].role].some(x=>drums.includes(x)))
    throw RangeError("Expected a unique pitched track");
  return (matches[0].directions??[]).filter(e=>e.type==="improvisation");
}

function validateEntries(entries) {
  const ids = new Set();
  if (!Array.isArray(entries)) throw RangeError("Expected placements");
  for (const e of entries) {
    if (typeof e.id!=="string" || !e.id || ids.has(e.id) || !Number.isSafeInteger(e.start) ||
        e.start<0 || !Number.isSafeInteger(e.duration) || e.duration<1 ||
        !Number.isSafeInteger(e.start+e.duration)) throw RangeError("Invalid or duplicate placement");
    ids.add(e.id);
  }
}

function definition(s) {
  return {tonic:{step:s.tonic.step,alter:s.tonic.alter??0},intervals:s.pcs.map(p=>mod(p-s.root))};
}

// styleWeights is host-owned data indexed by chord ID and scale ID.
// No product-specific presets, scripts or network access are required.
export function planScales(score,options={},style=null) {
  return planRows(score,options,style,false);
}

function planRows(score,options,style,interactive) {
  if (!options || typeof options!=="object" || Array.isArray(options)) throw RangeError("Expected options");
  if (style!==null && (typeof style!=="function" || options.styleWeights!==undefined))
    throw RangeError("Supply a host callback or a weight table");
  const opts = {target:"harmony",strategy:"balanced",approach:"chord",allowExpressive:false,
    mode:"fill",adherence:"preferred",lockExisting:options.mode!=="replace",styleWeights:{}};
  if (Object.keys(options).some(k=>!Object.prototype.hasOwnProperty.call(opts,k))) throw RangeError("Unknown planning field");
  Object.assign(opts,options);
  if (!["smooth","balanced","tension"].includes(opts.strategy) ||
      !["chord","key","performance"].includes(opts.approach) ||
      !["fill","replace"].includes(opts.mode) || !["preferred","strict"].includes(opts.adherence) ||
      typeof opts.allowExpressive!=="boolean" || typeof opts.lockExisting!=="boolean" ||
      typeof opts.target!=="string" || !opts.target || !opts.styleWeights ||
      typeof opts.styleWeights!=="object" || Array.isArray(opts.styleWeights))
    throw RangeError("Invalid scale plan options");
  const rows = interactive ? analyzeLanes(score) : analyzeChart(score,{includeContext:true,skipUnknown:true});
  const entries = selectEntries(score,opts.target);
  validateEntries(entries);
  if (entries.length*rows.length>8000000) throw RangeError("Too many placement comparisons");
  const referenced = new Set();
  if (opts.target==="harmony") for (const track of score.tracks) for (const d of track.directions??[]) {
    const src=d.parameters?.pitchSource;
    if (src?.type==="harmonyScales") for (const id of src.scaleIds??[]) referenced.add(id);
  }
  const byId = new Map(rows.map(row=>[row.id,row]));
  for (const [id,weights] of Object.entries(opts.styleWeights)) {
    if (!byId.has(id) || !weights || typeof weights!=="object" || Array.isArray(weights))
      throw RangeError("Unknown chord ID or invalid weights");
    for (const [name,value] of Object.entries(weights)) {
      if (!byId.get(id).candidates.some(s=>s.id===name) || !Number.isFinite(value) || Math.abs(value)>100)
        throw RangeError("Invalid style weight or candidate");
    }
  }
  for (const row of rows) row.harmony=describe(row);
  for (const [i,row] of rows.entries()) {
    const next=rows[i+1];
    const motion=row.harmony.dominant && next?.startTick===row.endTick && next.harmony.base!==null ?
      mod(row.harmony.base-next.harmony.base):null;
    row.cadence=motion===7;
    row.substitute=motion===1;
    row.minorResolution=row.cadence && next.harmony.minor;
    row.saved=savedAt(row,entries,opts.target);
    const weights=Object.prototype.hasOwnProperty.call(opts.styleWeights,row.id)?opts.styleWeights[row.id]:{};
    row.scored=row.candidates.map(scale=>{
      const base=local(row,scale,opts.strategy);
      const approach=approachBonus(row,scale,opts.approach);
      const bonus=style ? style(styleContext(row),{id:scale.id,pcs:[...scale.pcs]},opts.approach)
        : Object.prototype.hasOwnProperty.call(weights,scale.id)?weights[scale.id]:0;
      if (!Number.isFinite(bonus) || Math.abs(bonus)>100) throw RangeError("Invalid style bonus");
      return {scale,base,approach,style:bonus,value:base+approach+bonus};
    });
  }
  optimize(rows,opts);
  return rows.map((row,i)=>{
    const prev=rows[i-1], next=rows[i+1];
    const ranked=row.scored.map(({scale,base,approach,style})=>{
      const left=connection(prev,row,prev?.choice,scale,opts.strategy);
      const right=connection(row,next,scale,next?.choice,opts.strategy);
      const score=Math.round((base+left+right+approach+style)*10)/10;
      return {scale,score,base,approach,style,left,right};
    }).sort((a,b)=>b.score-a.score);
    const action=assignment(row,opts,referenced);
    const proposal=["apply","replace"].includes(action)?{
      target:opts.target,existingId:row.saved.id??null,start:row.startTick,duration:row.endTick-row.startTick,
      ...definition(row.choice),...(opts.target!=="harmony" && {adherence:opts.adherence})}:null;
    const issues=[];
    if (row.keyChanges.length) issues.push("key-change");
    if (!row.candidates.length) issues.push("unsupported");
    else if (!row.context.key && !row.harmony.third) issues.push("unresolved-quality");
    if (["overlap","custom"].includes(row.saved.status)) issues.push(row.saved.status);
    if (conflicts(row.choice)) issues.push("tone-conflict");
    if (row.saved.status==="none" && row.candidates.length>1 &&
        row.candidates[0].score-row.candidates[1].score<7) issues.push("alternative");
    const review = issues.some(x=>["key-change","unresolved-quality","overlap","unsupported"].includes(x)) ? "conflict" :
      row.saved.status==="exact" ? null : conflicts(row.choice) ? "conflict" :
      issues.includes("alternative") ? "alternative" : null;
    const details=interactive ? {candidates:row.candidates,chord:row.context.chord,melody:row.melody,noteCount:row.noteCount,
      keyChanges:row.keyChanges,context:row.context.chord?styleContext(row):null} : {};
    return {...details,id:row.id,startTick:row.startTick,endTick:row.endTick,choice:row.choice.id===null?null:row.choice,review,
      chordClasses:row.harmony.pcs,guideClasses:row.harmony.guides,reference:row.saved.scale??ranked[0]?.scale??null,
      saved:row.saved.status,ranked,action,issues,proposal};
  });
}

// Revision 1 add-only exchange. Clip to the requested interval, subtract
// every occupied span, and leave final ID/freshness checks to the host.
export function proposeScales(context) {
  const {ppq,startTick,endTick,chords,scales}=context;
  if (!Array.isArray(chords) || !Array.isArray(scales) || chords.length+scales.length>4096)
    throw RangeError("Expected bounded harmony placements");
  if (![ppq,startTick,endTick].every(Number.isSafeInteger) || ppq<1 || startTick<0 || endTick<=startTick)
    throw RangeError("Invalid scale context");
  validateEntries(chords);
  validateEntries(scales);
  const rows=analyzeHarmony(chords);
  const occupied=[...scales].sort((a,b)=>a.start-b.start);
  const reserved=new Set([...scales,...chords].map(e=>e.id));
  const additions=[];
  let index=0;
  for (const row of rows) {
    if (!row.candidates.length) continue;
    let left=Math.max(startTick,row.startTick);
    const right=Math.min(endTick,row.endTick);
    const add=end=>{
      if (left>=end) return;
      const base="scale.sdk."+left;
      let id=base, suffix=0;
      while (reserved.has(id)) id=base+"."+(++suffix);
      reserved.add(id);
      additions.push({id,start:left,duration:end-left,...definition(row.candidates[0])});
    };
    while (left<right && index<occupied.length && occupied[index].start<right) {
      const span=occupied[index];
      add(span.start);
      left=Math.max(left,span.start+span.duration);
      if (left<=right) ++index;
    }
    add(right);
  }
  if (JSON.stringify(additions).length>65536) throw RangeError("Narrow the proposal range");
  return additions;
}

// Resolve the first compatible ranked scale per chord against the host's
// ordered interval catalogue. Never return a partial set of assignments.
export function selectAssignments(score,catalog,options={},style=null) {
  if (!Array.isArray(catalog) || !catalog.length || catalog.length>1024)
    throw RangeError("Expected a host scale catalogue");
  const indices=new Map();
  for (const [i,intervals] of catalog.entries()) {
    if (!Array.isArray(intervals) || intervals[0]!==0 || intervals.length>12 ||
        !intervals.every((x,k)=>Number.isInteger(x) && x<=11 && (!k || x>intervals[k-1])))
      throw RangeError("Expected ascending scale intervals from zero");
    const key=intervals.join();
    if (!indices.has(key)) indices.set(key,i);
  }
  const rows=planScales(score,options,style);
  if (!rows.length) throw RangeError("No chords");
  const order=new Map(score.harmony.chords.map((c,i)=>[c.id,i]));
  return rows.map(row=>{
    for (const {scale} of row.ranked) {
      const mode=indices.get(definition(scale).intervals.join());
      if (mode!==undefined) return {id:row.id,index:order.get(row.id),root:scale.root,mode,
        candidate:scale.id,issues:row.issues,conflicts:conflicts(scale),planAction:row.action};
    }
    throw RangeError("No compatible scale for "+row.id);
  }).sort((a,b)=>a.index-b.index);
}

// Compare one ranked candidate with a pinned scale and the two adjacent
// selections. Keep pitch classes numeric so hosts control display spelling.
function requireClasses(pcs) {
  if (!Array.isArray(pcs) || !pcs.length || pcs.length>12 ||
      !Array.from(pcs).every(p=>Number.isInteger(p)&&p>=0&&p<12) || new Set(pcs).size!==pcs.length)
    throw RangeError("Expected distinct pitch classes");
}

export function comparePitchClasses(pcs,reference) {
  requireClasses(pcs);
  requireClasses(reference);
  return {added:pcs.filter(p=>!reference.includes(p)),common:pcs.filter(p=>reference.includes(p)),
          removed:reference.filter(p=>!pcs.includes(p))};
}

// Caller selects the two sonorities. This does not infer temporal adjacency.
export function scaleTransitions(chord,pcs,next,nextPcs) {
  requireClasses(pcs);
  requireClasses(nextPcs);
  const source=chordProfile(chord), target=chordProfile(next);
  const guides=source.offsets.filter(n=>[3,4,10,11].includes(n)).map(n=>mod(source.base+n));
  return transitionRows(source.pcs,guides,pcs,target.pcs,nextPcs);
}

function transitionRows(chord,guides,pcs,target,nextPcs) {
  const moves=[];
  if (target.length) {
    const source=new Set(guides);
    for (const pc of pcs)
      if (!chord.includes(pc) && target.some(p=>distance(pc,p)===1)) source.add(pc);
    for (const from of source) {
      const to=target.reduce((a,b)=>distance(from,a)<=distance(from,b)?a:b);
      const delta=mod(to-from+5)-5;
      if (Math.abs(delta)<=2) moves.push({from,to,delta,kind:chord.includes(from)?"guide":"approach",
        inNext:nextPcs.includes(to)});
    }
    moves.sort((a,b)=>a.kind===b.kind?Math.abs(a.delta)-Math.abs(b.delta):a.kind==="guide"?-1:1);
  }
  return moves.slice(0,8);
}

export function inspectSelection(rows,id,candidateId,pinned=null) {
  const index=rows.findIndex(r=>r.id===id);
  const current=rows[index];
  const selected=current?.ranked.find(r=>r.scale.id===candidateId)?.scale;
  if (!selected) throw RangeError("Unknown chord or scale candidate");
  const reference=pinned??current.reference.pcs;
  const {added,common,removed}=comparePitchClasses(selected.pcs,reference);
  const matrix=rows.slice(Math.max(0,index-1),index+2).map(r=>({
    id:r.id,selected:r===current,assigned:r.saved!=="none",chord:[...r.chordClasses],
    scale:[...(r===current?selected:r.choice)?.pcs??[]]
  }));
  const next=rows[index+1];
  const moves=next?.choice ? transitionRows(current.chordClasses,current.guideClasses,
    selected.pcs,next.chordClasses,next.choice.pcs) : [];
  return {added,common,removed,matrix,moves,adjacent:current.endTick===next?.startTick};
}

// Hosts resolve enabled notes and source clocks before submitting pitched
// gates. Sort once, then binary-search sustained gates on every selection.
export function indexPitchGates(parts) {
  if (!Array.isArray(parts)) throw RangeError("Expected pitched parts");
  const seen=new Set();
  const index=parts.map(({id,gates})=>{
    if (typeof id!=="string" || !id || seen.has(id) || !Array.isArray(gates))
      throw RangeError("Invalid or duplicate part");
    seen.add(id);
    let through=0;
    const notes=gates.map(({pitch,startTick,endTick})=>{
      if (!Number.isInteger(pitch) || pitch<0 || pitch>127 ||
          !Number.isSafeInteger(startTick) || !Number.isSafeInteger(endTick) ||
          startTick<0 || endTick<=startTick) throw RangeError("Invalid pitched gate");
      return {startTick,endTick,pc:pitch%12};
    }).sort((a,b)=>a.startTick-b.startTick);
    for (const n of notes) n.through=through=Math.max(through,n.endTick);
    return {id,notes};
  });
  return (startTick,endTick,pcs)=>{
    if (!Number.isSafeInteger(startTick) || !Number.isSafeInteger(endTick) ||
        startTick<0 || endTick<=startTick || !Array.isArray(pcs) || !pcs.length ||
        pcs.length>12 || !Array.from(pcs).every(p=>Number.isInteger(p)&&p>=0&&p<12) ||
        new Set(pcs).size!==pcs.length) throw RangeError("Invalid range or pitch classes");
    const mask=new Set(pcs);
    return index.map(({id,notes})=>{
      let first=0, last=notes.length, inside=0, total=0;
      while (first<last) {
        const mid=Math.floor((first+last)/2);
        if (notes[mid].through<=startTick) first=mid+1;
        else last=mid;
      }
      const outside=new Set();
      for (let i=first;i<notes.length && notes[i].startTick<endTick;i++) {
        const n=notes[i];
        const ticks=Math.min(endTick,n.endTick)-Math.max(startTick,n.startTick);
        if (ticks<=0) continue;
        total+=ticks;
        if (!Number.isSafeInteger(total)) throw RangeError("Unsafe aggregate tick weight");
        if (mask.has(n.pc)) inside+=ticks;
        else outside.add(n.pc);
      }
      return {id,inside,total,percent:total?Math.round(100*inside/total):-1,
        outside:[...outside].sort((a,b)=>a-b)};
    });
  };
}

function describeCandidate(row,rank) {
  const s=rank.scale;
  const notes=scaleNotes(s.mode,s.tonic,row.chord);
  const root=rootOf(row.chord.root);
  const absolute=offsets=>offsets.map(n=>mod(root+n));
  const flags=[];
  if (s.missing.length) flags.push("missing-chord");
  if (s.extra.length) flags.push("missing-color");
  if (s.melOutside.length) flags.push("outside-melody");
  if (row.context.intervals.includes(7) && !s.pcs.includes(mod(root+7))) flags.push("missing-fifth");
  if (row.context.intervals.includes(4) && s.pcs.includes(mod(root+5))) flags.push("natural-eleventh");
  if (s.id.startsWith("bebop")) flags.push("passing-tone");
  if (s.mode==="blues" && row.context.family==="dominant") flags.push("cross-relation");
  return {...rank,notes,flags,intervals:notes.map(n=>n.interval),
    missingClasses:absolute(s.missing),missingColors:absolute(s.extra)};
}

// The returned view is a snapshot. Selection and pinning never mutate the
// host or rerun the path search. Use a new view when the source changes.
export function reviewScales(lanes,options={},style=null) {
  const rows=planRows(lanes,options,style,true);
  const byId=new Map(rows.map(r=>[r.id,r]));
  const summaries=rows.map(r=>({id:r.id,startTick:r.startTick,endTick:r.endTick,
    choice:r.choice?.id??null,review:r.review,issues:r.issues,action:r.action}));
  const copy=value=>JSON.parse(JSON.stringify(value));
  function rowFor(id) {
    const row=byId.get(id);
    if (!row) throw RangeError("Unknown chord ID");
    return row;
  }
  return {
    summaries:copy(summaries),
    candidates(id) {
      const row=rowFor(id);
      const {candidates,...detail}=row;
      return copy({...detail,ranked:row.ranked.map((rank,i)=>{
        const originalIndex=candidates.indexOf(rank.scale);
        return {...describeCandidate(row,rank),originalIndex,rankChange:originalIndex-i};
      })});
    },
    inspect(id,candidateId,pinned=null) {
      return inspectSelection(rows,id,candidateId,pinned);
    }
  };
}

// All edit intervals are half-open source ticks. The caller owns persistent
// IDs and must check source freshness before materializing the proposal.
function checkWindow(span) {
  if (!span || !Number.isSafeInteger(span.start) || !Number.isSafeInteger(span.end) ||
      span.start<0 || span.start>=span.end) throw RangeError("Invalid source window");
}

function mergeCuts(window,cuts) {
  checkWindow(window);
  if (!Array.isArray(cuts)) throw RangeError("Expected excluded ranges");
  const sorted=[];
  for (const cut of cuts) {
    checkWindow(cut);
    const start=Math.max(window.start,cut.start), end=Math.min(window.end,cut.end);
    if (start<end) sorted.push({start,end});
  }
  sorted.sort((a,b)=>a.start-b.start);
  const merged=[];
  for (const cut of sorted) {
    const prev=merged[merged.length-1];
    if (prev && cut.start<=prev.end) prev.end=Math.max(prev.end,cut.end);
    else merged.push(cut);
  }
  return merged;
}

function gaps(window,merged) {
  const out=[];
  let start=window.start;
  for (const cut of merged) {
    if (start<cut.start) out.push({start,end:cut.start});
    start=cut.end;
  }
  if (start<window.end) out.push({start,end:window.end});
  return out;
}

export function subtractRanges(window,cuts) {
  return gaps(window,mergeCuts(window,cuts));
}

export function planScaleRange(window,entries,mode="fill") {
  checkWindow(window);
  validateEntries(entries);
  if (!["fill","replace"].includes(mode)) throw RangeError("Unknown placement policy");
  const hits=[], protectedIds=[], blockers=[];
  for (const e of entries) {
    if (typeof e.locked!=="boolean") throw RangeError("Resolve placement protection first");
    const end=e.start+e.duration;
    if (end<=window.start || e.start>=window.end) continue;
    hits.push(e.id);
    if (e.locked) protectedIds.push(e.id);
    if (mode==="fill" || e.locked) blockers.push({start:e.start,end});
  }
  const protectedRanges=mergeCuts(window,blockers);
  const writable=gaps(window,protectedRanges);
  const writtenTicks=writable.reduce((n,r)=>n+(r.end-r.start),0);
  const protectedTicks=window.end-window.start-writtenTicks;
  const retained=[];
  if (mode==="replace") {
    let budget=2000000;
    for (const e of entries) {
      const end=e.start+e.duration;
      if (e.locked || end<=window.start || e.start>=window.end) continue;
      budget-=writable.length;
      if (budget<0) throw RangeError("Too many placement intersections");
      const pieces=subtractRanges({start:e.start,end},writable);
      if (pieces.length===1 && pieces[0].start===e.start && pieces[0].end===end) continue;
      retained.push({id:e.id,pieces});
    }
  }
  return {hits,protectedIds,protectedRanges,writable,retained,writtenTicks,protectedTicks,complete:protectedTicks===0};
}

// Accept a resolved harmony snapshot, including unknown chord labels.
export function inspectScaleRange(index,window,pcs) {
  checkWindow(window);
  requireClasses(pcs);
  return index.overlapping(window.start,window.end).map(row=>{
    const {id,chord,key}=row;
    const missing=chord ? [...new Set([...chord.essential,...chord.colors])]
      .map(n=>mod(chord.base+n)).filter(pc=>!pcs.includes(pc)) : [];
    const issue=!chord?"unsupported":!key && !chord.offsets.some(n=>n===3||n===4)?"open":null;
    return {id,start:Math.max(window.start,row.startTick),end:Math.min(window.end,row.endTick),
            missing,issue,keyChanges:row.keyChanges.filter(t=>t>window.start && t<window.end)};
  });
}

// Project resolved gates into a time index. Neighbours are restricted to
// one concrete clip on one track. No note or assignment is changed.
export function indexNoteEvidence(gates,ppq) {
  if (!Number.isSafeInteger(ppq)||ppq<1||!Array.isArray(gates))
    throw RangeError("Expected resolved gates and positive PPQ");
  const clips=new Map();
  const rows=gates.map((g,index)=>{
    checkWindow(g);
    if (typeof g.trackId!=="string"||!g.trackId||typeof g.clipId!=="string"||!g.clipId||
        !Number.isInteger(g.pitch)||g.pitch<0||g.pitch>127) throw RangeError("Invalid pitched gate");
    const {start,end,pitch,trackId,clipId}=g;
    const key=JSON.stringify([trackId,clipId]);
    if (!clips.has(key)) clips.set(key,[]);
    const row={index,start,end,pitch,trackId,pc:mod(pitch)};
    clips.get(key).push(row);
    return row;
  });
  for (const clip of clips.values()) {
    clip.sort((a,b)=>a.start-b.start||a.pitch-b.pitch);
    clip.forEach((r,i)=>{
      r.prev=clip[i-1];
      r.next=clip[i+1];
    });
  }
  rows.sort((a,b)=>a.start-b.start);
  let through=0;
  for (const row of rows) row.through=through=Math.max(through,row.end);
  return function evidence(window,chordClasses,scaleClasses,track=null) {
    checkWindow(window);
    if (chordClasses!==null) requireClasses(chordClasses);
    if (scaleClasses!==null) requireClasses(scaleClasses);
    if (track!==null && (typeof track!=="string"||!track)) throw RangeError("Invalid track");
    let lo=0,hi=rows.length;
    while (lo<hi) {
      const mid=Math.floor((lo+hi)/2);
      if (rows[mid].through<=window.start) lo=mid+1;
      else hi=mid;
    }
    const notes=[],counts={inside:0,approach:0,outside:0,chordGap:0,unresolved:0};
    for (let i=lo;i<rows.length && rows[i].start<window.end;i++) {
      const r=rows[i];
      if (r.end<=window.start || (track!==null && track!==r.trackId)) continue;
      const chordTone=!!chordClasses?.includes(r.pc),inside=!!scaleClasses?.includes(r.pc);
      const near=(other,gap)=>!!other && gap>=0 && gap<=ppq/3 &&
        Math.abs(other.pitch-r.pitch)<=2 && scaleClasses.includes(other.pc);
      const approach=!!scaleClasses && !inside && !chordTone && r.end-r.start<=ppq/2 &&
        (near(r.prev,r.start-r.prev?.end)||near(r.next,r.next?.start-r.end));
      const status=!scaleClasses?"unresolved":inside?"inside":chordTone?"chordGap":approach?"approach":"outside";
      counts[status]++;
      notes.push({index:r.index,chordTone,inside,approach,status,carried:r.start<window.start,
                  overlapStart:Math.max(window.start,r.start),overlapEnd:Math.min(window.end,r.end)});
    }
    const missingChordTones=scaleClasses && chordClasses ? chordClasses.filter(n=>!scaleClasses.includes(n)) : [];
    return {notes,counts,missingChordTones};
  };
}

// Explain the same key or performance weight used by the path scorer.
export function scaleFocus(scale,approach="chord",context={}) {
  if (!scale || typeof scale.id!=="string" || !scale.id ||
      !["chord","key","performance"].includes(approach) || !context)
    throw RangeError("Expected a scale and a supported approach");
  requireClasses(scale.pcs);
  const {key,estimate,cadence=false,minorResolution=false}=context;
  if (typeof cadence!=="boolean" || typeof minorResolution!=="boolean" ||
      (minorResolution && !cadence)) throw RangeError("Invalid resolution");
  const tonal=key??estimate;
  if (tonal) requireClasses(tonal.pcs);
  const outside=tonal?scale.pcs.filter(pc=>!tonal.pcs.includes(pc)):[];
  const row={context:{key},estimate,cadence,minorResolution};
  const bonus=approachBonus(row,{...scale,keyOutside:outside},approach);
  return {bonus,overlap:tonal?scale.pcs.length-outside.length:0,outside,
          source:key?"authored":estimate?"estimated":"none"};
}

// A directional difference, with no implicit tonic transposition.
export function rankScaleNeighbors(pcs,collections,{sameSize=true,includeExact=false,maxChanges=12,tieBreak}={}) {
  requireClasses(pcs);
  if (!Array.isArray(collections) || typeof sameSize!=="boolean" || typeof includeExact!=="boolean" ||
      !Number.isInteger(maxChanges) || maxChanges<0 || maxChanges>12 ||
      (tieBreak!==undefined && typeof tieBreak!=="function")) throw RangeError("Invalid neighbor query");
  const rows=[];
  for (const [index,other] of collections.entries()) {
    const {common:shared,added:outgoing,removed:incoming}=comparePitchClasses(pcs,other);
    const changes=Math.max(outgoing.length,incoming.length);
    if ((sameSize && pcs.length!==other.length) || (!includeExact && !changes) || changes>maxChanges) continue;
    const closest=incoming.length ? outgoing.reduce((sum,n)=>
      sum+Math.min(...incoming.map(m=>distance(n,m))),0) : 0;
    rows.push({index,shared,outgoing,incoming,changes,closest});
  }
  return rows.sort((a,b)=>a.changes-b.changes || b.shared.length-a.shared.length ||
    a.closest-b.closest || (tieBreak && tieBreak(a.index,b.index)) || a.index-b.index);
}

// Evaluate ordered preferences against chord tones. A separate bass affects containment only.
export function selectScalePattern(tones,patterns,{bass=null,rules=[],order=Object.keys(patterns??{})}={}) {
  requireClasses(tones);
  if (!patterns || typeof patterns!=="object" || !Array.isArray(rules) || !Array.isArray(order) ||
      (bass!==null&&(!Number.isInteger(bass)||bass<0||bass>11))) throw RangeError("Invalid scale query");
  const required=bass===null?tones:[...tones,bass];
  const ids=new Set();
  for (const rule of rules) {
    const {all=[],any=[],none=[],prefer}=rule??{};
    for (const list of [all,any,none]) {
      if (!Array.isArray(list)) throw RangeError("Invalid condition");
      if (list.length) requireClasses(list);
    }
    if (!Array.isArray(prefer)) throw RangeError("Expected scale IDs");
    if (all.every(n=>tones.includes(n)) && (!any.length||any.some(n=>tones.includes(n))) &&
        !none.some(n=>tones.includes(n))) for (const id of prefer) ids.add(id);
  }
  for (const id of order) ids.add(id);
  for (const id of ids) {
    if (typeof id!=="string" || !Object.hasOwn(patterns,id)) throw RangeError("Unknown pattern");
    const pcs=patterns[id];
    requireClasses(pcs);
    if (required.every(n=>pcs.includes(n))) return id;
  }
  return null;
}

// A melodic fit preference, independent of chord coverage and authored warnings.
export function scoreScaleFit(pcs,{key=null,estimate=null,weight=1,outsideCost=0,
  estimateFactor=0,base=0,minimum=-Number.MAX_VALUE,maximum=Number.MAX_VALUE,
  decimals=null}={}) {
  requireClasses(pcs);
  if (![weight,outsideCost,estimateFactor,base,minimum,maximum].every(Number.isFinite)||
      weight<0||outsideCost<0||estimateFactor<0||estimateFactor>1||minimum>maximum||
      (decimals!==null&&(!Number.isInteger(decimals)||decimals<0||decimals>6)))
    throw RangeError("Invalid scale preference");
  const reference=key??estimate;
  const source=key!=null?"key":estimate!=null?"estimate":"none";
  const factor=source==="key"?1:source==="estimate"?estimateFactor:0;
  const inside=reference==null?null:comparePitchClasses(pcs,reference).common.length;
  const outside=inside===null?null:pcs.length-inside;
  const fit=factor===0?0:(inside/pcs.length*weight-outside*weight*outsideCost)*factor;
  const raw=base+fit;
  const bounded=Math.max(minimum,Math.min(maximum,raw));
  const unit=10**(decimals??0);
  const bonus=decimals===null?bounded:Math.round(bounded*unit)/unit;
  if (!Number.isFinite(raw)||!Number.isFinite(bonus)) throw RangeError("Scale preference overflow");
  return {source,inside,outside,fit,raw,bonus};
}

// Caller-owned dictionaries. Match literal names, never executable expressions.
export function matchStyle(text,entries) {
  if (typeof text!=="string"||text.length>65536||!Array.isArray(entries)||entries.length>128)
    throw RangeError("Invalid style dictionary");
  const normalize=s=>s.toLowerCase().replace(/[‐‑‒–—−]/g,"-");
  const value=normalize(text);
  let found=null;
  for (const entry of entries) {
    const {id,words=[],fragments=[]}=entry??{};
    if (typeof id!=="string"||!id) throw RangeError("Invalid style id");
    for (const group of [words,fragments]) {
      if (!Array.isArray(group)||group.length>128) throw RangeError("Invalid style terms");
      for (const term of group) {
        if (typeof term!=="string"||!term||term.length>128) throw RangeError("Invalid style term");
        if (found!==null) continue;
        const name=normalize(term);
        for (let i=value.indexOf(name);i>=0;i=value.indexOf(name,i+1)) {
          if (group===fragments||(!/\w/.test(value[i-1]??"")&&!/\w/.test(value[i+name.length]??""))) {
            found=id;
            break;
          }
        }
      }
    }
  }
  return found;
}

// A style is data. Chord coverage, melody warnings and ranking stay separate.
export function scoreScaleRules(scale,context,policy={}) {
  const {id,pcs}=scale??{};
  const {family,intervals,lens="chord",key=null,estimate=null,cadence=false,
    minorResolution=false,substitute=false,blues=false}=context??{};
  if (!policy||typeof policy!=="object"||Array.isArray(policy)) throw RangeError("Invalid scale policy");
  const {rules=[],requireThirdOrKey=false,weight=0,outsideCost=0,estimateFactor=0,
    minimum,maximum,decimals}=policy;
  requireClasses(pcs);
  requireClasses(intervals);
  if (![id,family,lens].every(x=>typeof x==="string"&&x.length>0)||
      ![cadence,minorResolution,substitute,blues,requireThirdOrKey].every(x=>typeof x==="boolean")||
      !Array.isArray(rules)||rules.length>128) throw RangeError("Invalid scale rule context");
  const flags={cadence,minorCadence:cadence&&minorResolution,substitute,blues,authored:key!=null};
  const uncertain=requireThirdOrKey&&!flags.authored&&!intervals.some(n=>n===3||n===4);
  const fit=scoreScaleFit(pcs,{key,estimate,weight,outsideCost,estimateFactor});
  const applied=[];
  let raw=uncertain?0:fit.fit;
  for (const [index,rule] of rules.entries()) {
    if (!Number.isFinite(rule?.amount)) throw RangeError("Invalid scale rule weight");
    let match=!uncertain;
    for (const [name,value] of Object.entries(rule)) {
      if (name==="amount") continue;
      if (Object.hasOwn(flags,name)) {
        if (typeof value!=="boolean") throw RangeError("Invalid scale condition");
        if (flags[name]!==value) match=false;
      } else {
        if (!["ids","families","lenses"].includes(name)||!Array.isArray(value)||!value.length||
            value.length>128||!Array.from(value).every(x=>typeof x==="string"&&x.length))
          throw RangeError("Invalid scale selector");
        if (!value.includes(name==="ids"?id:name==="families"?family:lens)) match=false;
      }
    }
    if (match) {raw+=rule.amount;applied.push(index);}
  }
  const {bonus}=scoreScaleFit(pcs,{base:raw,minimum,maximum,decimals});
  return {bonus:uncertain?0:bonus,raw,fit,applied,uncertain};
}

// Pitch selection only. A host chooses the rhythmic slots and schedules audio.
export function comparisonTones(pcs,chord,reference=[]) {
  requireClasses(pcs);
  requireClasses(chord);
  if (!Array.isArray(reference)||reference.length) requireClasses(reference);
  const colors=pcs.filter(n=>!chord.includes(n));
  const distinct=colors.filter(n=>!reference.includes(n));
  const pool=distinct.length?distinct:colors.length?colors:pcs;
  return pool.map(pc=>({pc,different:!reference.includes(pc),chordTone:chord.includes(pc)}));
}

export function nearestPitch(pc,anchor,low=0,high=127) {
  if (!Number.isSafeInteger(pc)||![anchor,low,high].every(n=>Number.isInteger(n)&&n>=0&&n<=127)||low>high)
    throw RangeError("Invalid MIDI register");
  const first=low+mod(mod(pc)-low);
  if (first>high) return null;
  const last=first+12*Math.floor((high-first)/12);
  const lower=Math.max(first,Math.min(last,first+12*Math.floor((anchor-first)/12)));
  return lower+12<=last&&anchor-lower>6?lower+12:lower;
}

export function selectChordTone(intervals,priority,{fallback=null}={}) {
  requireClasses(intervals);
  if (!Array.isArray(priority)||priority.length>128||
      ![...priority,...(fallback===null?[]:[fallback])].every(n=>Number.isInteger(n)&&n>=0&&n<12))
    throw RangeError("Invalid interval preference");
  return priority.find(n=>intervals.includes(n))??fallback;
}

// A chromatic approach stays within the stated register. The caller chooses
// the preferred side and any turnaround point.
export function approachPitch(target,{step=1,above=false,turnAt=null,low=0,high=127}={}) {
  if (![target,low,high].every(n=>Number.isInteger(n)&&n>=0&&n<=127)||target<low||target>high||
      typeof above!=="boolean"||!Number.isInteger(step)||step<1||step>127||
      (turnAt!==null&&(!Number.isInteger(turnAt)||turnAt<0||turnAt>127)))
    throw RangeError("Invalid approach register");
  const delta=above!==(turnAt!==null&&target>=turnAt)?step:-step;
  return [target+delta,target-delta].find(n=>n>=low&&n<=high)??null;
}

// Review supplied evidence separately from deciding whether a write is safe.
export function reviewScaleChoice(scale,{intervals=null,authoredKey=false,keyChange=false,
  performance=false,allowExpressive=false}={}) {
  if (intervals!==null) requireClasses(intervals);
  if (![authoredKey,keyChange,performance,allowExpressive].every(v=>typeof v==="boolean"))
    throw RangeError("Invalid review policy");
  if (scale!==null) {
    if (typeof scale?.id!=="string"||!scale.id) throw RangeError("Expected scale id");
    for (const list of [scale.missing,scale.extra,scale.melOutside]) {
      if (!Array.isArray(list)||list.length>128||!Array.from(list).every(n=>Number.isInteger(n)&&n>=0&&n<12))
        throw RangeError("Expected conflict classes");
    }
  }
  const supported=intervals!==null;
  const third=supported&&(intervals.includes(3)||intervals.includes(4));
  const tentative=supported&&!third&&!authoredKey;
  const stable=third&&authoredKey;
  const coreFit=!!scale&&!scale.missing.length&&!scale.extra.length;
  const fit=coreFit&&!scale.melOutside.length;
  const expressive=!!scale&&performance&&allowExpressive&&phrase.has(scale.id)&&
    !scale.extra.length&&!scale.melOutside.length;
  const reason=!supported?"unsupported":keyChange?"key-change":tentative?"ambiguous":
    !scale?"no-scale":scale.melOutside.length?"melody":!coreFit?"chord":!stable?"provisional":"clear";
  const roles=scale?scaleRoles(scale.id):[];
  return {third,tentative,stable,coreFit,fit,expressive,reason,roles};
}

export function scaleRoles(id) {
  if (typeof id!=="string"||!id) throw RangeError("Expected scale id");
  const roles=[];
  roles.push(phrase.has(id)?"phrase":"harmony");
  if (chromatic.has(id)||id==="blues"||id==="blues_tonic") roles.push("color");
  if (id.startsWith("bebop")) roles.push("passing");
  if (id.endsWith("_pent")) roles.push("reduced");
  if (id==="lydian"||id==="phrygian") roles.push("modal");
  if (id==="song_mode") roles.push("key");
  return roles;
}

// Choose indices in the original order. A saved collection can be absent
// from the current catalogue, so it has a distinct reference source.
export function selectScaleComparison(items,{pinned=null,saved=null,selected=null,preferred=[]}={}) {
  if (!Array.isArray(items)||items.length>512||!Array.isArray(preferred)||preferred.length>512||
      ![pinned,selected].every(id=>id===null||typeof id==="string"&&id.length))
    throw RangeError("Invalid scale selection");
  const ids=new Map();
  for (const [i,item] of items.entries()) {
    if (typeof item?.id!=="string"||!item.id||ids.has(item.id)) throw RangeError("Expected unique scale ids");
    requireClasses(item.pcs);
    ids.set(item.id,i);
  }
  if (saved!==null) {
    if (typeof saved?.id!=="string"||!saved.id) throw RangeError("Expected saved scale");
    requireClasses(saved.pcs);
  }
  for (const i of preferred) if (!Number.isInteger(i)||i<0||i>=items.length)
    throw RangeError("Invalid reference index");
  const firstFit=preferred.find(i=>!items[i].missing?.length);
  let source="none",index=null;
  if (ids.has(pinned)) {source="pinned";index=ids.get(pinned);}
  else if (saved&&saved.id!==selected) source="saved";
  else if (firstFit!==undefined) {source="preferred";index=firstFit;}
  else if (items.length) {source="first";index=0;}
  const reference=source==="saved"?saved:index===null?null:items[index];
  let contrast=null,difference=null;
  if (reference) for (const [i,item] of items.entries()) {
    if (item.id===reference.id) continue;
    const changes=comparePitchClasses(item.pcs,reference.pcs);
    if (changes.added.length||changes.removed.length) {
      contrast=i;
      difference=changes;
      break;
    }
  }
  return {source,index,contrast,difference};
}
