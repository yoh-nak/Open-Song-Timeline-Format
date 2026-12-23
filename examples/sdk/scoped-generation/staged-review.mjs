// SPDX-License-Identifier: MIT
// Independent receiver for the Python staged-arrangement-v1 reference host.
import assert from "node:assert/strict";
import {createHash} from "node:crypto";
import {isDeepStrictEqual} from "node:util";
import {ByteSequence} from "../../../sdk/typescript/dist/index.js";
import {appendValidatedArrayMembers, removeValidatedArrayMember, parseJson} from "../../../sdk/typescript/dist/json.js";
import {inspectEditionCore} from "../../../sdk/typescript/dist/validation.js";
import {parseDraftToolProposalRequest} from "../../../sdk/typescript/dist/tool-negotiation.js";
import {groupSpans} from "../../../sdk/grouped-meter/grouped-meter.mjs";
import {groupedPart} from "./grouped.mjs";

const limit = 262144;
const hash = bytes => createHash("sha256").update(bytes).digest("hex");
const pitch = {C:0,D:2,E:4,F:5,G:7,A:9,B:11};
const tick = x => Number.isSafeInteger(x) && x >= 0;
const end = row => row.start + row.duration;
const keys = (obj, names) => assert.deepEqual(Object.keys(obj).sort(), [...names].sort());
function one(rows, id) {
  const matches = rows.filter(r => r.id === id);
  assert.equal(matches.length, 1);
  return matches[0];
}

// Python emits ASCII escapes on newly appended strings. Keep all original bytes intact.
function append(bytes, path, rows) {
  const edited = appendValidatedArrayMembers(bytes, path, rows, limit).copyBytes();
  const text = rows.map(r => JSON.stringify(r)).join(",");
  const escaped = text.replace(/[^\x00-\x7e]/g, c => "\\u"+c.charCodeAt(0).toString(16).padStart(4,"0"));
  if (escaped === text) return edited;
  let i = 0;
  while (i < bytes.length && bytes[i] === edited[i]) i++;
  if (edited[i] === 44) i++; // separator after the last existing row
  const j = i + Buffer.byteLength(text);
  assert.equal(Buffer.from(edited.subarray(i,j)).toString(), text);
  const result = Buffer.concat([edited.subarray(0,i), Buffer.from(escaped), edited.subarray(j)]);
  assert(result.length <= limit);
  return result;
}

function barMap(score, q) {
  assert(tick(q.start) && tick(q.end) && q.start < q.end && q.end <= (score.timeline.duration ?? Number.MAX_SAFE_INTEGER));
  const groups = new Map(Object.entries(q.groups)), bars = [];
  let prior;
  for (const m of q.meters) {
    assert(tick(m.at) && tick(m.numerator) && m.numerator > 0 && m.numerator <= 64 &&
      [1,2,4,8,16,32,64].includes(m.denominator));
    assert(prior ? m.at > prior.at : m.at === 0);
    if (m.at >= q.end) { prior = m; continue; }
    if (prior) assert.equal((m.at-prior.at) % prior.width, 0);
    const width = score.ppq * 4 * m.numerator / m.denominator;
    assert(tick(width) && width > 0);
    prior = {at:m.at, width};
  }
  for (let at=q.start; at<q.end;) {
    const m = q.meters.findLast(m => m.at <= at);
    const width = score.ppq * 4 * m.numerator / m.denominator;
    const stop = at+width;
    assert(bars.length < 32 && stop <= q.end && (at-m.at)%width === 0);
    assert(!q.meters.some(change => change.at > at && change.at < stop));
    const meter = m.numerator+"/"+m.denominator;
    let spans;
    if (["5/4","7/8"].includes(meter)) {
      spans = groupSpans(score.ppq, m.numerator, m.denominator, groups.get(String(at)));
      groups.delete(String(at));
    } else {
      assert(["3/4","4/4","6/8"].includes(meter));
      const count = meter === "6/8" ? 2 : m.numerator;
      assert.equal(width%count, 0);
      spans = Array.from({length:count}, (_,i) => [width*i/count,width/count]);
    }
    bars.push({at,stop,spans});
    at = stop;
  }
  assert.equal(groups.size, 0);
  return bars;
}

function windows(bars, chords, role) {
  return bars.map(({at,stop,spans}) => {
    if (role === "rhythm") return {start:at, spans};
    const edges = new Set([stop, ...spans.map(([offset]) => at+offset)]);
    for (const c of chords) for (const x of [c.start,end(c)]) if (at<x && x<stop) edges.add(x);
    assert(edges.size <= 65);
    const times = [...edges].sort((a,b) => a-b);
    return {start:at, spans:times.slice(1).map((x,i) => [times[i]-at,x-times[i]])};
  });
}

function drumWindows(grid, q, sections, recipe) {
  keys(recipe, ["swing","fill"]);
  const {swing,fill} = recipe;
  assert(Number.isInteger(swing) && swing >= 50 && swing <= 75 && typeof fill === "boolean");
  return grid.map(({start,spans}) => {
    const {numerator:n,denominator:d} = q.meters.findLast(m => m.at <= start);
    const total = spans.reduce((sum,[,width]) => sum+width,0);
    const ending = fill && sections.some(s => end(s) === start+total);
    const result = [];
    for (const [offset,width] of spans) {
      const simple = d === 4 && (n === 3 || n === 4);
      const count = simple ? 2 : width*n/total;
      assert(count === 2 || count === 3);
      let left = offset;
      for (let j=1; j<=count; j++) {
        const right = offset + Math.floor(simple && j===1 ? width*swing/100 : width*j/count);
        if (ending && offset+width === total) {
          const mid = Math.floor((left+right)/2);
          assert(mid > left);
          result.push([left,mid-left]);
          left = mid;
        }
        assert(right > left);
        result.push([left,right-left]);
        left = right;
      }
    }
    return {start,spans:result};
  });
}

function timedWindows(gates, grid, chords, role) {
  assert(gates && typeof gates === "object" && !Array.isArray(gates));
  keys(gates,grid.map(w => String(w.start)));
  return grid.map(({start,spans}) => {
    const row = gates[start];
    assert(Array.isArray(row) && row.length === spans.length);
    const stop = spans.reduce((total,[,width]) => total+width,0);
    let last = 0;
    return row.map((gate,i) => {
      if (gate === null) return null;
      assert(Array.isArray(gate) && gate.length === 2 && gate.every(tick));
      const [delay,length] = gate, [offset,width] = spans[i];
      const at = offset+delay;
      assert(delay < width && length > 0 && at >= last && at+length <= stop,"invalid gate");
      if (role !== "rhythm") {
        assert(chords.some(c => c.start <= start+at && end(c) >= start+at+length),"chord boundary");
      }
      last = at+length;
      return [at,length];
    });
  });
}

function checkedRecord(records, id, stage, parents, q) {
  assert.match(id, /^[0-9a-f]{64}$/);
  const raw = records[id];
  assert(typeof raw === "string" && Buffer.byteLength(raw) <= limit && hash(raw) === id, "candidate digest");
  const record = parseJson(Buffer.from(raw), "round-trip");
  keys(record, ["request","payload"]);
  const envelope = parseDraftToolProposalRequest(Buffer.from(JSON.stringify(record.request)));
  const {provider, settings} = envelope.input;
  assert(typeof provider.id === "string" && provider.id && typeof provider.version === "string" && provider.version);
  if (provider.id === "local") assert.deepEqual(provider, {id:"local",version:"1",sdk:"1.1.27"});
  assert(tick(settings.seed) && settings.seed <= 0xffffffff);
  if (Object.hasOwn(provider,"allowedUses")) {
    assert(Array.isArray(provider.allowedUses) && provider.allowedUses.every(x => typeof x === "string") &&
      provider.allowedUses.includes(q.use), "use denied");
  }
  assert.equal(envelope.input.stage,stage,"wrong stage");
  assert.deepEqual(envelope.input.parents,parents,"wrong parents");
  assert.deepEqual(envelope.input.context,q,"wrong context");
  return {record,envelope};
}

// Inspect only selected records. No prompts, provider-specific settings or payloads in the summary.
export function selectionOrigins(records, selected, q) {
  const stages = ["structure","harmony",...q.parts];
  keys(selected,stages);
  const parents = {};
  const origins = {};
  for (const stage of stages) {
    assert(["structure","harmony","melody","bass","rhythm"].includes(stage));
    const id = selected[stage];
    const {envelope} = checkedRecord(records,id,stage,parents,q);
    const {provider,settings} = envelope.input;
    origins[stage] = {id,operation:envelope.operation,seed:settings.seed,
      provider:{id:provider.id,version:provider.version},
      allowedUses:provider.allowedUses ?? [q.use],
      useSource:Object.hasOwn(provider,"allowedUses") ? "provider" : "context"};
    if (stage === "structure" || stage === "harmony") parents[stage] = id;
  }
  return origins;
}

function selectedRecord(records, id, stage, parents, upstream, q, material, grid) {
  const {record,envelope} = checkedRecord(records,id,stage,parents,q);
  const {provider,settings} = envelope.input;
  const input = {stage, parents, upstream, context:q, material, provider, settings};
  const divided = Object.hasOwn(settings,"drumGrid");
  if (divided) {
    assert(stage === "rhythm" && Object.hasOwn(settings,"gates"));
    grid = drumWindows(grid,q,upstream.structure.sections,settings.drumGrid);
  }
  if (grid) input.windows = grid;
  const timed = Object.hasOwn(settings,"gates");
  assert(!timed || grid);
  const infill = grid && Object.hasOwn(upstream.structure.roles[stage],"keepNoteIds");
  if (infill) assert(timed && stage !== "rhythm" && q.harmony === "reuse");
  const operation = infill ? (grid.length === 1 ? "example.org/staged-arrangement-v4" :
    "example.org/staged-arrangement-v5") : divided ? "example.org/staged-arrangement-v3" : timed ? "example.org/staged-arrangement-v2" : "example.org/staged-arrangement-v1";
  assert.deepEqual(envelope, {revision:1,operation,target:"core-selection",input});
  if (!grid) return record.payload;
  return {grid,rows:record.payload, timing:timed ? timedWindows(settings.gates,grid,upstream.harmony,stage) : []};
}

function checkStructure(score, q, layout, bars) {
  assert(q.template.layouts.some(l => isDeepStrictEqual(l,layout)));
  const active = score.timeline.sections.filter(s => s.start < q.end && end(s) > q.start).sort((a,b) => a.start-b.start);
  if (active.length) assert.deepEqual(layout.sections,active);
  else assert.equal(q.template.addSections,true);
  const ids = new Set(score.timeline.sections.map(s => s.id));
  let cursor = q.start;
  for (const s of layout.sections) {
    const partial = active.length === 1 && q.harmony === "reuse";
    const start = partial ? Math.max(s.start,q.start) : s.start;
    const stop = partial ? Math.min(end(s),q.end) : end(s);
    assert(start === cursor && tick(s.duration) && stop > cursor && bars.some(b => b.stop === stop));
    if (!active.length) {
      keys(s, ["id","name","start","duration"]);
      assert(typeof s.id === "string" && s.id && !ids.has(s.id) && typeof s.name === "string" && s.name);
      ids.add(s.id);
    }
    cursor = stop;
  }
  assert.equal(cursor,q.end);
  const roles = Object.keys(layout.roles);
  assert(roles.every(r => ["melody","bass","rhythm"].includes(r)));
  assert.equal(new Set(roles.map(r => layout.roles[r].track)).size,roles.length);
  return active.length === 0;
}

function checkHarmony(score, q, chords) {
  const all = score.harmony.chords, ids = new Set(all.map(c => c.id));
  assert.equal(ids.size,all.length);
  const active = all.filter(c => c.start < q.end && end(c) > q.start);
  if (q.harmony === "reuse") assert.deepEqual(chords,active);
  else {
    assert(q.harmony === "create" && !active.length);
    assert.deepEqual(chords.map(c => c.duration),q.template.durations);
  }
  let cursor = q.start;
  for (const c of [...chords].sort((a,b) => a.start-b.start)) {
    assert(tick(c.start) && tick(c.duration) && c.duration > 0 && tick(end(c)));
    assert.equal(Math.max(q.start,c.start),cursor);
    assert(end(c) > cursor && cursor < q.end);
    cursor = Math.min(q.end,end(c));
    assert(Object.hasOwn(pitch,c.root.step) && Number.isInteger(c.root.alter) && Math.abs(c.root.alter)<=2);
    assert(c.intervals.every(Number.isInteger) && ["0,3,6","0,3,7","0,4,7","0,4,8"].includes(c.intervals.join(",")));
  }
  assert.equal(cursor,q.end);
  if (q.harmony === "create") {
    cursor = q.start;
    for (const c of chords) {
      keys(c,["id","start","duration","label","intervals","root"]);
      assert(c.start === cursor && typeof c.id === "string" && c.id && !ids.has(c.id) &&
        typeof c.label === "string" && c.label);
      ids.add(c.id);
      cursor = end(c);
    }
    assert.equal(cursor,q.end);
  }
}

function replay(bytes, q, selected, records) {
  const base = inspectEditionCore(ByteSequence.capture(bytes,limit));
  assert.equal(base.version,"6.0.0");
  const score = parseJson(bytes);
  assert.deepEqual(score.song.key,q.key);
  assert.deepEqual(score.timeline.meterChanges,q.meters);
  assert(q.key.state === "tonal" && ["major","minor"].includes(q.key.mode) &&
    q.key.tonic.alter === 0 && Object.hasOwn(pitch,q.key.tonic.step));
  assert(!score.timeline.keyChanges?.length && !score.harmony.scales.length);
  assert(q.parts.length && new Set(q.parts).size === q.parts.length &&
    q.parts.every(r => ["melody","bass","rhythm"].includes(r)));
  keys(selected,["structure","harmony",...q.parts]);
  const bars = barMap(score,q), timeline = score.timeline;
  const material = {sections:timeline.sections,chords:score.harmony.chords,ppq:score.ppq};
  const structure = selectedRecord(records,selected.structure,"structure",{},{},q,material);
  const add = checkStructure(score,q,structure,bars);
  const parents = {structure:selected.structure};
  const harmony = selectedRecord(records,selected.harmony,"harmony",parents,{structure},q,material);
  checkHarmony(score,q,harmony);
  parents.harmony = selected.harmony;
  if (add) bytes = append(bytes,["timeline","sections"],structure.sections);
  if (q.harmony === "create") bytes = append(bytes,["harmony","chords"],harmony);
  const replace = new Map(Object.entries(q.replace));
  const counts = new Map();
  function count(v) {
    if (typeof v === "string") counts.set(v,(counts.get(v) ?? 0)+1);
    else if (v && typeof v === "object") Object.values(v).forEach(count);
  }
  if (replace.size) count(score);
  const changes = [], events = new Map();
  for (const role of q.parts) {
    const binding = structure.roles[role], track = one(score.tracks,binding.track);
    const targets = new Set(bars.map(b => binding.clips[b.at]));
    const clips = track.clips.filter(c => targets.has(c.id));
    const pulses = windows(bars,harmony,role);
    const {rows,timing,grid} = selectedRecord(records,selected[role],role,parents,{structure,harmony},q,{...material,clips},pulses);
    assert(Array.isArray(rows) && rows.length === bars.length);
    for (const [i,{at,stop}] of bars.entries()) {
      const row = rows[i], spans = grid[i].spans;
      keys(row,["start","velocity","indices"]);
      assert(row.start === at && tick(row.velocity) && row.velocity > 0 && row.velocity <= 127);
      assert(Array.isArray(row.indices) && row.indices.length === spans.length &&
        row.indices.every(x => tick(x) && x < 3));
      const clip = one(clips,binding.clips[at]);
      const infill = Object.hasOwn(binding,"keepNoteIds");
      if (infill) {
        assert(!replace.has(clip.id) && clip.notes.length > 0 && clip.notes.length <= 64);
        assert.deepEqual(binding.keepNoteIds,clip.notes.map(n => n.id));
        assert.equal(new Set(binding.keepNoteIds).size,clip.notes.length);
        assert(targets.size === 1 && timing.some(row => row.some(Boolean)));
      } else if (clip.notes.length) {
        assert(replace.has(clip.id) && clip.notes.length <= 64);
        assert.deepEqual(replace.get(clip.id),clip.notes.map(n => n.id));
        replace.delete(clip.id);
        const path = ["tracks",score.tracks.indexOf(track),"clips",track.clips.indexOf(clip),"notes"];
        for (let j=clip.notes.length-1;j>=0;j--) {
          const n = clip.notes[j];
          assert(counts.get(n.id) === 1 && Object.keys(n).every(k =>
            ["id","start","duration","velocity","pitch","soundSlotId"].includes(k)));
          assert(clip.start+n.start >= at && n.duration > 0 && clip.start+end(n) <= stop);
          bytes = removeValidatedArrayMember(bytes,path,j,limit).copyBytes();
        }
      }
      const req = {id:"stage-"+role+"-"+at,trackId:track.id,clipId:clip.id,startTick:at,velocity:row.velocity};
      const roots = [];
      if (role === "rhythm") {
        assert.equal(binding.slots.length,3);
        [req.kickSlotId,req.snareSlotId,req.hatSlotId] = binding.slots;
      } else {
        for (const [offset] of spans) {
          const {root} = harmony.find(c => c.start <= at+offset && end(c) > at+offset);
          roots.push((pitch[root.step]+root.alter+12)%12);
        }
        req.rootPitch = (role === "melody" ? 60 : 36)+roots[0];
      }
      const result = groupedPart(bytes,role,req,stop,spans,roots,null,limit,row.indices,timing[i],
        infill || (role !== "rhythm" && timing.length === 1), infill);
      bytes = result.bytes;
      if (infill && !result.notes.length) continue;
      for (const note of result.notes) {
        const start = clip.start + note.start;
        const key = JSON.stringify([track.id,start]);
        assert(!events.has(key));
        const event = {role,track:track.id,start,duration:note.duration,velocity:note.velocity};
        if (role === "rhythm") event.soundSlotId = note.soundSlotId;
        else event.pitch = note.pitch;
        events.set(key,Object.freeze(event));
      }
      changes.push({role,track:track.id,clip:clip.id,start:at,end:stop,notes:result.notes.length});
    }
  }
  assert.equal(replace.size,0);
  return {bytes,changes,events,sections:structure.sections,harmony};
}

// The host supplies its own scope, selected IDs and intended use. Only opaque
// handles returned by this instance can commit a previously checked result.
export class ReviewHost {
  #bytes;
  #revision;
  #reviews = new WeakMap();
  #undo;
  #sequence = 0;
  constructor(source, revision) {
    assert(typeof revision === "string" && revision);
    this.#bytes = Buffer.from(source);
    this.#revision = revision;
  }
  snapshot() {
    return {source:Buffer.from(this.#bytes), revision:this.#revision};
  }
  review(context, selected, records, use) {
    assert(context.revision === this.#revision && context.sha256 === hash(this.#bytes), "stale base");
    assert(typeof use === "string" && use && context.use === use, "wrong use");
    const result = replay(this.#bytes,context,selected,records);
    const {bytes,changes} = result;
    const handle = Object.freeze({selected:Object.freeze({...selected}), resultSha256:hash(bytes),
      changes:Object.freeze(changes.map(Object.freeze))});
    this.#reviews.set(handle,{...result,revision:this.#revision});
    return handle;
  }
  compare(left, right) {
    const a = this.#reviews.get(left), b = this.#reviews.get(right);
    assert(a && b, "unknown or stale review");
    const keys = new Set([...a.events.keys(), ...b.events.keys()]);
    const events = [];
    for (const key of keys) {
      const before = a.events.get(key) ?? null, after = b.events.get(key) ?? null;
      if (!isDeepStrictEqual(before,after)) events.push({before,after});
    }
    events.sort((l,r) => (l.before ?? l.after).start - (r.before ?? r.after).start);
    return {sectionsChanged:!isDeepStrictEqual(a.sections,b.sections),
      chordsChanged:!isDeepStrictEqual(a.harmony,b.harmony), events};
  }
  apply(handle) {
    const verified = this.#reviews.get(handle);
    assert(verified && verified.revision === this.#revision, "unknown or stale review");
    this.#undo = this.#bytes;
    this.#bytes = verified.bytes;
    this.#advance();
  }
  undo() {
    assert(this.#undo, "nothing to undo");
    this.#bytes = this.#undo;
    this.#undo = undefined;
    this.#advance();
  }
  #advance() {
    this.#revision += ":" + ++this.#sequence;
    this.#reviews = new WeakMap();
  }
}
