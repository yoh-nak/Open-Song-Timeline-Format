// Run on a control thread. Send one request at a time to a long-lived worker.
import { spawn } from "node:child_process";
import { createInterface } from "node:readline";
import { fileURLToPath } from "node:url";
import assert from "node:assert/strict";

const [, , python, project, evidence = "notes"] = process.argv;
const args = [fileURLToPath(new URL("./worker.py", import.meta.url))];
if (project) args.push("--project", project);
const child = spawn(python, args, { stdio: ["pipe", "pipe", "inherit"] });
const lines = createInterface({ input: child.stdout })[Symbol.asyncIterator]();
async function call(op, options = {}) {
  child.stdin.write(JSON.stringify({ version: "ostf.theory/1", op, ...options }) + "\n");
  const { value, done } = await lines.next();
  if (done) throw Error("Theory worker stopped");
  const { result, error } = JSON.parse(value);
  if (error) throw Error(error.code + " " + error.message);
  return result;
}
try {
  const caps = await call("capabilities");
  assert.equal(caps.projectBound, Boolean(project));
  const chord = await call("midi", { values: [64, 67, 72], limit: 1 });
  assert.equal(chord.chords[0].label, "C/E");
  console.log(chord.chords[0].label, chord.scales[0].label);
  if (project) {
    const result = await call("project", { evidence, windowTicks: 3840, limit: 3 });
    for (const w of result.windows)
      console.log(w.startTick, w.endTick, w.chords[0]?.label ?? "—", w.scales[0]?.label ?? "—");
    console.log(result.scales.map(s => [s.label, s.coverage]));
  }
} finally {
  child.stdin.end();
}
