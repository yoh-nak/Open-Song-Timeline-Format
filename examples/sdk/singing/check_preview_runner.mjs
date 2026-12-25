import assert from "node:assert/strict";
import {readFileSync, readdirSync} from "node:fs";
import {join} from "node:path";
import {tmpdir} from "node:os";
import {createPreviewRunner} from "./preview_runner.mjs";

const [python, root] = process.argv.slice(2);
assert.equal(tmpdir(), root);
const source = readFileSync(join(root, "source.ostf"));
const edit = readFileSync(join(root, "edited.ostf"));
const cast = {lead:"warm", lower:"bright"};
const other = {lead:"warm", lower:"warm"};
const runner = createPreviewRunner(python);

async function accepted(job) {
  const {cancelled, result, code} = await job.done;
  assert.ok(!cancelled && code === 0 && result.requestId === job.requestId);
  assert.equal(job.cancel(), false);
  assert.equal(result.sourceReport.requestId, job.requestId);
  assert.equal(result.sourceReport.pcm16leSha256, result.sourcePcm16leSha256);
  assert.equal(result.sourceReport.rate, 24000);
  assert.equal(result.rate, 44100);
  return result;
}

async function stopped(job) {
  const {cancelled, code, signal, result} = await job.done;
  assert.ok(cancelled && (signal === "SIGTERM" || (Number.isInteger(code) && code !== 0)));
  assert.equal(result, null);
  assert.equal(job.cancel(), false);
  console.log("closed after voice", code, signal);
}

const base = await accepted(runner.start(source, cast, 44100));
assert.equal(base.sourceReport.timedIpa[0].startFrame, 10512);
const abort = runner.start(edit, other, 44100);
assert.ok(await abort.firstVoice);
assert.ok(abort.cancel());
assert.equal(abort.cancel(), false);
await stopped(abort);

const replay = await accepted(runner.start(source, cast, 44100));
assert.deepEqual(replay.windows, []);
assert.ok(base.pcm16le.equals(replay.pcm16le));

const superseded = runner.start(source, other, 48000);
assert.ok(await superseded.firstVoice);
assert.throws(() => runner.start(source, cast, 32000));
const next = runner.start(edit, cast, 44100);
assert.equal(superseded.cancel(), false);
const [, updated] = await Promise.all([stopped(superseded), accepted(next)]);
assert.ok(!updated.reset && updated.windows.length && !updated.pcm16le.equals(base.pcm16le));
assert.equal(updated.sourceReport.timedIpa[0].startFrame, 10875);
assert.deepEqual(updated.sourceReport.singers, cast);
const full = await accepted(createPreviewRunner(python).start(edit, cast, 44100));
assert.ok(full.reset && full.pcm16le.equals(updated.pcm16le));

const bad = runner.start(Buffer.from("{}"), cast, 44100);
await assert.rejects(bad.done);
assert.equal(await bad.firstVoice, false);
const restored = await accepted(runner.start(source, cast, 44100));
assert.ok(restored.pcm16le.equals(base.pcm16le));
await assert.rejects(createPreviewRunner(join(root,"missing-python")).start(edit, cast, 44100).done,
                     error => error.code === "ENOENT");
assert.deepEqual(readdirSync(root).filter(name => name.startsWith("ostf-preview-")), []);
console.log("PASS manual stop, replacement, exact replay, recovery and cleanup");
