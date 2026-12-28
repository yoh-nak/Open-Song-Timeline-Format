import {readPitch, keyProfile, chordProfile, recommend, voiceLeading, chartContext} from "./scales.mjs";

// A slash bass does not change the harmonic root used for scale selection.
export function parseSymbol(label) {
  if (typeof label !== "string" || label.length > 128) throw RangeError("Invalid chord label");
  const text = label.replace(/\s/g,"").replaceAll("♯","#").replaceAll("♭","b")
    .replace(/[△Δ]/g,"maj").replaceAll("−","-").replace(/\(([#b\d,]+)\)/g,"$1")
    .replaceAll(",","").replace(/\/[A-G][#b]{0,2}$/i,"");
  const m = /^([A-Ga-g])(bb|##|b|#)?(.*)$/.exec(text);
  if (!m) throw RangeError("Unsupported label");
  const root = {step:m[1].toUpperCase(),alter:(m[2]?.length??0)*(m[2]?.startsWith("b")?-1:1)};
  const suffix = m[3].replaceAll("Maj","maj").replace(/^mM/,"mmaj");
  const match = /^(mmaj|maj|min|dim|aug|sus4|sus2|sus|m|M|-|ø|o|°|\+)?(6\/9|69|13|11|9|7|6|5)?(.*)$/.exec(suffix);
  const [,quality="",number="",tail] = match;
  const dim = ["dim","o","°"].includes(quality), half = quality==="ø";
  const minor = ["m","min","-","mmaj"].includes(quality);
  const major7 = ["M","maj","mmaj"].includes(quality);
  const diminished = dim || half;
  const augmented = ["aug","+"].includes(quality);
  if (tail==="alt") return {root,intervals:[0,4,10],colors:[],altered:true};
  const tones = new Set([0,diminished||minor?3:4,diminished?6:augmented?8:7]);
  const colors = new Set();
  const color = n => { tones.add(n); colors.add(n); };
  if (number==="5") tones.delete(4);
  if (half || ["7","9","11","13"].includes(number)) tones.add(dim?9:major7?11:10);
  if (["6","69","6/9"].includes(number)) color(9);
  if (["69","6/9","9","11","13"].includes(number)) color(2);
  if (number==="11") color(5);
  if (number==="13") color(9);
  let rest = (quality.startsWith("sus")?quality:"")+tail;
  while (rest) {
    const token = /^(sus[24]?|(?:no|omit)[35]|add[24]|(?:add[#b]?|[#b])(?:13|11|9|5))/.exec(rest)?.[0];
    if (!token) throw RangeError("Unsupported label");
    rest = rest.slice(token.length);
    if (token.startsWith("sus")) {
      tones.delete(3); tones.delete(4); tones.add(token==="sus2"?2:5);
    } else if (/^(no|omit)/.test(token)) {
      if (token.endsWith("5")) tones.delete(7);
      else { tones.delete(3); tones.delete(4); }
    } else {
      const basic = {2:2,4:5,5:7,9:2,11:5,13:9}[token.match(/\d+$/)[0]];
      const delta = token.includes("#")?1:token.includes("b")?-1:0;
      if (delta) { tones.delete(basic); colors.delete(basic); }
      color(basic+delta);
    }
  }
  return {root,intervals:[...tones].sort((a,b)=>a-b),colors:[...colors]};
}

function endOf(row, offset = 0) {
  const end = offset + row.start + row.duration;
  if (!Number.isSafeInteger(row.start) || !Number.isSafeInteger(row.duration) ||
      row.duration <= 0 || !Number.isSafeInteger(end) || !Number.isSafeInteger(row.start+offset))
    throw RangeError("Invalid source tick span");
  return end;
}

function melodyGates(score) {
  const ids = new Set(score.song.melodyTrackIds);
  if (score.song.primaryMelodyTrackId) ids.add(score.song.primaryMelodyTrackId);
  const voices = new Map((score.lyrics?.voices ?? []).map(v => [v.id,v.trackId]));
  for (const lane of score.specialTracks?.tracks ?? [])
    if (lane.kind === "vocal" && voices.has(lane.voiceId)) ids.add(voices.get(lane.voiceId));
  const gates = [];
  for (const t of score.tracks) {
    if (t.enabled === false || t.trackType === "drum" ||
        (!ids.has(t.id) && !["melody","vocal"].includes(t.role))) continue;
    for (const clip of t.clips ?? []) {
      if (clip.enabled === false) continue;
      if (!Number.isSafeInteger(clip.start)) throw RangeError("Invalid clip onset");
      for (const n of clip.notes ?? []) {
        if (n.enabled === false || n.probability === 0 || n.pitchRole === "fixedTrigger" ||
            n.pitch === undefined) continue;
        if (!Number.isInteger(n.pitch) || n.pitch < 0 || n.pitch > 127) throw RangeError("Invalid pitch");
        gates.push({start:clip.start+n.start, end:endOf(n,clip.start), pc:n.pitch%12});
      }
    }
  }
  return gates.sort((a,b) => a.start-b.start);
}

export function analyzeChart(score, {includeContext = false, skipUnknown = false} = {}) {
  if (score.format !== "OSTF" || score.version !== "6.0.0" || "clipChoices" in score)
    throw RangeError("Expected a Core 6.0.0 Score without Clip Choices");
  return analyzeRows(score,includeContext,skipUnknown);
}

// A negotiated harmony context contains no Score edition or melody. Do not
// infer metadata or a master document from this bounded projection.
export function analyzeHarmony(chords) {
  return analyzeRows({song:{},timeline:{},tracks:[],harmony:{chords}},false,true);
}

// An edition-neutral host view contains musical lanes only, never an
// unvalidated document or a synthetic file version.
export function analyzeLanes(lanes) {
  return resolvedRows(lanes);
}

function resolvedRows(lanes,profiles) {
  const allowed = ["song","timeline","tracks","harmony","lyrics","specialTracks"];
  if (!lanes || Object.keys(lanes).some(k=>!allowed.includes(k)) ||
      !Array.isArray(lanes.harmony?.chords) || !Array.isArray(lanes.tracks))
    throw RangeError("Expected resolved musical lanes");
  return analyzeRows({song:{},timeline:{},...lanes},true,true,profiles);
}

function analyzeRows(score,includeContext,skipUnknown,profiles) {
  const changes = [...(score.timeline.keyChanges ?? [])].sort((a,b) => a.at-b.at);
  if (changes.some((k,i) => !Number.isSafeInteger(k.at) || k.at < 0 ||
      (i > 0 && changes[i-1].at === k.at))) throw RangeError("Ambiguous key changes");
  const chart = [...score.harmony.chords].sort((a,b) => a.start-b.start);
  if (chart.length > 4096) throw RangeError("At most 4096 chords");
  const ids = new Set();
  const chords = chart.map((row,i) => {
    if (typeof row.id !== "string" || !row.id || ids.has(row.id) || row.start < 0 ||
        (i && row.start < endOf(chart[i-1]))) throw RangeError("Missing ID, duplicate or overlapping chord");
    ids.add(row.id);
    if (row.intervals === undefined && row.root === undefined) {
      try { return parseSymbol(row.label); }
      catch (error) {
        if (skipUnknown && error instanceof RangeError && typeof row.label==="string") return null;
        throw error;
      }
    }
    if (!row.root || !row.intervals) throw RangeError("Incomplete structured chord " + row.id);
    return {root:row.root,intervals:row.intervals};
  });
  if (profiles) for (const c of chords)
    profiles.push(c ? {...chordProfile(c),tonic:{step:c.root.step,alter:c.root.alter??0},altered:!!c.altered} : null);
  const gates = melodyGates(score);
  let key = score.song.key, change = 0, gate = 0, active = [], budget = 2000000;
  let initial = key;
  for (const k of changes) if (k.at <= chart[0]?.start) initial = k.key;
  const {estimates,bluesTonic} = chartContext(chords,chart.map(x=>x.start),score.timeline.sections,
    initial?.state==="tonal" ? initial : null);
  return chart.map(({id,start},i) => {
    const end = endOf(chart[i]);
    while (change < changes.length && changes[change].at <= start) key = changes[change++].key;
    const boundaries = [];
    for (let j=change; j<changes.length && changes[j].at<end; j++) boundaries.push(changes[j].at);
    active = active.filter(n => n.end > start);
    while (gate < gates.length && gates[gate].start < end) {
      const n = gates[gate++];
      if (n.end > start) active.push(n);
    }
    budget -= active.length;
    if (budget < 0) throw RangeError("Too many melody intersections");
    const melody = [...new Set(active.map(n => n.pc))];
    const next = chart[i+1]?.start === end ? chords[i+1] : null;
    const tonal = key?.state === "tonal" ? key : null;
    const estimate = tonal ? null : estimates[i];
    const context = includeContext ? {
      chord: chords[i] && {root:{...chords[i].root}, intervals:[...chords[i].intervals]},
      key: tonal ? {tonic:{...tonal.tonic}, mode:tonal.mode} : null,
      keyEvent: change,
    } : undefined;
    return {id, ...(context && {context}), estimate, bluesTonic, startTick:start, endTick:end, keyChanges:boundaries, melody, noteCount:active.length,
            candidates:chords[i]?recommend(chords[i],{next,key:tonal,melody,estimate,bluesTonic}):[],
            motion:chords[i]?voiceLeading(chords[i],next):[]};
  });
}

// An independent snapshot for manual editing. Local suggestions must not
// depend on a saved scale, an optimization strategy or a host style callback.
export function indexHarmony(lanes) {
  const profiles=[];
  const rows=resolvedRows(lanes,profiles);
  const ids=new Map(rows.map((r,i)=>[r.id,i]));
  const tonal=k=>k?.state==="tonal"?keyProfile(k):null;
  const keys=[{at:0,key:tonal(lanes.song?.key)},...(lanes.timeline?.keyChanges??[])
    .map(e=>({at:e.at,key:tonal(e.key)})).sort((a,b)=>a.at-b.at)];
  const copy=x=>JSON.parse(JSON.stringify(x));
  function keyIndex(tick) {
    if (!Number.isSafeInteger(tick)||tick<0) throw RangeError("Invalid source tick");
    let lo=0,hi=keys.length;
    while (lo+1<hi) {
      const mid=Math.floor((lo+hi)/2);
      if (keys[mid].at<=tick) lo=mid;
      else hi=mid;
    }
    return lo;
  }
  function keyAt(tick) {
    return copy(keys[keyIndex(tick)].key);
  }
  // Compare event positions, not key names. A return to the original
  // key or an explicit reassertion still separates authored contexts.
  function hasKeyChange(fromTick,toTick) {
    if (toTick<fromTick) throw RangeError("Reversed key interval");
    return keyIndex(fromTick)!==keyIndex(toTick);
  }
  function at(id) {
    const i=ids.get(id);
    if (i===undefined) throw RangeError("Unknown chord ID");
    const r=rows[i], chord=profiles[i], next=profiles[i+1]??null;
    const key=keyAt(r.startTick);
    const adjacent=rows[i+1]?.startTick===r.endTick;
    const motion=adjacent && next && chord?.family==="dominant" ? (12+chord.base-next.base)%12 : null;
    const degree=key && chord ? key.pcs.indexOf(chord.base)+1 : null;
    let roman=null;
    if (degree!==null) {
      roman=["Chromatic","I","II","III","IV","V","VI","VII"][degree];
      if (["minor","minorMajor","halfDim","dim"].includes(chord.family)) roman=roman.toLowerCase();
      if (chord.family==="halfDim") roman+="ø";
      if (chord.family==="dim") roman+="°";
      if (chord.offsets.some(n=>n===10||n===11)) roman+="7";
    }
    const blues=chord?.family==="dominant" && !!r.bluesTonic &&
      [0,5,7].includes((chord.base-chordProfile({root:r.bluesTonic,intervals:[0]}).base+12)%12);
    const role=!chord?"unsupported":!chord.offsets.some(n=>n===3||n===4)?"open":
      blues?"blues":motion===7?"dominant-resolution":motion===1?"possible-substitution":
      chord.family==="dominant"?"dominant":key?"key-context":"local";
    const targetDegree=motion===7 && key ? key.pcs.indexOf(next.base)+1 : null;
    return copy({id,role,blues,targetDegree,startTick:r.startTick,endTick:r.endTick,chord,key,degree,roman,
      previousId:rows[i-1]?.id??null,nextId:rows[i+1]?.id??null,next,adjacent,
      cadence:motion===7,substitute:motion===1,
      minorResolution:motion===7 && ["minor","minorMajor","halfDim"].includes(next.family),
      keyChanges:r.keyChanges,estimate:r.estimate,bluesTonic:r.bluesTonic,melody:r.melody,
      noteCount:r.noteCount,motion:r.motion,candidates:r.candidates});
  }
  function overlapping(start,end) {
    if (!Number.isSafeInteger(start)||!Number.isSafeInteger(end)||start<0||end<=start)
      throw RangeError("Invalid source window");
    const out=[];
    for (let i=0;i<rows.length && rows[i].startTick<end;++i) {
      const r=rows[i];
      if (r.endTick>start) out.push({id:r.id,startTick:r.startTick,endTick:r.endTick,
        chord:copy(profiles[i]),key:keyAt(r.startTick),keyChanges:[...r.keyChanges]});
    }
    return out;
  }
  function sameKey(a,b) {
    const left=keys[keyIndex(a)].key,right=keys[keyIndex(b)].key;
    return left?.root===right?.root&&left?.mode===right?.mode;
  }
  return {at,keyAt,hasKeyChange,sameKey,overlapping};
}

// Compare labelled neighbours in source time. A rest breaks a pair.
// Supply an authored key lookup, never an estimated key, for exact matches.
export function groupChordContexts(chords,keyAt) {
  if (!Array.isArray(chords)||typeof keyAt!=="function") throw RangeError("Expected chords and key lookup");
  const ordered=[...chords].sort((a,b)=>a.start-b.start);
  const ids=new Set(),groups=new Map();
  const normalize=s=>s.trim().replace(/\s+/g," ").replaceAll("♯","#").replaceAll("♭","b");
  const rows=ordered.map((c,i)=>{
    const end=endOf(c);
    if (c.start<0 || !c.id || typeof c.id!=="string" || ids.has(c.id) ||
        typeof c.label!=="string" || !c.label.trim() || (i && endOf(ordered[i-1])>c.start))
      throw RangeError("Expected distinct nonoverlapping labelled chords");
    ids.add(c.id);
    const prev=i && endOf(ordered[i-1])===c.start?ordered[i-1]:null;
    const next=ordered[i+1]?.start===end?ordered[i+1]:null;
    const key=keyAt(c.start);
    const identity=key?keyProfile(key):null;
    const keyId=identity?identity.root+":"+identity.mode:"unconfirmed";
    const signature=JSON.stringify([normalize(prev?.label||"·"),normalize(c.label),normalize(next?.label||"·"),
                                  prev?.duration??0,c.duration,next?.duration??0,keyId]);
    if (!groups.has(signature)) groups.set(signature,{signature,ids:[],first:i});
    groups.get(signature).ids.push(c.id);
    return {id:c.id,previousId:prev?.id??null,nextId:next?.id??null,keyId,signature};
  });
  const repeated=[...groups.values()].filter(g=>g.ids.length>1)
    .sort((a,b)=>b.ids.length-a.ids.length||a.first-b.first);
  return {rows,repeated};
}

// Opt-in suffix vocabulary for label-only input. Never reinterpret authored tones.
export function chordLabelView(row,aliases) {
  if (!row || typeof row!=="object" || !aliases || typeof aliases!=="object" || Array.isArray(aliases))
    throw RangeError("Expected chord and suffix dictionary");
  if (row.root!==undefined || row.intervals!==undefined || typeof row.label!=="string") return row;
  const parts=/^([A-Ga-g][#b]{0,2})(.*)$/.exec(row.label);
  if (!parts || !Object.hasOwn(aliases,parts[2])) return row;
  const suffix=aliases[parts[2]];
  if (typeof suffix!=="string") throw RangeError("Expected replacement suffix");
  const label=parts[1]+suffix;
  parseSymbol(label);
  return {...row,label};
}

// Resolve a single chart entry without rewriting the document. Aliases are
// applied only to label-only rows, as in chordLabelView.
export function resolveChord(row,{aliases={},maxAlter=3}={}) {
  if (!Number.isInteger(maxAlter)||maxAlter<0||maxAlter>3||!aliases||
      typeof aliases!=="object"||Array.isArray(aliases)) throw RangeError("Invalid chord options");
  if (!row||typeof row!=="object"||Array.isArray(row)) throw RangeError("Expected chord row");
  const label=String(row.label??"");
  const authored=row.intervals!==undefined;
  try {
    const view=chordLabelView(row,aliases);
    const chord=authored?row:parseSymbol(view.label);
    if (!authored&&row.root!==undefined) throw RangeError("Incomplete explicit chord");
    const {step,alter}=readPitch(chord.root);
    if (Math.abs(alter)>maxAlter) throw RangeError("Unsupported root alteration");
    const tonic={step,alter};
    const profile=chordProfile({root:tonic,intervals:chord.intervals,colors:chord.colors});
    return {supported:true,label,authored,resolvedLabel:view.label??null,tonic,
      altered:!!chord.altered,profile};
  } catch (error) {
    if (error.name!=="RangeError") throw error;
    return {supported:false,label,authored,reason:error.message};
  }
}
