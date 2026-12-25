// Exercise the actual Python CLI. Force delivery order without timing assumptions.
import assert from "node:assert/strict";
import {execFile} from "node:child_process";
import {readFileSync} from "node:fs";
import {join} from "node:path";
import {fileURLToPath} from "node:url";
import {promisify} from "node:util";
import {createPreviewHost} from "./preview_host.mjs";
import {openPreview} from "./preview_window.mjs";

const [python, root] = process.argv.slice(2);
const cli = fileURLToPath(new URL("refresh.py", import.meta.url));
const host = createPreviewHost();
const cast = {lead:"warm", lower:"bright"};
const alternate = {lead:"warm", lower:"warm"};
const score = join(root, "source.ostf");
const edit = join(root, "edited.ostf");
const run = promisify(execFile);
const issue = (file, voices, rate) => host.begin(readFileSync(file), voices, rate);

async function render(id, file, voices) {
  const folder = join(root, id);
  await run(python, ["-B", "-X", "utf8", cli, folder, file, "--tracks", "lead", "lower",
    "--singer", voices.lead, "--track-singer", "lower", voices.lower,
    "--timed-ipa", "--request-id", id], {windowsHide:true});
  const report = JSON.parse(readFileSync(join(folder, "000.json"), "utf8"));
  assert.equal(report.requestId, id);
  return {path:join(folder, "000.wav"), report};
}

function accept(take, rate) {
  const result = host.accept(take.path, take.report);
  assert.equal(result.requestId, take.report.requestId);
  assert.equal(result.rate, rate);
  const read = openPreview(take.path, take.report, rate, result.frames);
  assert.ok(read(0, result.frames).equals(result.pcm16le));
  return result;
}

const first = issue(score, cast, 24000);
const mutable = {...alternate};
const second = issue(score, mutable, 44100);
mutable.lower = "bright";
assert.equal(host.cancel(first), false);
const [old, current] = await Promise.all([render(first, score, cast), render(second, score, alternate)]);
assert.notEqual(old.report.pcm16leSha256, current.report.pcm16leSha256);
assert.equal(host.accept("missing.wav", old.report), null);
assert.equal(accept(current, 44100).reset, true);
assert.equal(host.accept(old.path, old.report), null);
assert.equal(host.accept(current.path, current.report), null);

// A newer edit is in flight. Failure must not revive a superseded job.
const third = issue(score, alternate, 44100);
const fourth = issue(edit, cast, 44100);
const [skipped, latest] = await Promise.all([render(third, score, alternate), render(fourth, edit, cast)]);
assert.throws(() => host.accept(current.path, {...current.report, requestId:fourth}), /score mismatch/);
assert.throws(() => host.accept(latest.path, {...latest.report, singers:alternate}), /singer mismatch/);
assert.throws(() => host.accept(current.path, latest.report), /does not match/);
assert.equal(host.accept(skipped.path, skipped.report), null);
assert.equal(createPreviewHost().accept(latest.path, latest.report), null);
assert.throws(() => issue(edit, cast, 32000));
const changed = accept(latest, 44100);
assert.ok(!changed.reset && changed.windows.length > 0);
assert.ok(changed.windows.every(w => w.frameCount < changed.frames));

// A cancelled same-score request and a replay cannot replace the accepted mix.
const cancelled = issue(edit, cast, 96000);
assert.equal(host.cancel(cancelled), true);
assert.equal(host.cancel(cancelled), false);
assert.equal(host.accept(latest.path, {...latest.report, requestId:cancelled}), null);
const again = issue(edit, cast, 44100);
assert.equal(host.accept(latest.path, latest.report), null);
const repeated = await render(again, edit, cast);
assert.deepEqual(accept(repeated, 44100).windows, []);

const invalid = join(root, "invalid");
for (const args of [[score], [score, edit, "--timed-ipa"]]) {
  await assert.rejects(run(python, ["-B", cli, invalid, ...args, "--request-id", first],
    {windowsHide:true}), /requires one score and --timed-ipa/);
}
console.log("PASS 5 CLI reports, 3 full PCM comparisons, stale/duplicate/cancel, binding failures and retry");

// Use the verified formant-bank identity with a stand-in PCM fixture to
// exercise host bindings only. This does not render a formant bank or model.
const bank = JSON.parse(readFileSync(join(root, "bindings.json"), "utf8"));
const resources = {
  renderProfile:{format:"offline-render-profile/1", engineId:"test/1",
                 settingsId:"default/1", engineSha256:"a".repeat(64)},
  singerBindings:{lead:bank.original, lower:bank.original}
};
const voices = {lead:bank.original.singer.id, lower:bank.original.singer.id};
const pinned = createPreviewHost({reuse:true});
const bind = expected => pinned.begin(readFileSync(score), voices, 44100, expected);
const id = bind(resources);
const fixture = {...old.report, ...resources, singers:voices, requestId:id};
assert.throws(() => pinned.accept(old.path, {...fixture, singerBindings:undefined}), /binding mismatch/);
const baseline = pinned.accept(old.path, fixture);
const altered = [
  r => r.renderProfile.engineId = "test/2",
  r => r.renderProfile.settingsId = "default/2",
  r => r.renderProfile.engineSha256 = "b".repeat(64),
  r => r.singerBindings.lower = bank.version,
  r => r.singerBindings.lower = {...bank.original, voicebank:{...bank.original.voicebank, version:"2"}},
  r => r.singerBindings.lower = bank.repacked,
  r => r.singerBindings.lower = {...bank.original, singer:{...bank.original.singer, version:"2"}},
  r => r.singerBindings.lower = {...bank.original, model:{id:"model",version:"1",sha256:"c".repeat(64)}}
];
for (const change of altered) {
  const next = structuredClone(resources);
  change(next);
  const requestId = bind(next);
  assert.equal(pinned.replay(requestId), null);
  assert.throws(() => pinned.accept("missing.wav", {...fixture, requestId}), /profile mismatch|binding mismatch/);
}
const malformed = structuredClone(resources);
malformed.singerBindings.lower.voicebank.sha256 = "invalid";
assert.throws(() => bind(malformed), /invalid resource/);
const snapshot = structuredClone(resources);
const repeat = bind(snapshot);
snapshot.renderProfile.engineId = "other";
const reused = pinned.replay(repeat);
assert.ok(reused.pcm16le.equals(baseline.pcm16le));
assert.equal(pinned.replay(repeat), null);
console.log("PASS 8 resource changes, incomplete and invalid bindings, immutable selection and recovery");
