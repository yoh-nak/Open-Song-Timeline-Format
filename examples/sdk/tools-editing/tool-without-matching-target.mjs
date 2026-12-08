import assert from "node:assert/strict";

assert.deepEqual(process.argv.slice(2), ["describe"], "Do not request an edit without an agreed target.");
console.log(JSON.stringify({
  revisions: [1],
  operations: [
    { operation: "edit-note-velocity", target: "harmony-range", requiredHostFeatures: ["edit-transaction"] },
  ],
}));
