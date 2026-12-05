import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { ByteSequence, ProjectSyncClient, ProjectSyncHost, inspectEditionOstfp } from "../../../sdk/typescript/dist/index.js";
import { readStoredDeviceGains } from "./native-parameter-views.mjs";

const { steps, observed } = JSON.parse(await readFile(process.argv[2], "utf8"));
const limits = { maxArchiveBytes: 1_000_000, maxMembers: 16, maxExpandedBytes: 1_000_000 };
const trace = [];
let host;
let watcher;
let instanceId;
let storageBase;
let previousCheckpoint;

for (const step of steps) {
  const project = await inspectEditionOstfp(await readFile(step.path), limits);
  const identity = await project.original.identify();
  assert.match(step.storageRevision, /^[1-9]\d*$/);
  const storageRevision = BigInt(step.storageRevision);
  if (previousCheckpoint) {
    assert.ok(storageRevision >= previousCheckpoint.revision);
    if (storageRevision === previousCheckpoint.revision) assert.deepEqual(identity, previousCheckpoint.identity);
  }
  const devices = await readStoredDeviceGains(project, observed);
  const view = ByteSequence.capture(Buffer.from(JSON.stringify({ devices })), 4096);
  const views = new Map([["all", view]]);
  let notified = false;
  if (step.event === "open") {
    const retired = watcher?.snapshot;
    host?.close();
    watcher?.disconnect();
    instanceId = step.instanceId;
    storageBase = storageRevision;
    host = new ProjectSyncHost(instanceId, views);
    host.subscribe("all");
    watcher = new ProjectSyncClient(host.subscribe("all"));
    if (retired) {
      assert.equal(storageRevision, previousCheckpoint.revision);
      assert.notEqual(watcher.snapshot.subscriptionId, retired.subscriptionId);
      assert.equal(watcher.accept(retired), false);
      assert.throws(() => host.read(retired.subscriptionId, retired.projectRevision),
        error => error.diagnostic?.code === "SDK.STALE_ARTIFACT");
    }
  } else {
    assert.equal(step.instanceId, instanceId);
    if (step.event === "publish") {
      assert.equal(storageRevision, storageBase + BigInt(host.projectRevision));
      assert.equal(host.publishCommitted(host.projectRevision, views), host.projectRevision);
    } else {
      assert.equal(step.event, "unchanged");
    }
    const prior = watcher.snapshot;
    const notice = host.notice(prior.subscriptionId, prior.projectRevision);
    if (notice) {
      assert.deepEqual(notice, { subscriptionId: prior.subscriptionId, projectRevision: host.projectRevision });
      assert.ok(watcher.notify(notice));
      assert.equal(watcher.snapshot, undefined);
      assert.equal(watcher.accept(prior), false);
      const request = watcher.readRequest();
      assert.ok(watcher.accept(host.read(request.subscriptionId, request.projectRevision)));
      assert.equal(watcher.notify(notice), false);
      notified = true;
    }
  }
  const viewJson = Buffer.from(watcher.snapshot.view.copyBytes()).toString("utf8");
  trace.push({
    stage: step.stage,
    instanceId,
    storageRevision: step.storageRevision,
    identity,
    viewRevision: watcher.snapshot.projectRevision,
    notified,
    view: JSON.parse(viewJson),
    viewJson,
  });
  previousCheckpoint = { revision: storageRevision, identity };
}
process.stdout.write(JSON.stringify(trace));
