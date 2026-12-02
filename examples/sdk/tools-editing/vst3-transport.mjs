import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";

const [loader, module, request] = process.argv.slice(2);
const args = request ? [module, "--proposal-request", request, "--allow-proposal-decline"] : [module];
const lines = execFileSync(loader, args, { encoding: "utf8", maxBuffer: 512000, timeout: 10000 }).split(/\r?\n/u);
const descriptor = lines.filter(line => line.startsWith("OSTF Tools descriptor: "));
assert.equal(descriptor.length, 1, "Expected exactly one OSTF Tools component in the test module.");
if (request) {
  const proposals = lines.filter(line => line.startsWith("OSTF Tools shared proposal: "));
  const declines = lines.filter(line => line === "OSTF Tools shared proposal declined");
  assert.equal(proposals.length + declines.length, 1);
  if (proposals.length) process.stdout.write(proposals[0].slice("OSTF Tools shared proposal: ".length));
} else {
  process.stdout.write(descriptor[0].slice("OSTF Tools descriptor: ".length));
}
