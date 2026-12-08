import assert from "node:assert/strict";

assert.deepEqual(process.argv.slice(2), ["describe"], "Do not request an edit after the Tool expands its offer.");
console.log(JSON.stringify({
  revisions: [1],
  operations: [
    { operation: "edit-note-velocity", target: "note-selection", requiredHostFeatures: ["edit-transaction"] },
    { operation: "edit-scale", target: "harmony-range", requiredHostFeatures: ["edit-transaction"] },
  ],
}));
