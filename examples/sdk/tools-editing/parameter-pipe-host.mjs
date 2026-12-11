// Independently implement the immediate gain fixture using the JavaScript SDK.
import assert from "node:assert/strict";
import { closeSync, existsSync, openSync, readFileSync, renameSync, unlinkSync, writeFileSync } from "node:fs";
import { createInterface } from "node:readline";
import { parseArgs } from "node:util";
import { sdkModule } from "./reference-sdk.mjs";

const {
  checkDraftToolParameterProposal, parseDraftToolParameterCatalog, parseDraftToolProposalRequest, SdkError,
} = await import(sdkModule("index.js"));

const maxFrameBytes = 128 * 1024;
const { values: options } = parseArgs({ options: {
  checkpoint: { type: "string" }, reopen: { type: "boolean" }, "alternate-identity": { type: "boolean" },
  "lead-instance": { type: "string" }, "backing-instance": { type: "string" }, "omit-gain-semantic": { type: "boolean" },
  "include-unreadable-parameter": { type: "boolean" },
  "read-only-backing": { type: "boolean" },
} });
assert(!options.reopen || options.checkpoint, "--reopen requires --checkpoint");
assert(!options["alternate-identity"] || options.checkpoint, "--alternate-identity requires --checkpoint");
const alternate = options["alternate-identity"];
const projectId = alternate ? "other-gain-project" : "javascript-gain-project";
const catalogRevision = alternate && options.reopen ? 2 : 1;
const plugin = { format: "fixture", pluginId: "org.ostf.example.linear-gain" };
const leadInstance = options["lead-instance"] ?? "lead";
const backingInstance = options["backing-instance"] ?? "backing";
assert(leadInstance.trim() && backingInstance.trim() && leadInstance !== backingInstance, "invalid instance IDs");
const devices = new Map([
  [leadInstance, { role: "lead", id: alternate ? "level-a" : "output-gain", value: 75, signal: Float32Array.of(0.5, -0.25, 0.125, 0), writes: [] }],
  [backingInstance, { role: "backing", id: alternate ? "level-b" : "gain-control", value: 50, signal: Float32Array.of(-0.5, 0.125, 0, 0.25), writes: [] }],
]);
const fields = new Map([
  ["describe", []], ["list-instances", []], ["read-catalog", ["instanceId"]],
  ["preview-change", ["instanceId", "proposal"]], ["apply-change", ["instanceId", "proposal", "requestId"]],
  ["read-change-receipt", ["instanceId", "requestId"]], ["undo-change", ["instanceId"]],
]);
const replySchema = JSON.parse(readFileSync(new URL("./parameter-replies.schema.json", import.meta.url), "utf8"));
const outputSchemas = new Map([
  ["list-instances", replySchema.instances],
  ["read-catalog", replySchema.catalog], ["preview-change", replySchema.preview],
  ["apply-change", replySchema.commit], ["read-change-receipt", replySchema.commit], ["undo-change", replySchema.commit],
]);
const encoder = new TextEncoder();
let revision = alternate ? 12 : 1;
let undo;
const receipts = new Map([...devices.keys()].map(id => [id, new Map()]));

function openCheckpoint() {
  const file = options.checkpoint;
  if (!file) return;
  if (!options.reopen) {
    assert(!existsSync(file), "use an empty checkpoint path for a new fixture");
    return;
  }
  const saved = JSON.parse(readFileSync(file, "utf8"));
  assert.equal(saved.projectId, projectId);
  assert(Number.isSafeInteger(saved.revision) && saved.revision > 0);
  assert.equal(Object.keys(saved.gains).length, devices.size);
  for (const [key, device] of devices) {
    const value = saved.gains[key];
    assert(Number.isFinite(value) && value >= 0 && value <= 100);
    device.value = value;
  }
  revision = saved.revision;
}

function saveCheckpoint(instanceId, value, nextRevision) {
  const path = options.checkpoint;
  const temporary = `${path}.${process.pid}.tmp`;
  const gains = Object.fromEntries([...devices].map(([key, device]) => [key, key === instanceId ? value : device.value]));
  let staged = false;
  try {
    const handle = openSync(temporary, "wx");
    staged = true;
    try {
      writeFileSync(handle, JSON.stringify({ projectId, revision: nextRevision, gains }) + "\n");
    } finally {
      closeSync(handle);
    }
    renameSync(temporary, path);
    return true;
  } catch (error) {
    if (!error.code) throw error;
    if (staged) unlinkSync(temporary);
    return false;
  }
}

const undoReceiptFields = {
  requestId: { type: "string", minLength: 1 },
  projectRevision: { type: "integer", minimum: 1, maximum: Number.MAX_SAFE_INTEGER },
};

function describe() {
  return {
    protocol: "ostf-tools-parameter-pipe", revision: 1, maxFrameBytes,
    proposalCapabilities: { revisions: [1], operations: [
      { operation: "set-typed-plugin-parameter", target: "plugin-parameter", requiredHostFeatures: [] },
    ] },
    methods: [...fields].map(([name, required]) => ({
      name, hostConfirmation: name === "apply-change" || name === "undo-change",
      ...(outputSchemas.has(name) ? { outputSchema: outputSchemas.get(name) } : {}),
      inputSchema: {
        type: "object", additionalProperties: false, required: ["method", ...required],
        properties: {
          method: { const: name },
          ...Object.fromEntries(required.map(key => [key, { type: "string", minLength: 1 }])),
          ...(name === "undo-change" ? undoReceiptFields : {}),
        },
        ...(name === "undo-change" ? { dependentRequired: { requestId: ["projectRevision"], projectRevision: ["requestId"] } } : {}),
      },
    })),
  };
}

function catalog(instanceId) {
  const device = devices.get(instanceId);
  if (!device) return null;
  const parameters = [{
    id: device.id, name: "Output gain", type: "number", unit: "percent", minimum: 0, maximum: 100,
    ...(options["omit-gain-semantic"] ? {} : { semantic: { id: "gain.linearMultiplier", source: "host" } }),
    access: { read: true, write: !(options["read-only-backing"] && device.role === "backing"),
      automate: false, modulate: false }, value: device.value,
  }];
  if (options["include-unreadable-parameter"]) {
    parameters.push({
      id: "private-mode", name: "Private mode", type: "boolean",
      access: { read: false, write: false, automate: false, modulate: false },
    });
  }
  return {
    revision: 1, projectId, instanceId, projectRevision: revision, catalogRevision, plugin,
    parameters,
  };
}

function render(device) {
  return device.signal.map(sample => sample * (device.value / 100));
}

function reportAudio(phase) {
  const pcm = Object.fromEntries([...devices.values()].map(device => [device.role, [...render(device)]]));
  process.stderr.write(`OSTF_PCM ${JSON.stringify({ phase, revision, pcm })}\n`);
}

const originalAudio = new Map([...devices].map(([key, device]) => [key, render(device)]));
const quarterAudio = new Map([
  [leadInstance, Float32Array.of(0.125, -0.0625, 0.03125, 0)],
  [backingInstance, Float32Array.of(-0.125, 0.03125, 0, 0.0625)],
]);

function commit(instanceId, value, action) {
  // Approval is built into this disposable fixture. A DAW supplies its own reviewer.
  if (options.checkpoint && !saveCheckpoint(instanceId, value, revision + 1)) return { status: "checkpoint-failed" };
  const device = devices.get(instanceId);
  device.value = value;
  device.writes.push(value);
  revision++;
  if (options.checkpoint) reportAudio(action);
  else {
    for (const [key, participant] of devices) {
      const expected = action === "apply-change" && key === instanceId ? quarterAudio : originalAudio;
      assert.deepEqual(render(participant), expected.get(key));
    }
  }
  return { status: "applied", revision, value };
}

function dispatch(request) {
  const keys = fields.get(request?.method);
  if (!keys) return { status: "invalid-request" };
  const { method, instanceId, requestId, proposal, projectRevision } = request;
  const undoReceipt = method === "undo-change" && (Object.hasOwn(request, "requestId") || Object.hasOwn(request, "projectRevision"));
  const expectedCount = keys.length + (undoReceipt ? 3 : 1);
  if (Object.keys(request).length !== expectedCount || !keys.every(key => typeof request[key] === "string" && request[key]) ||
      (undoReceipt && (typeof requestId !== "string" || !requestId || !Number.isSafeInteger(projectRevision) || projectRevision <= 0))) {
    return { status: "invalid-request" };
  }
  if (method === "describe") return describe();
  if (method === "list-instances") return { instances: [...devices.keys()].map(id => ({ instanceId: id, plugin })) };
  const view = catalog(instanceId);
  if (method === "read-catalog") return { catalog: view };
  if (!view) return { status: "denied" };
  const deviceReceipts = receipts.get(instanceId);
  const prior = deviceReceipts.get(requestId);
  if (method === "read-change-receipt") return prior?.result ?? { status: "not-found" };
  const intent = JSON.stringify([method, proposal ?? projectRevision]);
  if (prior) return prior.intent === intent ? prior.result : { status: "request-id-conflict" };
  if (method === "undo-change") {
    if (undoReceipt && projectRevision !== revision) return { status: "stale" };
    if (undo?.instanceId !== instanceId) return { status: "no-undo" };
    const result = commit(instanceId, undo.before, method);
    if (result.status !== "applied") return result;
    if (undoReceipt) deviceReceipts.set(requestId, { intent, result });
    undo = undefined;
    return result;
  }
  const parsed = parseDraftToolProposalRequest(encoder.encode(proposal));
  const status = checkDraftToolParameterProposal(parseDraftToolParameterCatalog(encoder.encode(JSON.stringify(view))), parsed);
  if (method === "preview-change" || status !== "checked") return { status };
  const result = commit(instanceId, parsed.input.after, method);
  if (result.status !== "applied") return result;
  undo = { instanceId, before: parsed.input.before };
  deviceReceipts.set(requestId, { intent, result });
  return result;
}

openCheckpoint();
if (options.checkpoint) reportAudio("open");
for await (const line of createInterface({ input: process.stdin, crlfDelay: Infinity })) {
  if (Buffer.byteLength(line) + 1 > maxFrameBytes) {
    process.stdout.write('{"status":"invalid-frame"}\n');
    break;
  }
  let result;
  try {
    result = dispatch(JSON.parse(line));
  } catch (error) {
    if (error instanceof SyntaxError) result = { status: "invalid-request" };
    else if (error instanceof SdkError) result = { status: "sdk-error", code: error.diagnostic.code };
    else throw error;
  }
  process.stdout.write(`${JSON.stringify(result)}\n`);
}
if (!options.checkpoint) {
  assert.equal(revision, options["read-only-backing"] ? 3 : 5);
  assert.deepEqual(devices.get(leadInstance).writes, [25, 75]);
  assert.deepEqual(devices.get(backingInstance).writes, options["read-only-backing"] ? [] : [25, 50]);
  process.stderr.write("Independent JavaScript gain fixture matched both PCM streams and restored both baselines.\n");
}
