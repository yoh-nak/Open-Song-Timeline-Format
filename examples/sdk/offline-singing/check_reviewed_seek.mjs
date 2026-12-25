// Run by check_candidate_clock.py with actual worker requests and replies.
// Reorder delivery deterministically without relying on process scheduling.
import assert from "node:assert/strict";
import {readFileSync} from "node:fs";
import {createReviewedSeekController} from "./cast_receiver.mjs";

const [state,pin,score,hello,exchange]=process.argv.slice(2);
const bytes=readFileSync(state), source=readFileSync(score);
const greeting=JSON.parse(readFileSync(hello));
const {jobs,replies}=JSON.parse(readFileSync(exchange));
const create=()=>createReviewedSeekController(bytes,pin,source,greeting);
const player=create(), other=create();
const ids=JSON.parse(bytes).voiceOrder;
const expected=ids.map(id=>Buffer.from(replies.at(-1).voices[id].state,"base64"));
function send(controller,i) {
  const {start,frames,ticket}=jobs[i];
  controller.select(start,frames);
  assert.deepEqual(controller.dispatch(ticket),jobs[i]);
  assert.equal(controller.dispatch(ticket+1),null);
}
function verify(packets) {
  assert.deepEqual([...packets.keys()],ids);
  assert.deepEqual([...packets.values()],expected);
}

// Two independent instances and a return to the exact same position.
assert.equal(jobs[0].start,jobs.at(-1).start);
send(other,0);
for (let i=0;i<jobs.length;++i) send(player,i);
assert.throws(()=>player.accept({ticket:999}),/unexpected seek ticket/);
assert.equal(player.accept(replies[0]),null);
verify(player.accept(replies.at(-1)));
for (const reply of [...replies].reverse()) assert.equal(player.accept(reply),null);
verify(other.accept(replies[0]));

// Treat mutable host input as a snapshot, even across a scrub burst.
const burst=create(), stopping=create();
bytes.fill(0);
source.fill(0);
greeting.routes={};
send(burst,0);
for (let i=0;i<1000;++i) burst.select(99000+i,3);
assert.equal(burst.accept(replies[0]),null);
burst.select(jobs[1].start,jobs[1].frames);
assert.throws(()=>burst.dispatch(jobs[0].ticket),/stale seek ticket/);
assert.deepEqual(burst.dispatch(jobs[1].ticket),jobs[1]);
burst.cancel();
assert.equal(burst.accept(replies[1]),null);
send(burst,2);
assert.throws(()=>burst.select(-1,3),/invalid transport/);
assert.equal(burst.accept(replies[2]),null);
send(burst,3);
const torn=structuredClone(replies[3]);
delete torn.voices[ids[1]];
assert.throws(()=>burst.accept(torn));
assert.equal(burst.accept(replies[3]),null);
send(burst,4);
verify(burst.accept(replies[4]));
send(stopping,0);
stopping.close();
assert.equal(stopping.accept(replies[0]),null);
assert.throws(()=>stopping.select(99000,3),/closed/);
assert.throws(()=>stopping.dispatch(7),/closed/);
console.log("PASS latest seek only, 1000 coalesced selections, cancel, torn group, close");
