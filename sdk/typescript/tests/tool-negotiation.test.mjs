import assert from "node:assert/strict";
import test from "node:test";
import { draftVst3ToolDiscoveryId, negotiateDraftTool } from "../dist/index.js";

const velocity = { operation: "edit-note-velocity", target: "note-selection", requiredHostFeatures: ["edit-transaction"] };
const scale = { operation: "edit-scale", target: "harmony-range", requiredHostFeatures: ["edit-transaction"] };
const host = { revisions: [1, 2], operations: [velocity, scale] };
const mockComponent = descriptor => ({
  queryInterface: id => id === draftVst3ToolDiscoveryId ? descriptor : null,
});

test("independent mock host discovers tools by IID and filters operation scope and requirements", () => {
  const offer = { revisions: [1, 3], operations: [velocity, scale] };
  const discovered = mockComponent(offer).queryInterface(draftVst3ToolDiscoveryId);
  const features = new Set(["edit-transaction"]);
  assert.deepEqual(negotiateDraftTool(host, discovered, "note-selection", features),
    { revision: 1, operations: ["edit-note-velocity"] });
  assert.deepEqual(negotiateDraftTool(host, discovered, "harmony-range", features),
    { revision: 1, operations: ["edit-scale"] });
  assert.equal(negotiateDraftTool(host, discovered, "note-selection", new Set()), null);
  assert.equal(negotiateDraftTool(host, discovered, "track-event-stream", features), null);
  assert.equal(negotiateDraftTool(host, { ...discovered, revisions: [3] }, "note-selection", features), null);
  assert.equal(mockComponent(null).queryInterface(draftVst3ToolDiscoveryId), null);
});
