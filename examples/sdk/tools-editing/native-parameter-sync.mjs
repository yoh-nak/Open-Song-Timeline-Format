import assert from "node:assert/strict";
import { mkdir, readFile, writeFile } from "node:fs/promises";
import { join } from "node:path";
import { ByteSequence, ProjectSyncClient, ProjectSyncHost, inspectEditionOstfp } from "../../../sdk/typescript/dist/index.js";

const fixture = JSON.parse(await readFile(process.argv[2], "utf8"));
const limits = { maxArchiveBytes: 1_000_000, maxMembers: 16, maxExpandedBytes: 1_000_000 };
const bytes = value => ByteSequence.capture(new TextEncoder().encode(JSON.stringify(value)), 4096);
const decode = snapshot => JSON.parse(new TextDecoder().decode(snapshot.view.copyBytes()));
const stale = error => error.diagnostic?.code === "SDK.STALE_ARTIFACT";

async function views(path) {
  const project = await inspectEditionOstfp(await readFile(path), limits);
  const score = JSON.parse(new TextDecoder().decode(project.score.original.copyBytes()));
  if (fixture.savedAutomation) {
    const { atTick, laneIds } = fixture.savedAutomation;
    const rows = project.inspectProductionAutomation(atTick);
    const points = laneIds.map(laneId => {
      const row = rows.find(entry => entry.laneId === laneId);
      assert.ok(row && row.targetKind === "device" && row.source === "point");
      return { laneId, atTick, normalizedValue: row.value };
    });
    return new Map([["all", bytes({ points })], ["vst3", bytes({ points: points.slice(0, 1) })],
      ["score", bytes({ title: score.song.title })]]);
  }
  const devices = [];
  for (const format of ["vst3", "clap"]) {
    const [slot] = project.inspectProductionDeviceChain(format);
    assert.equal(slot.state.status, "bound");
    assert.equal(slot.plugin.format, format);
    const { sha256 } = await slot.stateBytes.identify();
    const gainPercent = fixture.observed[`${format}:${slot.plugin.pluginId}:${sha256}`];
    assert.equal(typeof gainPercent, "number");
    devices.push({ format, gainPercent });
  }
  return new Map([["all", bytes({ devices })], ["vst3", bytes({ devices: devices.slice(0, 1) })],
    ["score", bytes({ title: score.song.title })]]);
}

const host = new ProjectSyncHost("native-state-project", await views(fixture.stages[0].path));
let editor = new ProjectSyncClient(host.subscribe("all"));
const watcher = new ProjectSyncClient(host.subscribe("vst3"));
let retired;
const selection = "clap";
const trace = [];
for (const { name, revision, path } of fixture.stages) {
  if (revision !== host.projectRevision) {
    assert.equal(revision, host.projectRevision + 1);
    assert.equal(host.publishCommitted(host.projectRevision, await views(path)), revision);
  }
  const refreshed = [];
  for (const [label, client] of [["editor", editor], ["watcher", watcher]]) {
    const prior = client.snapshot;
    const notice = host.notice(prior.subscriptionId, prior.projectRevision);
    if (!notice) continue;
    assert.deepEqual(Object.keys(notice).sort(), ["projectRevision", "subscriptionId"]);
    assert.ok(client.notify(notice));
    assert.equal(client.snapshot, undefined);
    assert.equal(client.accept(prior), false);
    if (label === "editor" && retired) assert.equal(client.accept(retired), false);
    const request = client.readRequest();
    assert.ok(client.accept(host.read(request.subscriptionId, request.projectRevision)));
    assert.equal(client.notify(notice), false);
    refreshed.push(label);
  }
  let retiringEditor;
  if (name === (fixture.narrowAt ?? "external-clap")) {
    const former = editor.snapshot;
    retiringEditor = decode(former);
    retired = former;
    const replacement = host.replaceSubscription(former.subscriptionId, "score");
    editor.disconnect();
    assert.equal(editor.snapshot, undefined);
    assert.equal(editor.accept(former), false);
    editor = new ProjectSyncClient(replacement);
    assert.equal(editor.accept(former), false);
    assert.equal(editor.notify({ subscriptionId: former.subscriptionId, projectRevision: revision }), false);
    assert.throws(() => host.notice(former.subscriptionId, revision), stale);
    assert.throws(() => host.read(former.subscriptionId, revision), stale);
  }
  trace.push({ stage: name, revision, selection, refreshed, editor: decode(editor.snapshot),
    watcher: decode(watcher.snapshot), ...(retiringEditor ? { retiringEditor } : {}) });
}
assert.deepEqual(trace, fixture.expected);
const output = process.argv[3];
if (output) {
  await mkdir(output);
  for (const [index, step] of trace.entries()) {
    const prefix = join(output, `stage-${index}`);
    await writeFile(`${prefix}-revision.txt`, String(step.revision));
    for (const [field, name] of [["editor", "editor"], ["watcher", "watcher"], ["retiringEditor", "retiring-editor"]]) {
      if (field in step) await writeFile(`${prefix}-${name}.json`, JSON.stringify(step[field]));
    }
  }
}
process.stdout.write(JSON.stringify(trace));
