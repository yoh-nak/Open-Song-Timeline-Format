import cp from "node:child_process";
import {syncBuiltinESMExports} from "node:module";
import {readFileSync} from "node:fs";
import {join} from "node:path";
import assert from "node:assert/strict";
import {createPreviewRunner} from "./preview_runner.mjs";

const [python, root] = process.argv.slice(2);
const source = readFileSync(join(root, "source.ostf"));
const edit = readFileSync(join(root, "edited.ostf"));
const cast = {lead:"warm", lower:"bright"};
const runner = createPreviewRunner(python);

// Count actual child lifetimes in this test process, including shutdown.
let live = 0, peak = 0;
const ids = [];
const spawn = cp.spawn;
cp.spawn = function(file, args, options) {
  const child = spawn(file, args, options);
  ids.push(args[args.indexOf("--request-id")+1]);
  peak = Math.max(peak, ++live);
  child.once("close", () => live--);
  return child;
};
syncBuiltinESMExports();

async function skipped(jobs) {
  for (const job of jobs) {
    const state = await job.done;
    assert.deepEqual(state, {requestId:job.requestId, cancelled:true, launched:false,
                             code:null, signal:null, result:null});
    assert.equal(await job.firstVoice, false);
    assert.equal(job.cancel(), false);
  }
}

const empty = runner.start(source, cast, 44100);
assert.equal(empty.cancel(), true);
await skipped([empty]);
const burst = Array.from({length:6}, () => runner.start(source, cast, 44100));
assert.throws(() => runner.start(edit, cast, 32000));
await skipped(burst.slice(0,-1));
const initial = await burst.at(-1).done;
assert.ok(initial.launched && initial.result.reset);
assert.deepEqual(ids, [burst.at(-1).requestId]);

const old = runner.start(source, cast, 48000);
assert.equal(await old.firstVoice, true);
const pending = Array.from({length:63}, () => runner.start(source, cast, 24000));
const buffer = Buffer.from(edit), voices = {...cast};
const latest = runner.start(buffer, voices, 44100);
buffer.fill(0);
voices.lead = "bright";
assert.throws(() => runner.start(source, {lead:"missing"}, 44100));
await skipped(pending);
const stopped = await old.done;
assert.ok(stopped.cancelled && stopped.launched && stopped.result === null);
const current = await latest.done;
assert.ok(current.launched && !current.cancelled && !current.result.reset);
assert.deepEqual(current.result.sourceReport.singers, cast);
assert.equal(current.result.sourceReport.timedIpa[0].startFrame, 10875);
assert.deepEqual(ids, [initial.requestId, old.requestId, latest.requestId]);
assert.equal(peak, 1);
assert.equal(live, 0);

const full = await createPreviewRunner(python).start(edit, cast, 44100).done;
assert.ok(full.result.pcm16le.equals(current.result.pcm16le));
console.log("PASS 6 requests -> 1 launch, 64 replacements -> 1 launch, peak", peak,
            "queued cancellation, immutable inputs, full PCM parity");

// Across separate dispatches, preserve the actual source take identity.
const reusable = createPreviewRunner(python, {reuse:true});
const beginCount = ids.length;
const original = await reusable.start(source, cast, 44100).done;
assert.ok(original.launched && original.result.pcm16le.equals(initial.result.pcm16le));
const originalId = original.requestId;
original.result.pcm16le.fill(0);
original.result.sourceReport.singers.lead = "bright";
original.result.sourceReport.timedIpa[0].startFrame = -1;
original.result.sourceReport.scoreClock.duration = 1;

async function reuse(rate, reset) {
  const before = ids.length;
  const job = reusable.start(Buffer.from(source), {...cast}, rate);
  const state = await job.done;
  assert.ok(!state.launched && !state.cancelled && state.code === null && state.signal === null);
  assert.equal(await job.firstVoice, false);
  assert.equal(ids.length, before);
  assert.equal(state.reusedFromRequestId, originalId);
  assert.equal(state.result.sourceReport.requestId, originalId);
  assert.equal(state.result.sourceReport.timedIpa[0].startFrame, 10512);
  assert.deepEqual(state.result.sourceReport.singers, cast);
  assert.notEqual(job.requestId, originalId);
  assert.equal(state.result.requestId, job.requestId);
  assert.equal(state.result.rate, rate);
  assert.equal(state.result.reset, reset);
  assert.deepEqual(state.result.windows, reset ? [{startFrame:0, frameCount:state.result.frames}] : []);
  return state.result;
}

const repeated = await reuse(44100, false);
assert.ok(repeated.pcm16le.equals(initial.result.pcm16le));
repeated.pcm16le.fill(0);
repeated.sourceReport.requestId = "changed";
assert.ok((await reuse(44100, false)).pcm16le.equals(initial.result.pcm16le));
assert.equal(ids.length-beginCount, 1);
for (const rate of [24000, 48000, 96000, 44100]) {
  const cached = await reuse(rate, true);
  const fresh = await createPreviewRunner(python).start(source, cast, rate).done;
  assert.ok(cached.pcm16le.equals(fresh.result.pcm16le));
}
const skippedReplay = reusable.start(source, cast, 96000);
assert.equal(skippedReplay.cancel(), true);
await skipped([skippedReplay]);
await assert.rejects(reusable.start(Buffer.from("{}"), cast, 44100).done);
await reuse(44100, false);

const swapped = await reusable.start(source, {lower:"bright", lead:"warm"}, 44100).done;
assert.ok(swapped.launched);
const recast = await reusable.start(source, {lower:"warm", lead:"warm"}, 44100).done;
assert.ok(recast.launched && !recast.result.pcm16le.equals(swapped.result.pcm16le));
const edited = await reusable.start(edit, {lower:"warm", lead:"warm"}, 44100).done;
assert.ok(edited.launched && !edited.result.pcm16le.equals(recast.result.pcm16le));
assert.equal(live, 0);
console.log("PASS 7 replay hits without Python, four rate changes, cancellation, failure, order, singer and edit");
