import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { createHash } from "node:crypto";
import { applyMixPatches, applyMixWithResizes } from "./receive_stem_patch.mjs";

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
assert.throws(() => applyMixPatches(args));
const result = applyMixWithResizes(args);
const lower = patches.get("voice.lower");
function reject(fields, payload = lower.payload) {
  const bad = new Map(patches).set("voice.lower", {header:{...lower.header,...fields},payload});
  assert.throws(() => applyMixWithResizes({...args,patches:bad}));
}
for (const fields of [{origin:0},{voiceId:"voice.lead"},{beforeId:"stale"},{afterId:"stale"},
  {format:"stem-patch/1"},{frames:0},{extra:true},{endFrame:lower.header.endFrame+1},
  {startFrame:lower.header.origin-1},{beforeSha256:"stale"},{afterSha256:"stale"}]) reject(fields);
reject({},lower.payload.subarray(1));
const corrupt = Buffer.from(lower.payload);
corrupt[0] ^= 1;
reject({},corrupt);
assert.throws(() => applyMixWithResizes({...args,hashes:{...hashes,afterMix:"stale"}}));
assert.deepEqual(snapshot(),initial);
process.stdout.write(JSON.stringify({mix:result.mix.toString("base64"),ranges:result.ranges,
  stems:[...result.stems].map(([id,data]) => [id,data.toString("base64")])}));
