import { readCatalogReply } from "./catalog-reply.mjs";
import assert from "node:assert/strict";
import { once } from "node:events";
import { createInterface } from "node:readline";
import {
  encodeDraftToolProposalRequest, parseDraftToolDescription,
} from "../../../sdk/typescript/dist/index.js";

const MAX_DESCRIPTOR_BYTES = 128 * 1024;
const operation = "set-typed-plugin-parameter";
const target = "plugin-parameter";
const input = createInterface({ input: process.stdin, crlfDelay: Infinity });
const replies = input[Symbol.asyncIterator]();

async function exchange(method, arguments_ = {}) {
  const frame = `${JSON.stringify({ method, ...arguments_ })}\n`;
  assert.ok(Buffer.byteLength(frame) <= maxFrameBytes);
  if (!process.stdout.write(frame)) await once(process.stdout, "drain");
  const reply = await replies.next();
  assert.equal(reply.done, false, "Host closed before replying");
  assert.ok(Buffer.byteLength(reply.value) < maxFrameBytes);
  return JSON.parse(reply.value);
}

async function catalogFor(expected) {
  const { instanceId } = expected;
  const { catalog } = await exchange("read-catalog", { instanceId });
  return readCatalogReply(Buffer.from(JSON.stringify(catalog)), expected);
}

function makeProposal(capability, catalog, parameter, after) {
  const { projectId, instanceId, projectRevision, catalogRevision } = catalog;
  const payload = {
    projectId, instanceId, projectRevision, catalogRevision,
    parameterId: parameter.id, before: parameter.value, after, unit: parameter.unit,
  };
  return Buffer.from(encodeDraftToolProposalRequest(
    capability, capability, target, new Set(), operation, Buffer.from(JSON.stringify(payload)),
  )).toString("utf8");
}

let maxFrameBytes = MAX_DESCRIPTOR_BYTES;
try {
  const descriptor = await exchange("describe");
  assert.equal(descriptor.protocol, "ostf-tools-parameter-pipe");
  assert.equal(descriptor.revision, 1);
  assert.ok(Number.isSafeInteger(descriptor.maxFrameBytes) && descriptor.maxFrameBytes > 0
    && descriptor.maxFrameBytes <= MAX_DESCRIPTOR_BYTES);
  maxFrameBytes = descriptor.maxFrameBytes;
  const apply = descriptor.methods.find(({ name }) => name === "apply-change");
  assert.equal(apply.hostConfirmation, true);
  assert.deepEqual(apply.inputSchema.required, ["method", "instanceId", "proposal", "requestId"]);
  assert.equal(apply.inputSchema.additionalProperties, false);
  const capability = parseDraftToolDescription(Buffer.from(JSON.stringify(descriptor.proposalCapabilities)));
  const { instances } = await exchange("list-instances");
  assert.deepEqual(instances.map(({ instanceId, plugin }) => [instanceId, plugin.format]), [
    ["vocal", "vst3"], ["bass", "clap"],
  ]);
  for (const { instanceId, plugin } of instances) {
    const catalog = await catalogFor({ instanceId, plugin });
    const gain = catalog.parameters.filter((parameter) => parameter.type === "number"
      && parameter.semantic?.id === "gain.linearMultiplier" && parameter.unit === "percent"
      && parameter.access.read && parameter.access.write);
    assert.equal(gain.length, 1);
    const [parameter] = gain;
    const requestId = "gain";
    const request = { instanceId, requestId, proposal: makeProposal(capability, catalog, parameter, 25) };
    const receiptRequest = { instanceId, requestId };
    assert.deepEqual(await exchange("read-change-receipt", receiptRequest), { status: "not-found" });
    assert.deepEqual(await exchange("preview-change", { instanceId, proposal: request.proposal }), { status: "checked" });
    assert.deepEqual(await exchange("apply-change", { ...request, confirmed: true }), { status: "invalid-request" });
    assert.deepEqual(await exchange("apply-change", request), { status: "confirmation-declined" });
    assert.deepEqual(await exchange("read-change-receipt", receiptRequest), { status: "not-found" });
    const receipt = { status: "applied", revision: catalog.projectRevision + 1, value: 25 };
    assert.deepEqual(await exchange("apply-change", request), receipt);
    assert.deepEqual(await exchange("read-change-receipt", receiptRequest), receipt);
    assert.deepEqual(await exchange("apply-change", request), receipt);
    assert.deepEqual(await exchange("apply-change", { ...request, proposal: makeProposal(capability, catalog, parameter, 50) }), {
      status: "request-id-conflict",
    });
    const changed = await catalogFor({ instanceId, plugin, projectId: catalog.projectId, projectRevision: receipt.revision });
    assert.equal(changed.parameters.find(({ id }) => id === parameter.id).value, 25);
    const undo = { instanceId, requestId: "undo-gain", projectRevision: receipt.revision };
    const undone = { status: "applied", revision: receipt.revision + 1, value: parameter.value };
    assert.deepEqual(await exchange("undo-change", undo), undone);
    assert.deepEqual(await exchange("read-change-receipt", { instanceId, requestId: undo.requestId }), undone);
    assert.deepEqual(await exchange("undo-change", undo), undone);
    assert.deepEqual(await exchange("read-change-receipt", receiptRequest), receipt);
  }
} finally {
  input.close();
  process.stdin.pause();
}
