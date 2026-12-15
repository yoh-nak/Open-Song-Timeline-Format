// SPDX-License-Identifier: MIT
import { readFileSync } from "node:fs";
import { isDeepStrictEqual } from "node:util";

import { parseFrozenBoundaryJson, selectFrozenSource } from "./frozen-restore-boundary.mjs";

try {
  const [path] = process.argv.slice(2);
  if (!path || process.argv.length !== 3) throw new Error("Usage: node replay-frozen-boundary.mjs VERIFIED_RESULT.json");
  const report = parseFrozenBoundaryJson(readFileSync(path, "utf8"));
  const capture = report.dawSeek ?? report;
  const seek = capture.scope === "daw-owned-frozen-source-generation-after-forward-seek";
  if (!seek && capture.scope !== "daw-owned-live-restore-at-boundary") {
    throw new Error("Expected a verified forward-seek or stamped boundary capture.");
  }
  const names = seek ? ["seek-stale", "seek-current"] : ["first", "reopen", "late", "withheld", "stale", "foreign"];
  const phases = {};
  for (const name of names) {
    const observation = capture.phases[name][seek ? "seek" : "transition"];
    const { binding, retainedReceipt, preparedReceipt, previousReceipt, decision } = observation;
    const observed = selectFrozenSource(binding, retainedReceipt, preparedReceipt);
    if (!isDeepStrictEqual(observed, decision)) throw new Error(name + " differs from the recorded reference decision.");
    phases[name] = { observed };
    if (seek) {
      const previous = selectFrozenSource(binding, retainedReceipt, previousReceipt);
      if (previous.selectedSource !== "retained" || previous.diagnostics[0]?.code !== "wrong-transport-generation") {
        throw new Error(name + " admitted a readiness receipt from before the measured seek.");
      }
      phases[name].previous = previous;
    }
  }
  console.log(JSON.stringify({ status: "verified", sourceSuiteSha256: capture.sourceSuiteSha256, phases }, null, 2));
} catch (error) {
  console.error("Could not replay frozen boundary decisions: " + error.message);
  process.exitCode = 1;
}
