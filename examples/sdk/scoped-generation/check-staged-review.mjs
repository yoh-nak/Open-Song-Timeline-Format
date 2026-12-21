// SPDX-License-Identifier: MIT
import assert from "node:assert/strict";
import {readFileSync} from "node:fs";
import {createHash} from "node:crypto";
import {ReviewHost} from "./staged-review.mjs";

const {source,context:q,records,options,restructure} = JSON.parse(readFileSync(0));
const original = Buffer.from(source,"base64");
const host = new ReviewHost(original,q.revision);
const [a,b] = options;
const review = option => host.review(q,option.ids,records,q.use);
const first = review(a), second = review(b);
assert.equal(first.resultSha256,a.hash);
assert.equal(second.resultSha256,b.hash);
assert.notEqual(first.resultSha256,second.resultSha256);
const diff = host.compare(first,second);
assert.equal(diff.sectionsChanged,restructure);
assert.equal(diff.chordsChanged,restructure);
assert(diff.events.length > 0);
assert(diff.events.every(({before,after}) => before.role === "melody" &&
  after.role === "melody" && before.velocity !== after.velocity &&
  before.start === after.start && after.start >= q.start && after.start+after.duration <= q.end));
assert.deepEqual(host.compare(first,first).events,[]);
assert.throws(() => host.compare(first,{...second}));
assert.deepEqual(host.snapshot(),{source:original,revision:q.revision});
assert.throws(() => host.review(q,b.ids,records,"wrong-use"));
assert.throws(() => host.review({...q,revision:"other"},b.ids,records,q.use));
assert.throws(() => host.review(q,b.ids,{...records,[b.ids.melody]:records[a.ids.melody]},q.use));
assert.throws(() => host.apply({...second}));
assert.throws(() => new ReviewHost(original,q.revision).apply(second));

// Recompute the ID too. The musical checks must still catch invalid selected records.
function reject(stage, edit) {
  const item = JSON.parse(records[b.ids[stage]]);
  edit(item);
  const text = JSON.stringify(item);
  const id = createHash("sha256").update(text).digest("hex");
  assert.throws(() => host.review(q,{...b.ids,[stage]:id},{...records,[id]:text},q.use));
}
reject("melody",r => r.request.input.parents.harmony = "obsolete");
reject("melody",r => r.payload[0].indices[0] = 9);
reject("melody",r => r.request.input.windows[0].spans[0][1]++);
reject("melody",r => r.request.input.provider = {id:"other",version:"1",allowedUses:["private"]});
reject("melody",r => r.request.input.material.clips = []);
reject("harmony",r => r.payload[0].duration--);
reject("structure",r => r.payload.roles.melody.track = "unapproved");
assert.deepEqual(host.snapshot(),{source:original,revision:q.revision});
host.apply(second);
const applied = host.snapshot();
assert.notEqual(applied.revision,q.revision);
assert.equal(createHash("sha256").update(applied.source).digest("hex"), b.hash);
assert.throws(() => host.apply(first));
assert.throws(() => host.compare(first,second));
assert.throws(() => host.apply(second));
host.undo();
assert.deepEqual(host.snapshot().source,original);
assert.notEqual(host.snapshot().revision,q.revision);
assert.throws(() => host.undo());
assert.throws(() => host.apply(second));
assert.throws(() => review(a));
console.log(JSON.stringify({hash:b.hash,changed:diff.events.length,first:diff.events[0],notes:second.changes.reduce((n,v) => n+v.notes,0)}));
