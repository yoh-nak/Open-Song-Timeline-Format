// SPDX-License-Identifier: MIT
// Consumer of the public npm entry points only. Compile with --strict.
import { negotiateDraftTool as root } from "ostf-sdk-development";
import { negotiateDraftTool, type ToolCapabilities, type ToolOperation } from "ostf-sdk-development/tools";

type Agreement = Readonly<{ revision: number; operations: readonly string[] }> | null;
type Contract = (host: ToolCapabilities, tool: ToolCapabilities, target: string,
                 features: ReadonlySet<string>) => Agreement;
const negotiate: Contract = negotiateDraftTool;
const checkRoot: typeof root = negotiate;
if (checkRoot !== root) throw Error("different entry points");

const target = "track-range";
const row = (operation: string, requiredHostFeatures: readonly string[] = []): ToolOperation =>
  ({ operation, target, requiredHostFeatures });
const listen = row("listen", ["start", "stop", "track-output"]);
const edit = row("add-take", ["apply", "undo"]);
const supported = [row("listen"), row("add-take"), { ...row("foreign"), target: "clip" }];
const offered = [row("foreign"), edit, listen, edit, row("unknown")];
const features = ["start", "stop", "track-output", "apply", "undo"];
let cases = 0;
for (let hostMask = 0; hostMask < 8; hostMask++) {
  for (let toolMask = 0; toolMask < 8; toolMask++) {
    for (let mask = 0; mask < 32; mask++) {
      const host = { revisions: [1, 3, 2].filter(n => hostMask & (1 << (n - 1))), operations: supported };
      const tool = { revisions: [3, 2, 1, 2].filter(n => toolMask & (1 << (n - 1))), operations: offered };
      const shared = hostMask & toolMask;
      const revision = shared & 4 ? 3 : shared & 2 ? 2 : shared & 1 ? 1 : 0;
      const operations = [];
      if ((mask & 24) === 24) operations.push("add-take");
      if ((mask & 7) === 7) operations.push("listen");
      const expected = revision && operations.length ? { revision, operations } : null;
      const available = new Set(features.filter((_, i) => mask & (1 << i)));
      const actual = negotiate(host, tool, target, available);
      if (actual?.revision !== expected?.revision ||
          JSON.stringify(actual?.operations) !== JSON.stringify(expected?.operations) ||
          (!expected && actual !== null) ||
          (actual && (!Object.isFrozen(actual) || !Object.isFrozen(actual.operations)))) {
        throw Error(JSON.stringify({ hostMask, toolMask, mask, actual, expected }));
      }
      cases++;
    }
  }
}
console.log(cases, "negotiation combinations passed");
