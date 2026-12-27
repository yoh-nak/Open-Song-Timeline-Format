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
  const shared = a.pcs.filter(p=>b.pcs.includes(p)).length;
  const near = (p,d) => right.harmony.pcs.some(q=>distance(p,q)===d);
  const approaches = a.pcs.filter(p=>!left.harmony.pcs.includes(p)&&near(p,1)).length;
  const resolved = left.harmony.guides.filter(p=>right.harmony.pcs.some(q=>distance(p,q)<=2)).length;
  const continuity = (shared-3)*({smooth:2.1,balanced:1.3,tension:0.75})[strategy];
  const moving = left.cadence && strategy==="tension";
  const pull = Math.min(3,approaches)*(moving?2.7:left.cadence?1.5:0.55) + (moving&&tense.has(a.mode)?2:0);
  return Math.max(-9,Math.min(15,continuity+pull+Math.min(2,resolved)*0.6));
}

function savedAt(row,entries,target) {
  const matching = entries.filter(e=>e.start<row.endTick && row.startTick<e.start+e.duration &&
    (target!=="harmony" || !e.targets?.length || e.targets.some(t=>t.type==="chord" && t.id===row.id)));
  if (!matching.length) return {status:"none"};
  const e = matching[0];
  if (matching.length!==1 || e.start!==row.startTick || e.start+e.duration!==row.endTick)
    return {status:"overlap"};
  const scale = target==="harmony"?e:e.parameters?.pitchSource?.scale;
  if (!scale?.tonic || !Array.isArray(scale.intervals) || !scale.intervals.length ||
      !scale.intervals.every(Number.isSafeInteger)) return {status:"custom",id:e.id};
  const root = rootOf(scale.tonic);
  const pcs = [...new Set(scale.intervals.map(n=>mod(root+mod(n))))].sort((a,b)=>a-b);
  const match = row.candidates.find(s=>s.pcs.length===pcs.length && s.pcs.every(p=>pcs.includes(p)));
  const protectedScope = target==="harmony" ? e.targets?.length>1 :
    e.parameters?.pitchSource?.type!=="explicitScale";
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
      !pcs.every(p=>Number.isInteger(p)&&p>=0&&p<12) || new Set(pcs).size!==pcs.length)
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
        pcs.length>12 || !pcs.every(p=>Number.isInteger(p)&&p>=0&&p<12) ||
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
