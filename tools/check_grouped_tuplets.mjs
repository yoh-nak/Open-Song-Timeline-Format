// node tools/check_grouped_tuplets.mjs sdk/typescript PYTHON sdk/python/src
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { createHash } from "node:crypto";
import { resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const [root, python, site] = process.argv.slice(2);
const sdk = await import(pathToFileURL(resolve(root, "dist/core-entry.js")).href);
function* groupings(n) {
  if (n === 0) yield [];
  for (const width of [2, 3]) {
    if (width <= n) for (const tail of groupings(n - width)) yield [width, ...tail];
  }
}
const rows = [], hashes = [];
let rejected = 0;
for (const n of [5, 6, 7, 9, 12]) {
  for (const groups of groupings(n)) {
    let start = 0;
    for (const width of groups) {
      for (const count of [3, 5]) {
        const note = {id:"held", startTick:start, endTickExclusive:start+480, pitch:60};
        const build = () => sdk.stageNotationMelody(1, [note], undefined, false, undefined, false,
          [["melody",start,count]], [[0,n,8,groups]]).copyBytes();
        rows.push([groups,start,count,width]);
        if (width === 3) {
          hashes.push(null);
          assert.throws(build, e => e.diagnostic.code === "SDK.INVALID_ARGUMENT");
          rejected++;
          continue;
        }
        const source = build();
        const cut = sdk.stageNotationSplits(source, [["held",480/count]]).copyBytes();
        assert.deepEqual(sdk.stageNotationSplits(cut, []).copyBytes(), source);
        const notes = JSON.parse(Buffer.from(cut)).notation.events.filter(e => e.kind === "note");
        assert.deepEqual(notes.map(e => 480*e.offsetQuarter.numerator/e.offsetQuarter.denominator),
          Array.from({length:count}, (_, i) => start+i*480/count));
        hashes.push([source,cut].map(data => createHash("sha256").update(data).digest("hex")));
      }
      start += 240*width;
    }
  }
}
const helper = fileURLToPath(new URL("./check_grouped_tuplets.py", import.meta.url));
const result = spawnSync(python, ["-ISB",helper,site], {input:JSON.stringify(rows),encoding:"utf8"});
assert.equal(result.status, 0, result.stderr);
assert.deepEqual(JSON.parse(result.stdout), hashes);
assert.equal(rows.length-rejected, 118);
assert.equal(rejected, 76);
console.log("PASS", rows.length-rejected, "grouped subdivisions, identical source and cut hashes, exact rejoin,",
  rejected, "three-eighth group rejections in both SDKs");
