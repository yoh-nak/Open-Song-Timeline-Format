// Replay package entry points; compare both implementations with the input, then with each other.
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { createHash } from "node:crypto";
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";

const [npm, python, site] = process.argv.slice(2);
const { stageNotationMelody: stage, SdkError } =
  await import(pathToFileURL(resolve(npm, "dist/core-entry.js")).href);
const digest = b => createHash("sha256").update(b).digest("hex");
const chord = (prefix, size, start = 1440, end = 2400, pitch = 60) =>
  Array.from({length: size}, (_, i) => [prefix+i, start, end, pitch+i]);
const triad = chord("u", 3);
const bass = chord("l", 2, 1200, 2640, 48);
const cases = [];
function add(upper, lower, options = {}) {
  cases.push({upper, lower, lengths: [1920,1920], ...options});
}
for (let n = 2; n <= 8; n++) {
  add(chord("u", n), undefined);
  add(chord("u", n), []);
  add([], chord("l", n));
  add(chord("u", n), chord("l", n)); // unison across voices
  add(chord("u", n), bass);
}
add([], []);
add(chord("u", 1), chord("l", 1), {allow:false});
add(triad, chord("l", 2, 0, 360), {dotted:true});
for (const [n,d] of [[3,4],[4,4],[5,8],[6,8],[7,8],[9,8],[12,8]]) {
  const bar = n*1920/d;
  add(chord("u",3,bar-240,bar+240), chord("l",2,0,bar), {meters:[[0,n,d],[1,4,4]],lengths:[bar,1920]});
}
add(chord("u",3,240,720), chord("l",2,480,1680),
  {meters:[[0,5,8,[2,3]],[2,7,8,[3,2,2]]],pickup:480,lengths:[480,1200,1680]});
for (const n of [3,5]) {
  const run = (prefix,k) => Array.from({length:k},(_,i) =>
    chord(prefix+i+"-",2,i*480/k,(i+1)*480/k)).flat();
  add(run("u",n), run("l",8-n), {tuplets:[["melody",0,n],["lower",0,8-n]]});
}
const dense = prefix => Array.from({length:512},(_,i) => [prefix+i,i*240,i*240+240,i%128]);
const full = {lengths:Array(64).fill(1920)};
add(dense("a"),dense("b"),full);
add(chord("u",3,0,5760),chord("l",2,1920,3840),{lengths:[1920,1920,1920]});
const bad = {error:"SDK.INVALID_ARGUMENT"};
add([], [...dense("b"),["extra",0,240,127]],{...full,...bad});
add(triad,bass,{...bad,meters:[[0,2,4]]});
add(triad,bass,{...bad,tuplets:[["lower",0,7]]});
add(triad,undefined,{...bad,tuplets:[["lower",0,3]]});
add(chord("u",9), [],bad);
add([],chord("l",9),bad);
add(triad,bass,{...bad,allow:false});
add(triad,triad,bad);
add(triad,[...bass,["dup",1200,2640,48]],bad);
const legacy = process.argv.includes("--sdk-1.1.27");
add([...triad,["short",1440,1920,80]],bass,legacy ? bad : {});
add(triad,[...bass,["overlap",1440,2400,60]],bad);
add(triad,bass,{...bad,meters:[[0,5,8,[2,2]]]});
add(triad,bass,{...bad,pickup:1920});
add(triad,bass,{...bad,tuplets:[["lower",240,3]]});
add(triad,bass,{...bad,tuplets:[["melody",0,3],["melody",0,5]]});
add(chord("u",2,0,120),bass,bad);

if (!legacy) {
  for (const ticks of [240, 480, 720, 960, 1200, 1440, 1680]) {
    for (const pitch of [60, 64, 67]) {
      const partial = [60, 64, 67].map(p => ["u"+p, ticks-240, p===pitch ? ticks : ticks+480, p]);
      const unison = [["l", ticks-240, ticks+240, 64]];
      const opts = {pickup:ticks, lengths:[ticks,1920]};
      add(partial, unison, opts);
      add(unison, partial, opts);
    }
  }
  add([["a",1440,1920,60],["b",1440,3840,64],["c",1440,4080,67]], [], {lengths:[1920,1920,1920]});
  add([...triad,["short",1440,1680,80]],bass,bad);
}
const notes = rows => rows?.map(([id,startTick,endTickExclusive,pitch]) =>
  ({id,startTick,endTickExclusive,pitch}));
function render(c, source) {
  return stage(c.lengths.length, notes(c.upper), source, c.allow ?? true, notes(c.lower),
    c.dotted, c.tuplets, c.meters, c.pickup).copyBytes();
}
function inspect(bytes, c) {
  const {tracks,notation,timeline} = JSON.parse(Buffer.from(bytes));
  const ticks = q => 480*q.numerator/q.denominator;
  assert.deepEqual(notation.measures.map(m => ticks(m.durationQuarter)), c.lengths);
  const starts = c.lengths.map((_,i) => c.lengths.slice(0,i).reduce((a,b)=>a+b,0));
  assert.equal(timeline.barOrigin,c.pickup ?? 0);
  assert.deepEqual(timeline.meterChanges, (c.meters ?? [[0,4,4]]).map(([i,n,d]) =>
    ({at:starts[i],numerator:n,denominator:d})));
  assert.equal(tracks.length, c.lower ? 2 : 1);
  const ties = [], groups = new Set();
  for (const [v,track] of tracks.entries()) {
    const rows = v ? c.lower : c.upper;
    const voice = v ? "lower-voice" : "voice";
    const ordered = rows.toSorted((a,b) => a[1]-b[1] || a[3]-b[3]);
    assert.deepEqual(track.clips[0].notes.map(n => [n.id,n.start,n.start+n.duration,n.pitch]), ordered);
    const events = notation.events.filter(e => e.voiceId === voice);
    const last = new Map();
    let cursor = 0;
    for (let i = 0; i < events.length;) {
      const sounding = ordered.filter(([,a,b]) => a<=cursor && cursor<b);
      const count = sounding.length || 1;
      const end = cursor + ticks(events[i].durationQuarter);
      const bar = starts.findLastIndex(t => t<=cursor);
      assert.ok(end>cursor && end<=starts[bar]+c.lengths[bar]);
      assert.ok(!rows.some(([,a]) => cursor<a && a<end));
      const group = events[i].chordGroup;
      if (count>1) {
        assert.ok(group && !groups.has(group));
        groups.add(group);
      } else assert.equal(group,undefined);
      for (let j=0;j<count;j++) {
        const e = events[i+j];
        assert.equal(e.measureId,"bar:"+bar);
        assert.equal(starts[bar]+ticks(e.offsetQuarter),cursor);
        assert.equal(ticks(e.durationQuarter),end-cursor);
        assert.equal(e.chordGroup,group);
        assert.equal(e.kind,sounding.length ? "note" : "rest");
        if (!sounding.length) continue;
        if (c.lower && e.value.type!=="whole") assert.equal(e.stem,v ? "down" : "up");
        const [id,,stop,pitch] = sounding[j];
        const written = e.writtenPitch;
        const semitone = {C:0,D:2,E:4,F:5,G:7,A:9,B:11}[written.step];
        assert.equal(12*(written.octave+1)+semitone+(written.alter?.numerator ?? 0),pitch);
        assert.ok(end<=stop && e.id.startsWith("event:"+id+":"));
        if (last.has(id)) ties.push([last.get(id),e.id]);
        last.set(id,e.id);
      }
      cursor = end;
      i += count;
    }
    assert.equal(cursor,starts.at(-1)+c.lengths.at(-1));
  }
  assert.deepEqual(notation.spans.filter(s=>s.kind==="tie").map(s=>[s.start.eventId,s.end.eventId]),ties);
  if (c.dotted) assert.ok(notation.events.some(e=>e.value.dots===1));
  if (c.tuplets) assert.deepEqual(notation.spans.filter(s=>s.kind==="tuplet").map(s=>s.tuplet.actual),
    c.tuplets.map(row=>row[2]));
}
const results = cases.map((c,i) => {
  if (c.error) {
    assert.throws(()=>render(c), e=>e instanceof SdkError && e.diagnostic.code===c.error, "case "+i);
    return c.error;
  }
  const bytes = render(c);
  inspect(bytes,c);
  const reopened = render({upper:c.upper.toReversed(),lower:c.lower?.toReversed(),
    lengths:c.lengths,allow:c.allow},bytes);
  assert.deepEqual(reopened,bytes);
  return digest(bytes);
});
// A caller replaces both lists. Omission must never turn a two-voice source into one voice.
const base = {upper:triad,lower:bass,lengths:[1920,1920]};
const source = render(base);
const original = digest(source);
for (const c of [{...base,lower:undefined},{...base,allow:false}]) {
  assert.throws(()=>render(c,source),e=>e instanceof SdkError && e.diagnostic.code==="SDK.UNSUPPORTED_FORMAT");
  assert.equal(digest(source),original);
  results.push("SDK.UNSUPPORTED_FORMAT");
}
const changes = [
  {...base,upper:chord("u",3,1440,2400,72)}, {...base,upper:[]},
  {...base,lower:chord("l",2,480,960,43)}, {...base,lower:[]}
];
if (!legacy) changes.push({...base, upper:triad.map((r,i)=>i===1 ? [r[0],1440,1920,r[3]] : r)});
function voiceData(bytes,v) {
  const {tracks,notation} = JSON.parse(Buffer.from(bytes));
  const events = notation.events.filter(e=>e.voiceId===(v ? "lower-voice" : "voice"));
  const ids = new Set(events.map(e=>e.id));
  return [tracks[v], events, notation.spans.filter(s=>ids.has(s.start.eventId))];
}
for (const c of changes) {
  const saved = render(c,source);
  inspect(saved,c);
  const untouched = c.upper===base.upper ? 0 : 1;
  assert.deepEqual(voiceData(saved,untouched),voiceData(source,untouched));
  assert.equal(digest(source),original);
  assert.deepEqual(render(base,saved),source);
  results.push(digest(saved));
}
const replay = `
import hashlib,json,sys
sys.path.insert(0,sys.argv[1])
from ostf_sdk.core import stage_notation_melody as stage, CoreNotePlacement, SdkError
def render(c,source=None):
    def notes(k):
        if k in c: return [CoreNotePlacement(*r) for r in c[k]]
    return stage(len(c["lengths"]),notes("upper"),source,allow_chords=c.get("allow",True),
        lower_voice=notes("lower"),dotted=c.get("dotted"),tuplets=c.get("tuplets"),
        meters=c.get("meters"),pickup_ticks=c.get("pickup")).copy_bytes()
results=[]
cases,base,changes=json.load(sys.stdin)\nfor i,c in enumerate(cases):
    try: data=render(c)
    except SdkError as e:
        assert e.diagnostic.code==c.get("error"), (i,e)
        results.append(e.diagnostic.code)
        continue
    prior={k:v for k,v in c.items() if k in ("lengths","allow","upper","lower")}
    assert render(prior,data)==data,i
    results.append(hashlib.sha256(data).hexdigest())
source=render(base)
for c in ({k:v for k,v in base.items() if k!="lower"},dict(base,allow=False)):
    try: render(c,source)
    except SdkError as e: results.append(e.diagnostic.code)
    else: raise AssertionError("unsafe replacement")
for c in changes:
    saved=render(c,source)
    assert render(base,saved)==source
    results.append(hashlib.sha256(saved).hexdigest())
print(json.dumps(results))
`;
const other = JSON.parse(execFileSync(python,["-ISB","-c",replay,resolve(site)],
  {input:JSON.stringify([cases,base,changes]),encoding:"utf8"}));
assert.deepEqual(other,results);
// SHA-256 of ordered score digests and diagnostic codes from both SDK 1.1.27 packages.
if (!legacy) assert.equal(digest(JSON.stringify(results)), "52114bf370094643131eb2ad4fc1d5c4039b798e9cec833ac029aa8c53809b05");
if (legacy) assert.equal(digest(JSON.stringify(results)), "22c7100149d05dfa7377f9f40a61a8a5aed3bf9bd8f0bbec5d5e4ba48beeb966");
console.log("PASS chords, voices and rhythm: " + results.length + " cases in TypeScript and Python");
