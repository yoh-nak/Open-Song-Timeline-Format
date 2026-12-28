// Semitone offsets are derived from spelled degrees, retaining enharmonic intent.
const steps = "CDEFGAB";
const natural = [0, 2, 4, 5, 7, 9, 11];
const sharp = "C C# D D# E F F# G G# A A# B".split(" ");
const flat = "C Db D Eb E F Gb G Ab A Bb B".split(" ");
const mod = x => ((x % 12) + 12) % 12;
const patterns = {
  ionian: "1 2 3 4 5 6 7", dorian: "1 2 b3 4 5 6 b7", phrygian: "1 b2 b3 4 5 b6 b7",
  lydian: "1 2 3 #4 5 6 7", mixolydian: "1 2 3 4 5 6 b7", aeolian: "1 2 b3 4 5 b6 b7",
  locrian: "1 b2 b3 4 b5 b6 b7", melodic_minor: "1 2 b3 4 5 6 7",
  dorian_b2: "1 b2 b3 4 5 6 b7", lydian_augmented: "1 2 3 #4 #5 6 7",
  lydian_dominant: "1 2 3 #4 5 6 b7", mixolydian_b6: "1 2 3 4 5 b6 b7",
  locrian_2: "1 2 b3 4 b5 b6 b7", altered: "1 b9 #9 3 #11 b13 b7",
  harmonic_minor: "1 2 b3 4 5 b6 7", phrygian_dominant: "1 b2 3 4 5 b6 b7",
  half_whole: "1 b9 #9 3 #11 5 13 b7", whole_half: "1 2 b3 4 b5 b6 6 7",
  whole_tone: "1 2 3 #4 #5 b7", major_pent: "1 2 3 5 6", minor_pent: "1 b3 4 5 b7",
  blues: "1 b3 4 b5 5 b7", bebop_dominant: "1 2 3 4 5 6 b7 7", bebop_major: "1 2 3 4 5 #5 6 7",
};
export const scaleIds = Object.freeze(Object.keys(patterns));

function pitch({step, alter = 0}) {
  if (typeof step !== "string" || step.length !== 1 || !steps.includes(step)
      || !Number.isInteger(alter) || Math.abs(alter) > 2) throw RangeError("Expected spelled pitch");
  return mod(natural[steps.indexOf(step)] + alter);
}

function nameAt(pc, letter, limit) {
  const delta = mod(pc - natural[letter] + 6) - 6;
  return Math.abs(delta) > limit ? sharp[pc] : steps[letter] + (delta < 0 ? "b" : "#").repeat(Math.abs(delta));
}

function asciiSigns(text) {
  return text.replaceAll("♭","b").replaceAll("♯","#").replaceAll("\u{1D12A}","##").replaceAll("\u{1D12B}","bb");
}

export function readPitch(value) {
  let {step,alter=0}=value??{};
  if (typeof value==="string") {
    const m=/^([A-Ga-g])(b{1,3}|#{1,3}|x)?$/.exec(asciiSigns(value));
    if (!m) throw RangeError("Invalid pitch name");
    step=m[1].toUpperCase();
    const signs=m[2]??"";
    alter=signs==="x"?2:signs.startsWith("b")?-signs.length:signs.length;
  }
  if (typeof step!=="string" || step.length!==1 || !steps.includes(step) ||
      !Number.isInteger(alter) || Math.abs(alter)>3) throw RangeError("Invalid pitch spelling");
  const index=steps.indexOf(step), pc=mod(natural[index]+alter);
  return {step,alter,pc,name:nameAt(pc,index,3)};
}

function degreeParts(degree) {
  const m=/^(b{1,3}|#{1,3})?([1-9]|1[0-3])$/.exec(asciiSigns(String(degree)));
  if (!m) throw RangeError("Invalid degree");
  const offset=(Number(m[2])-1)%7, signs=m[1]??"";
  return {offset,interval:natural[offset]+(signs.startsWith("b")?-signs.length:signs.length)};
}

export function spellDegree(tonic, degree, interval, limit=2) {
  const root=readPitch(tonic), part=degreeParts(degree);
  if (interval===undefined) interval=part.interval;
  if (!Number.isSafeInteger(interval) || !Number.isInteger(limit) || limit<1 || limit>6)
    throw RangeError("Expected semitones and accidental limit");
  return nameAt(mod(root.pc+mod(interval)),(steps.indexOf(root.step)+part.offset)%7,limit);
}

export function scalePattern(id) {
  if (!scaleIds.includes(id)) throw RangeError("Unknown scale");
  const degrees=patterns[id].split(" ");
  return {degrees,intervals:degrees.map(d=>degreeParts(d).interval)};
}

function checkSeven(intervals) {
  if (!Array.isArray(intervals) || intervals.length!==7 || intervals[0]!==0 ||
      !Array.from(intervals).every((n,i)=>Number.isInteger(n)&&n<12&&(!i||n>intervals[i-1])))
    throw RangeError("Expected seven ascending offsets starting at zero");
}

export function modeTonics(tonic, parent, index) {
  checkSeven(parent);
  if (!Number.isInteger(index)||index<0||index>6) throw RangeError("Invalid mode index");
  const root=readPitch(tonic);
  return parent.map((n,i)=>nameAt(mod(root.pc+n-parent[index]),(steps.indexOf(root.step)+7+i-index)%7,6));
}

function stackAt(intervals,i,size) {
  const indices=[], offsets=[];
  for (let j=0;j<size;j++) {
    const pos=i+2*j;
    indices.push(pos%7);
    offsets.push(intervals[pos%7]+12*Math.floor(pos/7));
  }
  return {indices,offsets};
}

export function stackScale(intervals,size=3) {
  checkSeven(intervals);
  if (size!==3&&size!==4) throw RangeError("Expected triads or sevenths");
  return intervals.map((_,i)=>stackAt(intervals,i,size));
}

function degrees(id, tonic) {
  if (!scaleIds.includes(id)) throw RangeError("Unknown scale");
  const root = pitch(tonic);
  return patterns[id].split(" ").map(degree => {
    const offset = (Number(degree.replace(/[b#]/, "")) - 1) % 7;
    const interval = natural[offset] + (degree.startsWith("b") ? -1 : Number(degree.startsWith("#")));
    const pc = mod(root + interval);
    const letter = (steps.indexOf(tonic.step) + offset) % 7;
    const name = nameAt(pc,letter,2);
    return {degree, interval, pc, name};
  });
}

export function chordProfile({root, intervals, colors}) {
  if (!Array.isArray(intervals) || !intervals.length || intervals.length > 128 ||
      !intervals.every(Number.isSafeInteger)) throw RangeError("Expected explicit chord intervals");
  const base = pitch(root);
  const offsets = Array.from(new Set(intervals.map(mod))).sort((a,b) => a-b);
  const has = x => offsets.includes(x);
  let family = "other";
  if (has(3) && has(6) && has(9) && !has(10)) family = "dim";
  else if (has(3) && has(6) && has(10)) family = "halfDim";
  else if (has(3) && has(6) && !has(4)) family = "dimTriad";
  else if (has(4) && has(10)) family = "dominant";
  else if (has(4) && has(11)) family = has(8) ? "majAug" : "major7";
  else if (has(3)) family = has(11) ? "minorMajor" : "minor";
  else if (has(4)) family = has(8) ? "aug" : "major";
  else if (has(5)) family = "sus";
  let essential = offsets.filter(x => [0,3,4,10,11].includes(x));
  if (["dim","dimTriad","halfDim"].includes(family))
    essential = offsets.filter(x => ![2,5,8,11].includes(x));
  if (family === "aug" || family === "majAug") essential.push(8);
  if (family === "sus") essential = has(10) ? [0,5,10] : [0,5];
  if (colors !== undefined && (!Array.isArray(colors) || !colors.every(has)))
    throw RangeError("Color must be a chord class relative to the root");
  return {base, family, essential, offsets, pcs: offsets.map(x => mod(base+x)),
          colors: colors ? [...colors] : offsets.filter(x => ![0,3,4,7,10,11].includes(x))};
}

export function scaleNotes(id, tonic, chord) {
  const c = chordProfile(chord);
  return degrees(id, tonic).map(n => {
    const passing = (id === "bebop_major" && n.interval === 8) ||
                    (id === "bebop_dominant" && n.interval === 11);
    const distance = mod(n.pc - c.base);
    const caution = (distance === 5 && c.offsets.includes(4)) ||
                    (distance === 8 && c.offsets.includes(7));
    const member = c.pcs.includes(n.pc);
    return {...n, role: member ? "Chord tone" : passing ? "Passing tone" : caution ? "Sustain caution" : "Color tone",
            kind: member ? "chord" : passing || caution ? "caution" : "color"};
  });
}

export function voiceLeading(chord, next) {
  if (next == null) return [];
  const c = chordProfile(chord), target = chordProfile(next);
  const guides = c.offsets.filter(i => [3,4,9,10,11].includes(i)).slice(0,3);
  return (guides.length ? guides : [0]).map(i => {
    const from = mod(c.base+i);
    const steps = target.pcs.map(p => mod(p-from+5)-5);
    const step = steps.reduce((a,b) => Math.abs(b) < Math.abs(a) ? b : a);
    return {from: flat[from], to: flat[mod(from+step)], step};
  });
}

const pools = {
  major: "ionian lydian mixolydian major_pent bebop_major",
  major7: "ionian lydian major_pent bebop_major", majAug: "lydian_augmented lydian",
  minor: "dorian aeolian phrygian minor_pent blues melodic_minor harmonic_minor dorian_b2",
  minorMajor: "melodic_minor harmonic_minor",
  dominant: "mixolydian lydian_dominant altered half_whole phrygian_dominant mixolydian_b6 whole_tone bebop_dominant blues",
  halfDim: "locrian locrian_2", dim: "whole_half", dimTriad: "whole_half locrian locrian_2",
  sus: "mixolydian dorian phrygian", aug: "whole_tone lydian_augmented",
  other: "ionian aeolian dorian mixolydian phrygian major_pent minor_pent blues",
};

// A mode is meaningful only with a spelled tonic. Non-tonal events are
// handled by the timeline lookup, never by substituting a default key.
export function keyProfile({mode,tonic}={}) {
  const id = mode==="major"?"ionian":mode==="minor"?"aeolian":
    typeof mode==="string"?mode.replace(" ","_"):null;
  if (![...scaleIds.slice(0,8),"harmonic_minor"].includes(id)) throw RangeError("Unknown key mode");
  if (!tonic) throw RangeError("Missing tonic");
  return {id,tonic:{step:tonic.step,alter:tonic.alter??0},mode,root:pitch(tonic),
          pcs:degrees(id,tonic).map(n=>n.pc)};
}

// Hosts supply the effective key and only an immediately adjacent following chord.
export function recommend(chord, {next, key, melody = [], estimate, bluesTonic} = {}) {
  if (!Array.isArray(melody) || melody.length > 128 ||
      !melody.every(p => Number.isInteger(p) && p >= 0 && p < 12)) throw RangeError("Expected melody classes");
  const c = chordProfile(chord);
  const target = next == null ? null : chordProfile(next);
  const motion = target && c.family === "dominant" ? mod(c.base-target.base) : null;
  const minor = motion === 7 && ["minor","minorMajor","halfDim"].includes(target.family);
  const choices = pools[c.family].split(" ").map(id => ({id, tonic:chord.root}));
  let keyClasses = [], degree = null;
  if (key) {
    const {id,pcs}=keyProfile(key);
    keyClasses = pcs;
    degree = mod(c.base-pitch(key.tonic));
    if (degree) choices.push({id:"song_mode", mode:id, tonic:key.tonic});
  }
  const blues = bluesTonic != null && c.family === "dominant" && [0,5,7].includes(mod(c.base-pitch(bluesTonic)));
  if (blues && pitch(bluesTonic) !== c.base)
    choices.push({id:"blues_tonic",mode:"blues",tonic:bluesTonic});
  const hint = !key && estimate?.confidence === "moderate" ? estimate.pcs : null;
  return choices.map(({id, tonic, mode = id}, index) => {
    const root = pitch(tonic);
    const pcs = degrees(mode,tonic).map(n => n.pc);
    const absent = x => !pcs.includes(mod(c.base+x));
    const missing = c.essential.filter(absent), extra = c.colors.filter(absent);
    const keyOutside = key ? pcs.filter(x => !keyClasses.includes(x)) : [];
    const melOutside = [...new Set(melody)].filter(x => !pcs.includes(x));
    let score = 60 - index - 27*missing.length - 13*extra.length - 10*melOutside.length;
    if (id.endsWith("_pent")) score -= 8;
    if (key) score += 3*Math.max(0,7-keyOutside.length);
    if (hint) score += (7-pcs.filter(x => !hint.includes(x)).length)*1.7;
    if (blues && id === "mixolydian") score += 25;
    if (motion === 7 && !minor && id === "mixolydian") score += 14;
    if (motion === 7 && id === "altered") score += 10;
    if (minor && id === "phrygian_dominant") score += 25;
    if (id === "lydian_dominant" && (motion === 1 || (!key && !blues && motion !== 7))) score += 16;
    if (chord.altered && id === "altered") score += 45;
    if (id === "melodic_minor" && c.family === "minor" && c.offsets.includes(9) && !c.offsets.includes(10)) score += 18;
    if (id === "dorian" && c.family === "minor" && degree === 2 && key.mode === "major") score += 15;
    if (id === "lydian" && c.family === "major7" && degree === 5) score += 15;
    return {id, mode, root, tonic:{...tonic}, pcs, score, missing, extra, keyOutside, melOutside};
  }).sort((a,b) => b.score-a.score);
}

function spelled(pc) {
  const name = sharp[pc];
  return {step:name[0], alter:name.length-1};
}

// Compute separate hypotheses. Only a moderately separated local key affects ranking.
export function chartContext(chords, onsets, sections = [], openingKey = null) {
  if (chords.length !== onsets.length || chords.length > 4096 ||
      onsets.some((t,i) => !Number.isSafeInteger(t) || t < 0 || (i && t <= onsets[i-1])))
    throw RangeError("Expected ordered chord onsets");
  const rows = chords.map(c=>c===null?{base:null,offsets:[]}:chordProfile(c));
  const dom = rows.filter(c => c.family === "dominant");
  let bluesTonic = null, best = 0;
  if (rows.length >= 8 && dom.length >= rows.length*0.72) {
    const authored = openingKey ? pitch(openingKey.tonic) : null;
    for (const root of new Set([authored, rows[0].base])) {
      if (root === null) continue;
      const hits = dom.filter(c => [0,5,7].includes(mod(c.base-root)));
      const count = new Set(hits.map(c => c.base)).size;
      const score = hits.length+2*count+Number(root === authored);
      if (count >= 2 && hits.length >= 0.85*dom.length && score > best) {
        best = score;
        bluesTonic = spelled(root);
      }
    }
  }
  const designs = [
    ["major","ionian",["M","m","m","M","M","m","d"]],
    ["minor","aeolian",["m","d","M","m","either","M","M"]],
  ].flatMap(([mode,id,quality]) => Array.from({length:12},(_,root) =>
    ({mode,quality,root,pcs:degrees(id,spelled(root)).map(n=>n.pc)})));
  const estimates = rows.map((_,i) => {
    const section = sections.filter(s => s.start <= onsets[i] && onsets[i] < s.start+s.duration)
      .sort((a,b) => b.start-a.start || a.duration-b.duration)[0];
    const local = [];
    for (let j=Math.max(0,i-4); j<=Math.min(rows.length-1,i+4); ++j) {
      if (section && (onsets[j]<section.start || onsets[j]>=section.start+section.duration)) continue;
      const c=rows[j], minor=c.offsets.includes(3), major=c.offsets.includes(4);
      if (minor || major) local.push({c,minor,major,here:i===j,w:Math.abs(i-j)<=2?1.3:1});
    }
    if (new Set(local.map(x=>x.c.base)).size < 3) return null;
    const options=designs.map(({mode,quality,root,pcs}) => {
      let score=0, considered=0;
      for (const {c,minor,major,here,w} of local) {
        const index=pcs.indexOf(c.base);
        if (index<0) { score-=2*w; continue; }
        ++considered;
        const fit={M:major&&!minor,m:minor&&!major,d:minor&&c.offsets.includes(6),either:true};
        const matches=fit[quality[index]];
        score+=(matches?3.2:-2.3)*w;
        if (!index && matches) { score+=1.1*w; if (here) score+=1.8; }
        if (index===4 && c.family==="dominant") score+=1.1*w;
      }
      return {mode,root,pcs:[...pcs],score,considered};
    }).sort((a,b)=>b.score-a.score);
    const winner=options[0], margin=winner.score-options[1].score;
    return winner.score<7 || winner.considered<3 ? null :
      {...winner,margin,confidence:margin>=2.8?"moderate":"low",
       alternatives:options.slice(1,3).map(({mode,root})=>({mode,root}))};
  });
  return {estimates,bluesTonic};
}

// Stack scale thirds on each degree. Keep quality separate from the
// pitch-class set so hosts can apply their own chord label conventions.
export function diatonicChords(tonic,mode) {
  if (!Number.isInteger(tonic)||tonic<0||tonic>11) throw RangeError("Expected tonic class");
  const {pcs}=keyProfile({tonic:spelled(tonic),mode});
  return pcs.flatMap((root,i)=>[3,4].map(size=>{
    const notes=stackAt(pcs,i,size).indices.map(j=>pcs[j]);
    const intervals=notes.map(n=>mod(n-root));
    const [quality,suffix]=stackNames[intervals.slice(1).join()];
    const roman=["I","II","III","IV","V","VI","VII"][i];
    return {root,degree:i+1,quality,intervals,pcs:notes,
            roman:(intervals[1]===3?roman.toLowerCase():roman)+suffix};
  }));
}

// One-based letter degree, independent of octave and enharmonic notation.
export function toneDegree(interval,quality="") {
  if (!Number.isSafeInteger(interval) || typeof quality!=="string") throw RangeError("Expected interval and quality");
  const pc=mod(interval);
  if (pc===3 && (interval===15 || quality.includes("#9"))) return 2;
  if (pc===6 && quality.includes("#11")) return 4;
  if (pc===8 && quality.includes("b13")) return 6;
  if (pc===9 && /dim(?:inished)?\s*7|\u00b07/i.test(quality)) return 7;
  return [1,2,2,3,3,4,5,5,5,6,7,7][pc];
}

function midiVoices(notes) {
  if (!Array.isArray(notes) || !notes.length || notes.length>128)
    throw RangeError("Expected 1 to 128 voices");
  for (const n of notes) if (!Number.isInteger(n) || n<0 || n>127) throw RangeError("Invalid MIDI pitch");
}

export function voicingDistance(from,to) {
  midiVoices(from);
  midiVoices(to);
  let sum=0;
  for (const n of from) {
    let best=128;
    for (const m of to) best=Math.min(best,Math.abs(n-m));
    sum+=best;
  }
  return sum/from.length;
}

export function inspectVoicing(root,intervals,notes,{degrees,rootless=false,partial=false,tertian=true}={}) {
  midiVoices(notes);
  if (!Number.isInteger(root) || root<0 || root>11 || !Array.isArray(intervals) ||
      !intervals.length || intervals.length>12 || !Array.from(intervals).every(Number.isSafeInteger) ||
      ![rootless,partial,tertian].every(flag=>typeof flag==="boolean"))
    throw RangeError("Invalid voicing definition");
  const offsets=intervals.map(mod);
  if (new Set(offsets).size!==offsets.length) throw RangeError("Duplicate chord class");
  if (degrees===undefined) degrees=intervals.map(n=>toneDegree(n));
  if (!Array.isArray(degrees) || degrees.length!==offsets.length ||
      !Array.from(degrees).every(n=>Number.isInteger(n)&&n>=1&&n<=7)) throw RangeError("Invalid letter degrees");
  const present=new Set(notes.map(n=>mod(n-root)));
  const outside=[...present].filter(n=>!offsets.includes(n)).sort((a,b)=>a-b);
  const missing=offsets.filter(n=>!present.has(n));
  const rootOmitted=!present.has(0);
  const intentionalRootless=rootless && rootOmitted;
  const intentional=missing.filter(n=>partial || (n===0 && intentionalRootless));
  const constrained=missing.filter(n=>!intentional.includes(n));
  const bassMidi=Math.min(...notes), bass=mod(bassMidi-root);
  const index=offsets.indexOf(bass);
  const inversion=tertian && !intentionalRootless ?
    ({3:"first",5:"second",7:"third"}[degrees[index]]??"member") : "member";
  const position=index<0?"nonChord":present.size<2?"member":bass===0?"root":inversion;
  return {missing,intentional,constrained,outside,span:Math.max(...notes)-bassMidi,
    bass,bassMidi,position,rootOmitted,intentionalRootless};
}

// Keep compound extensions distinct from simple thirds and sevenths.
export function chordShell(intervals,diminishedSeventh=false) {
  if (!Array.isArray(intervals) || !intervals.length || !Array.from(intervals).every(Number.isSafeInteger) ||
      typeof diminishedSeventh!=="boolean") throw RangeError("Invalid chord intervals");
  const third=intervals.find(n=>n===3 || n===4);
  const seventh=intervals.find(n=>n===10 || n===11 || (diminishedSeventh && n===9));
  return intervals.includes(0) && third!==undefined && seventh!==undefined ? [0,third,seventh] : null;
}

// Return null when a valid set of MIDI notes cannot form a four-part drop.
export function dropVoicing(close,voice) {
  midiVoices(close);
  if (voice!==2 && voice!==3) throw RangeError("Expected drop 2 or 3");
  if (close.length!==4 || close[3]-close[0]>=12 || close[4-voice]<12 ||
      !close.every((n,i)=>!i || n>close[i-1])) return null;
  return close.map((n,i)=>i===4-voice?n-12:n).sort((a,b)=>a-b);
}

// Keep the sounding MIDI key separate from the written staff position.
export function spellMidi(midi,{flats=false,root,intervals=[],degrees,semitones=0,letterSteps=semitones/12*7}={}) {
  if (!Number.isInteger(midi) || midi<0 || midi>127 || typeof flats!=="boolean" ||
      !Number.isInteger(semitones) || Math.abs(semitones)>48 ||
      !Number.isInteger(letterSteps) || Math.abs(letterSteps)>28 ||
      !Array.isArray(intervals) || intervals.length>12 ||
      !Array.from(intervals).every(Number.isSafeInteger) ||
      (degrees!==undefined && (!Array.isArray(degrees) || degrees.length!==intervals.length ||
        !Array.from(degrees).every(n=>Number.isInteger(n)&&n>=1&&n<=7))))
    throw RangeError("Invalid MIDI spelling");
  const names=flats?flat:sharp;
  let index=steps.indexOf(names[midi%12][0]);
  if (intervals.length) {
    const tonic=readPitch(root);
    const offsets=intervals.map(mod);
    if (new Set(offsets).size!==intervals.length) throw RangeError("Duplicate chord class");
    const i=offsets.indexOf(mod(midi-tonic.pc));
    if (i>=0) index=(steps.indexOf(tonic.step)+(degrees?.[i]??toneDegree(intervals[i]))-1)%7;
  }
  const delta=mod(midi-natural[index]+6)-6;
  const staff=7*((midi-natural[index]-delta)/12)+index+letterSteps;
  const octave=Math.floor(staff/7)-1;
  const letter=staff-7*(octave+1);
  const alter=midi+semitones-12*(octave+1)-natural[letter];
  if (Math.abs(alter)>6) throw RangeError("Inconsistent transposition");
  const sign=alter===2?"x":(alter<0?"b":"#").repeat(Math.abs(alter));
  return {step:steps[letter],alter,octave,name:steps[letter]+sign+octave};
}

function midiKey(n) {return Number.isInteger(n) && n>=0 && n<=127;}

// Snapshot a possibly discontinuous set of keys. The envelope alone does not imply playability.
export function indexPitchRange(lo,hi,{mask,offset=0}={}) {
  if (!midiKey(lo) || !midiKey(hi) || lo>hi || !midiKey(offset) ||
      (mask!==undefined && (!Array.isArray(mask) || mask.length+offset>128 ||
        !Array.from(mask).every(x=>[0,1,false,true].includes(x)))))
    throw RangeError("Invalid pitch range or mask");
  const keys=[];
  for (let i=lo;i<=hi;i++) if (!mask || mask[i-offset]) keys.push(i);
  const enabled=new Set(keys);
  return Object.freeze({keys:Object.freeze(keys),lo:keys[0]??null,hi:keys.at(-1)??null,
    contains:n=>enabled.has(n),inBounds:n=>midiKey(n)&&n>=lo&&n<=hi});
}

// Search only octave equivalents. The caller supplies register costs and preference policy.
export function placeChordTone(root,intervals,target,{lo=0,hi=127,used=[],preferred=-1,
    tolerance=0,changeCost=0,penalty,allowed}={}) {
  if (!Number.isInteger(root)||root<0||root>11||!Array.isArray(intervals)||!intervals.length||
      intervals.length>128||!Array.from(intervals).every(Number.isSafeInteger)||
      !midiKey(lo)||!midiKey(hi)||lo>hi||!Number.isFinite(target)||
      !Array.isArray(used)||!Array.from(used).every(midiKey)||
      !Number.isInteger(preferred)||preferred< -1||preferred>=intervals.length||
      !Number.isFinite(tolerance)||tolerance<0||!Number.isFinite(changeCost)||changeCost<0||
      (penalty!==undefined&&typeof penalty!=="function")||(allowed!==undefined&&typeof allowed!=="function"))
    throw RangeError("Invalid chord placement");
  let best=null,priority=null;
  for (const [index,interval] of intervals.entries()) {
    for (let n=lo+mod(root+mod(interval)-lo);n<=hi;n+=12) {
      if (used.includes(n)||(allowed&&!allowed(n))) continue;
      const extra=penalty?penalty(n,interval):0;
      if (!Number.isFinite(extra)||extra<0) throw RangeError("Invalid pitch penalty");
      const cost=Math.abs(n-target)+extra+(preferred>=0&&preferred!==index?changeCost:0);
      const item={note:n,index,cost};
      if (!best||cost<best.cost) best=item;
      if (index===preferred&&(!priority||cost<priority.cost)) priority=item;
    }
  }
  return priority&&Math.abs(priority.note-target)<=tolerance?priority:best;
}

export function patternClasses(root,intervals,bass=null) {
  if (!Number.isInteger(root)||root<0||root>11||!Array.isArray(intervals)||!intervals.length||
      !Array.from(intervals).every(Number.isSafeInteger)||
      (bass!==null&&(!Number.isInteger(bass)||bass<0||bass>11))) throw RangeError("Invalid pitch pattern");
  const pcs=new Set(intervals.map(n=>mod(root+mod(n))));
  if (bass!==null) pcs.add(bass);
  return [...pcs];
}

export function degreeLabel(interval,index) {
  if (!Number.isInteger(interval)||interval<0||interval>11||!Number.isInteger(index)||index<0||index>6)
    throw RangeError("Expected pitch class and degree index");
  const delta=interval-natural[index];
  return (delta<0?"b":"#").repeat(Math.abs(delta))+(index+1);
}

// Labels in diagrams can require more accidentals than score tonic fields.
export function writtenOctave(midi,name) {
  if (!midiKey(midi) || typeof name!=="string") throw RangeError("Expected MIDI key and note name");
  const m=/^([A-G])(b{1,6}|#{1,6}|x)?$/.exec(asciiSigns(name));
  if (!m) throw RangeError("Invalid note name");
  const signs=m[2]??"";
  const alter=signs==="x"?2:signs.startsWith("b")?-signs.length:signs.length;
  const octave=(midi-natural[steps.indexOf(m[1])]-alter)/12-1;
  if (!Number.isInteger(octave)) throw RangeError("Pitch does not match spelling");
  return octave;
}

// Diatonic degrees are one-based and wrap independently of chromatic pitch.
export function stackedDegrees(count,step,{first=1}={}) {
  if (!Number.isInteger(count)||count<1||count>128||
      !Number.isInteger(step)||step<1||step>8||!Number.isInteger(first)||first<1||first>7)
    throw RangeError("Invalid diatonic stack");
  return Array.from({length:count},(_,i)=>(first-1+i*(step-1))%7+1);
}

// Construct the lowest ordered close position before lowering a voice.
// The close-position window is independent of the final playable-key mask.
export function planDrop(root,intervals,voice,{keys,lo=0,hi=127,bassMax=hi,
    diminishedSeventh=false}={}) {
  if (!Number.isInteger(root)||root<0||root>11||![2,3].includes(voice)||
      !midiKey(lo)||!midiKey(hi)||lo>hi||!midiKey(bassMax)||
      !Array.isArray(keys)||keys.length>128||!Array.from(keys).every(midiKey))
    throw RangeError("Invalid drop register");
  const shell=chordShell(intervals,diminishedSeventh);
  if (intervals.length<4) return null;
  const skeleton=shell?[0,shell[1],intervals[2],shell[2]]:intervals.slice(0,4);
  const available=new Set(keys),close=[];
  let n=lo;
  for (const degree of skeleton) {
    while (n<=hi&&(!available.has(n)||mod(n-root)!==mod(degree))) n++;
    if (n>hi||(!close.length&&n>bassMax)) return null;
    close.push(n++);
  }
  const notes=dropVoicing(close,voice);
  return notes&&notes.every(x=>available.has(x))?{close,notes}:null;
}

// Place a specific ordered set of chord members, one per target.
// No substitution when a requested member is unavailable.
export function placeMembers(root,intervals,targets,{lo=0,hi=127,allowed,bassPenalty}={}) {
  if (!Array.isArray(intervals)||!intervals.length||intervals.length>128||
      !Array.from(intervals).every(Number.isSafeInteger)||!Array.isArray(targets)||
      intervals.length!==targets.length||!Array.from(targets).every(Number.isFinite))
    throw RangeError("Invalid chord member targets");
  const used=[];
  for (const [index,interval] of intervals.entries()) {
    const item=placeChordTone(root,[interval],targets[index],{
      lo,hi,used,allowed,penalty:index===0?bassPenalty:undefined});
    if (!item) return null;
    used.push(item.note);
  }
  return used;
}

const stackNames={
  "3,6":["diminished","°","dim"],"3,7":["minor","","m"],
  "4,7":["major","",""],"4,8":["augmented","+","aug"],
  "3,6,9":["diminished7","°7","dim7"],"3,6,10":["halfDiminished7","ø7","m7b5"],
  "3,7,10":["minor7","7","m7"],"3,7,11":["minorMajor7","maj7","m(maj7)"],
  "4,7,10":["dominant7","7","7"],"4,7,11":["major7","maj7","maj7"],
  "4,8,11":["augmentedMajor7","+maj7","maj7(#5)"],"4,8,10":["augmented7","+7","7(#5)"],
  "4,6,10":["dominantFlatFive","7(b5)","7(b5)"],"4,6,11":["majorSevenFlatFive","maj7(b5)","maj7(b5)"]
};

// Canonical ASCII names. Keep rendering choices (accidental glyphs, root
// marker and local chord vocabulary) outside the interval calculation.
const simpleNames=["1","b2","2","b3","3","4","b5","5","b6","6","b7","7"];
const tensionNames={1:"b9",2:"9",3:"#9",5:"11",6:"#11",8:"b13",9:"13"};

export function chordDegreeLabel(interval,quality="",{extended=false,tension=false}={}) {
  if (!Number.isSafeInteger(interval)||typeof quality!=="string"||
      typeof extended!=="boolean"||typeof tension!=="boolean") throw RangeError("Invalid chord degree");
  const d=mod(interval),q=quality.replaceAll("♭","b").replaceAll("♯","#");
  if (tension&&tensionNames[d]) return tensionNames[d];
  if (tensionNames[d]&&/^[b#]/.test(tensionNames[d])&&q.includes(tensionNames[d]))
    return tensionNames[d];
  if (d===8&&(/^(aug|\+)/i.test(q)||q.includes("#5"))) return "#5";
  if (d===9&&/^(?:dim7|°7)$/i.test(q)) return "bb7";
  if (extended) {
    if (d===2&&!q.endsWith("sus2")) return "9";
    if (d===5&&!q.endsWith("sus4")) return "11";
    if (d===9&&!/^(?:m?6|m?6\/9)$/.test(q)) return "13";
  }
  return simpleNames[d];
}

export function scaleDegreeLabel(interval,intervals,{diatonic=false,overrides={}}={}) {
  if (!Number.isInteger(interval)||interval<0||interval>11||typeof diatonic!=="boolean"||
      !Array.isArray(intervals)||!intervals.length||intervals.length>12||
      !Array.from(intervals).every(n=>Number.isInteger(n)&&n>=0&&n<12)||
      new Set(intervals).size!==intervals.length||!overrides||typeof overrides!=="object")
    throw RangeError("Invalid scale degree");
  if (diatonic) checkSeven(intervals);
  const index=intervals.indexOf(interval);
  if (index<0) return null;
  if (diatonic) return degreeLabel(interval,index);
  if (Object.hasOwn(overrides,interval)) {
    const name=overrides[interval];
    if (typeof name!=="string"||!/^([b#]{0,6})[1-7]$/.test(name)||
        degreeLabel(interval,Number(name.at(-1))-1)!==name) throw RangeError("Inconsistent degree spelling");
    return name;
  }
  return interval===6?"#4":simpleNames[interval];
}

export function chordMembers(root,intervals,{added=[],required=intervals,rootless=false,bass=null}={}) {
  for (const row of [intervals,added,required]) {
    if (!Array.isArray(row)||row.length>128||!Array.from(row).every(Number.isSafeInteger))
      throw RangeError("Invalid chord members");
  }
  if (!intervals.length||typeof rootless!=="boolean") throw RangeError("Invalid chord policy");
  const tones=[...new Set([...intervals,...added].map(mod))];
  const must=[...new Set([...required,...added].map(mod))].filter(n=>!rootless||n!==0);
  if (must.some(n=>!tones.includes(n))) throw RangeError("Required member outside chord");
  return {tones,required:must,pcs:patternClasses(root,tones,bass)};
}

export function harmonizeScale(intervals,size=3) {
  return stackScale(intervals,size).map(({indices,offsets})=>{
    const shape=offsets.map(n=>n-offsets[0]);
    const [quality,,suffix]=stackNames[shape.slice(1).join()]??[null,null,null];
    return {indices,offsets,intervals:shape,quality,suffix};
  });
}

// Enumerate a caller's vocabulary. A scale-contained chord need not be
// a stack of thirds (for example, a suspended chord).
export function chordCatalog(pcs,patterns,{filter="all",order="root"}={}) {
  if (!Array.isArray(pcs)||!pcs.length||pcs.length>12||new Set(pcs).size!==pcs.length||
      !Array.from(pcs).every(n=>Number.isInteger(n)&&n>=0&&n<12)||!Array.isArray(patterns)||patterns.length>256||
      !["all","inside","outside","stacked"].includes(filter)||!["root","quality","degree"].includes(order))
    throw RangeError("Invalid chord catalog");
  const ranks=new Map(),rows=[];
  for (const pattern of patterns) {
    const {quality,intervals}=pattern??{};
    if (typeof quality!=="string"||!quality.length||quality.length>128||ranks.has(quality)||
        !Array.isArray(intervals)||intervals.length>32) throw RangeError("Invalid chord pattern");
    ranks.set(quality,ranks.size);
    const offsets=patternClasses(0,intervals);
    for (let root=0;root<12;root++) {
      const notes=offsets.map(n=>mod(n+root)),outside=notes.filter(pc=>!pcs.includes(pc));
      const i=pcs.indexOf(root);
      if (filter==="inside"&&outside.length||filter==="outside"&&!outside.length) continue;
      if (filter==="stacked") {
        if (i<0||![3,4].includes(notes.length)) continue;
        const stack=new Set(notes.map((_,j)=>pcs[(i+2*j)%pcs.length]));
        if (!notes.every(pc=>stack.has(pc))) continue;
      }
      rows.push({root,quality,degree:i<0?null:i+1,pcs:notes,outside});
    }
  }
  return rows.sort((a,b)=>{
    const q=ranks.get(a.quality)-ranks.get(b.quality);
    if (order==="degree") return (a.degree??13)-(b.degree??13)||a.pcs.length-b.pcs.length||q||a.root-b.root;
    return order==="root"?a.root-b.root||q:q||a.root-b.root;
  });
}
