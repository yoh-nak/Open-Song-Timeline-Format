import {recommend, voiceLeading, chartContext} from "./scales.mjs";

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
    const token = /^(sus[24]?|(?:no|omit)[35]|(?:add[#b]?|[#b])(?:13|11|9|5))/.exec(rest)?.[0];
    if (!token) throw RangeError("Unsupported label");
    rest = rest.slice(token.length);
    if (token.startsWith("sus")) {
      tones.delete(3); tones.delete(4); tones.add(token==="sus2"?2:5);
    } else if (/^(no|omit)/.test(token)) {
      if (token.endsWith("5")) tones.delete(7);
      else { tones.delete(3); tones.delete(4); }
    } else {
      const basic = {5:7,9:2,11:5,13:9}[token.match(/\d+$/)[0]];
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
  const allowed = ["song","timeline","tracks","harmony","lyrics","specialTracks"];
  if (!lanes || Object.keys(lanes).some(k=>!allowed.includes(k)) ||
      !Array.isArray(lanes.harmony?.chords) || !Array.isArray(lanes.tracks))
    throw RangeError("Expected resolved musical lanes");
  return analyzeRows({song:{},timeline:{},...lanes},true,true);
}

function analyzeRows(score,includeContext,skipUnknown) {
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
