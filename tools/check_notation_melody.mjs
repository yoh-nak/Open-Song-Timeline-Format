// Run against installed package roots or compiled development trees.
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { createHash } from "node:crypto";
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";

const [npm, python, site] = process.argv.slice(2);
const { stageNotationMelody: stage, readCoreNoteWindow, SdkError } =
  await import(pathToFileURL(resolve(npm, "dist/core-entry.js")).href);
const hash = bytes => createHash("sha256").update(bytes).digest("hex");
const held = ["held", 1440, 2400, 61];
const dense = Array.from({ length: 512 }, (_, i) => ["n" + i, 240*i, 240*i+240, i%128]);
// Every positive eighth-grid interval in two bars, including all 64 crossings.
const grid = [];
for (let start = 0; start < 3840; start += 240)
  for (let end = start + 240; end <= 3840; end += 240)
    grid.push([2, [["grid", start, end, 60]]]);
const cases = [
  [1, []], [2, [held]], [2, [held, ["first", 240, 480, 60]]],
  [1, [["a", 0, 240, 0], ["b", 240, 1920, 127]]],
  [3, [["x".repeat(96), 240, 5520, 71]]], [64, dense],
  [64, [["last", 122640, 122880, 64]]],
  ...grid, [0, []], [65, []], [64, [...dense, held]], [2, [held, held]],
  [2, [held, ["other", 1200, 1680, 63]]], [2, [held, ["other", 1440, 2400, 63]]],
  ...[["x".repeat(97), 0, 240, 60], ["a\n", 0, 240, 60], ["a", -240, 240, 60],
      ["a", 1, 240, 60], ["a", 0, 120, 60], ["a", 240, 240, 60], ["a", 0, 2160, 60],
      ["a", 0, 240, -1], ["a", 0, 240, 128], ["a", 0, 240, true]].map(n => [1, [n]])
];
const success = 7 + grid.length;
function checkBars({ events, spans }, count, rows) {
  const ticks = q => q.numerator * 480 / q.denominator;
  let cursor = 0;
  const ties = [];
  let previous;
  for (const event of events) {
    const end = cursor + ticks(event.durationQuarter);
    assert.equal(event.measureId, "bar:" + Math.floor(cursor / 1920));
    assert.equal(ticks(event.offsetQuarter), cursor % 1920);
    assert.ok(end > cursor && end <= cursor - cursor % 1920 + 1920);
    const row = rows.find(([, start, stop]) => start <= cursor && cursor < stop);
    assert.equal(event.kind, row ? "note" : "rest");
    if (row) {
      assert.ok(end <= row[2]);
      if (cursor > row[1]) ties.push([previous, event.id]);
    } else assert.ok(!rows.some(([, start]) => cursor < start && start < end));
    previous = event.id;
    cursor = end;
  }
  assert.equal(cursor, count * 1920);
  assert.deepEqual(spans.filter(s => s.kind === "tie").map(s => [s.start.eventId, s.end.eventId]), ties);
}
const sources = [];
const outcomes = cases.map(([count, rows], i) => {
  const notes = rows.map(([id, startTick, endTickExclusive, pitch]) => ({ id, startTick, endTickExclusive, pitch }));
  if (i >= success) {
    const source = Buffer.from(sources[1]);
    assert.throws(() => stage(count, notes, source), e => e instanceof SdkError && e.diagnostic.code === "SDK.INVALID_ARGUMENT");
    assert.equal(source.toString(), sources[1]);
    return "SDK.INVALID_ARGUMENT";
  }
  const blank = stage(count, []).copyBytes();
  const prior = hash(blank);
  const bytes = stage(count, notes, blank).copyBytes();
  if (i === 1) {
    const changed = stage(count, [{ ...notes[0], pitch: 65 }], bytes).copyBytes();
    assert.equal(readCoreNoteWindow(changed, 0, 3840, 1048576, 100000)[0].pitch, 65);
    assert.deepEqual(stage(count, notes, changed).copyBytes(), bytes);
  }
  const saved = hash(bytes);
  assert.equal(hash(blank), prior);
  assert.deepEqual(stage(count, notes.toReversed(), bytes).copyBytes(), bytes);
  assert.deepEqual(stage(count, [], bytes).copyBytes(), blank);
  assert.deepEqual(readCoreNoteWindow(bytes, 0, count * 1920, 1048576, 100000)
    .map(n => [n.id, n.startTick, n.endTick, n.pitch]), rows.toSorted((a,b) => a[1]-b[1]));
  const doc = JSON.parse(Buffer.from(bytes));
  assert.equal(doc.notation.measures.length, count);
  checkBars(doc.notation, count, rows);
  if (i === 1) {
    const events = doc.notation.events.filter(e => e.kind === "note");
    assert.deepEqual(events.map(e => e.measureId), ["bar:0", "bar:1"]);
    assert.deepEqual(doc.notation.spans.map(s => [s.kind,s.start.eventId,s.end.eventId]),
      [["tie", events[0].id, events[1].id]]);
  }
  doc.notation.unknown = 1;
  const foreign = Buffer.from(JSON.stringify(doc));
  const before = hash(foreign);
  assert.throws(() => stage(count, [], foreign), e => e instanceof SdkError && e.diagnostic.code === "SDK.UNSUPPORTED_FORMAT");
  assert.equal(hash(foreign), before);
  assert.equal(hash(bytes), saved);
  sources.push(Buffer.from(bytes).toString());
  return saved;
});
const replay = `
import json,sys,hashlib
sys.path.insert(0,sys.argv[1])
from ostf_sdk.core import CoreNotePlacement, SdkError, stage_notation_melody as stage
cases,sources=json.load(sys.stdin)
results=[]
for i,(count,rows) in enumerate(cases):
    notes=[CoreNotePlacement(*row) for row in rows]
    if i>=len(sources):
        try: stage(count,notes,sources[1].encode())
        except SdkError as e: results.append(e.diagnostic.code)
        else: raise AssertionError(i)
        continue
    blank=stage(count,[]).copy_bytes()
    data=stage(count,notes,blank).copy_bytes()
    assert data==sources[i].encode(), i
    if i==1:
        changed=stage(count,[CoreNotePlacement("held",1440,2400,65)],data).copy_bytes()
        assert data!=changed and stage(count,notes,changed).copy_bytes()==data
    assert stage(count,notes[::-1],data).copy_bytes()==data
    assert stage(count,[],data).copy_bytes()==blank
    doc=json.loads(data)
    doc["notation"]["unknown"]=1
    foreign=json.dumps(doc,separators=(",",":")).encode()
    try: stage(count,[],foreign)
    except SdkError as e: assert e.diagnostic.code=="SDK.UNSUPPORTED_FORMAT"
    else: raise AssertionError(i)
    results.append(hashlib.sha256(data).hexdigest())
print(json.dumps(results))
`;
const result = JSON.parse(execFileSync(python, ["-ISB", "-c", replay, resolve(site)],
  { input: JSON.stringify([cases, sources]), encoding: "utf8" }));
assert.deepEqual(result, outcomes);
// Frozen against both published 1.1.27 packages. Review compatibility before changing.
assert.equal(hash(JSON.stringify(outcomes)), "eb14c706a7bb8e676fa13564ce744983fe200614274b673afff12a5037df2b99");
console.log("PASS single-voice notation: " + cases.length + " cases in TypeScript and Python");
