import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { createHash } from "node:crypto";
import { applyMixPatches } from "./receive_stem_patch.mjs";

const digest = data => createHash("sha256").update(data).digest("hex");
const input = JSON.parse(readFileSync(0,"utf8"));
const {before, after, hashes} = input;
const bytes = s => Buffer.from(s,"base64");
const stems = new Map(), patches = new Map();
for (const {header, payload, pcm} of input.items) {
  stems.set(header.voiceId, bytes(pcm));
  patches.set(header.voiceId, {header, payload:bytes(payload)});
}
hashes.afterStems = new Map(hashes.afterStems);
const mix = bytes(input.mix);
const args = {before, after, hashes, stems, patches, mix};
const snapshot = () => [digest(mix), ...[...stems.values()].map(digest)];
const initial = snapshot();
const result = applyMixPatches(args);
const lead = patches.get("voice.lead");
const bad = changes => new Map(patches).set("voice.lead", {...lead,
  header:{...lead.header,...changes}});
for (const changes of [
  {origin:0}, {frames:true}, {startFrame:1.5}, {endFrame:Number.MAX_SAFE_INTEGER+1},
  {voiceId:"voice.lower"}, {beforeId:"stale"}, {afterId:"stale"}, {extra:true}
]) assert.throws(() => applyMixPatches({...args,patches:bad(changes)}));
assert.throws(() => applyMixPatches({...args, patches:new Map()}));
assert.throws(() => applyMixPatches({...args, after:{...after,divisor:1}}));
assert.throws(() => applyMixPatches({...args, hashes:{...hashes,afterMix:"stale"}}));
const broken = new Map(patches);
broken.set("voice.lead",{...lead,payload:Buffer.concat([lead.payload,Buffer.alloc(1)])});
assert.throws(() => applyMixPatches({...args,patches:broken}));
if (lead.payload.length) {
  const corrupt = Buffer.from(lead.payload);
  corrupt[0] ^= 1;
  broken.set("voice.lead",{...lead,payload:corrupt});
  assert.throws(() => applyMixPatches({...args,patches:broken}));
}
assert.deepEqual(snapshot(),initial);
process.stdout.write(JSON.stringify({mix:result.mix.toString("base64"),ranges:result.ranges,
  stems:[...result.stems].map(([id,data]) => [id,data.toString("base64")])}));
