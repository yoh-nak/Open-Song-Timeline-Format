import assert from "node:assert/strict";

assert.deepEqual(process.argv.slice(2), ["describe"], "Do not request an edit without a shared revision.");
console.log(JSON.stringify({
  revisions: [2],
  operations: [
    { operation: "edit-note-velocity", target: "note-selection", requiredHostFeatures: ["edit-transaction"] },
  ],
}));
