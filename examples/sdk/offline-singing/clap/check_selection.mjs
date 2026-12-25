import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { writeFileSync } from "node:fs";
import { join } from "node:path";
import { createSelectionSession, receiveSelection } from "./receive_selection.mjs";

const {expected, packet, prior, target, undoExpected, undoPacket, entrances, pairedExpected, pairedPacket} = JSON.parse(readFileSync(0, "utf8"));
const decode = obj => new Map(Object.entries(obj).map(([v, data]) => [v, Buffer.from(data, "base64")]));
const held = decode(prior);
const lower = "voice.lower", lead = "voice.lead";
for (const item of Object.values(packet.stems)) item.payload = Buffer.from(item.payload, "base64");
const result = receiveSelection(expected, held, packet);
assert.deepEqual(result, decode(target));
assert.equal(packet.stems[lead].payload.length, 0);
assert.equal(packet.stems[lower].payload.length, 2);
result.get(lead)[0] ^= 1;
assert.deepEqual(held, decode(prior));

const bad = [
  p => p.revision++,
  p => p.sourceSha256 = null,
  p => p.selectionSha256 = null,
  p => delete p.stems[lead],
  p => p.stems[lead].header.frames++,
  p => p.stems[lead].header.origin++,
  p => p.stems[lead].header.voiceId = lower,
  p => p.stems[lower].header.afterId = "wrong",
  p => p.stems[lower].header.beforeId = "wrong",
  p => p.stems[lower].payload[0] ^= 1,
  p => p.stems[lower].header.afterSha256 = "0".repeat(64)
];
for (const change of bad) {
  const copy = structuredClone(packet);
  for (const item of Object.values(copy.stems)) item.payload = Buffer.from(item.payload);
  change(copy);
  assert.throws(() => receiveSelection(expected, held, copy));
}
for (const change of [
  row => row.blocked = true,
  row => row.priorVerified = false,
  row => row.outputPcm.rateHz = 44100,
  row => row.replace.frameCount = 1
]) {
  const other = structuredClone(expected);
  change(other.selectionImpact[lower]);
  assert.throws(() => receiveSelection(other, held, packet));
}
assert.deepEqual(held, decode(prior));
console.log("PASS independent selection receiver, 2 payload bytes, 15 refusals");

const initial = new Map([...held].map(([id,pcm]) => {
  const row = expected.selectionImpact[id];
  return [id,{origin:row.outputPcm.startFrame,requestId:row.previousRequestId,pcm}];
}));
const session = createSelectionSession(0, initial);
const rate = expected.selectionImpact[lead].hostRateHz;
const first = rate*13/4-257, count = 769;
const read = () => session.read(rate,first,count);
const before = read();
const pendingLoop = session.readVoiceLoop(rate,first,count,first,first+257);
const old = session.reserve(expected);
const late = old.prepare(packet);
const cancelled = session.reserve({...expected,revision:2});
assert.equal(late(),false);
assert.equal(old.prepare(packet),null);
assert.equal(old.cancel(),false);
const abandon = cancelled.prepare({...packet,revision:2});
assert(cancelled.cancel());
assert.equal(abandon(),false);
assert.deepEqual(read(),before);
const current = session.reserve({...expected,revision:3});
assert.throws(() => current.prepare(packet),/stale review/);
assert.throws(() => session.reserve(expected),/obsolete revision/);
const commit = current.prepare({...packet,revision:3});
assert.deepEqual(read(),before);
assert(pendingLoop.isCurrent());
assert(commit());
assert(!pendingLoop.isCurrent());
assert.equal(commit(),false);
assert.throws(() => session.reserve({...expected,revision:4}),/wrong active base/);
const region = read();
assert.equal(region.revision,3);
assert.throws(() => session.read(rate,0,1),/outside common/);
const output = decode(target);
const origin = initial.get(lead).origin;
const longest = output.get(lower).length/2;
const shortEnd = origin+output.get(lead).length/2;
assert.equal(origin+longest-shortEnd,320);
assert.throws(() => session.read(48000,origin,longest),/outside common/);
const whole = session.readThroughTail(48000,origin,longest);
for (const [id,pcm] of output) {
  const padded = Buffer.alloc(2*longest);
  pcm.copy(padded);
  assert.deepEqual(whole.packets.get(id).subarray(24),padded);
  for (const size of [1,257,512]) {
    for (let n=0;n<count;n+=size) {
      const part = session.read(rate,first+n,Math.min(size,count-n));
      const start = 2*(part.start-origin);
      assert.deepEqual(part.packets.get(id).subarray(24),pcm.subarray(start,start+2*part.frames));
    }
  }
  if (process.argv[2]) {
    const name = id===lead ? "lead" : "lower";
    const expectedFloat = Buffer.alloc(4*count);
    for (let j=0;j<count;j++) {
      const t = (first+j)*48000-origin*rate;
      const pos = 2*Math.floor(t/rate), r = t%rate;
      const a = pcm.readInt16LE(pos), b = pcm.readInt16LE(pos+2);
      expectedFloat.writeFloatLE((a*(rate-r)+b*r)/(32768*rate),4*j);
    }
    writeFileSync(join(process.argv[2],"whole-"+name),whole.packets.get(id));
    writeFileSync(join(process.argv[2],"region-"+name),region.packets.get(id));
    writeFileSync(join(process.argv[2],name+".f32le"),expectedFloat);
  }
}
if (process.argv[2]) writeFileSync(join(process.argv[2],"window.txt"),[rate,first,count].join(" "));
console.log("PASS selection session",rate,"supersession, cancellation, placement");

// The next edit is based on the adopted requests, never on the padded transport copies.
for (const item of Object.values(undoPacket.stems)) item.payload = Buffer.from(item.payload,"base64");
const undo = session.reserve(undoExpected);
assert.throws(() => undo.prepare({...packet,revision:5,selectionSha256:undoExpected.selectionSha256}));
assert.deepEqual(read(),region);
const applyUndo = undo.prepare(undoPacket);
assert(applyUndo());
const restored = session.readThroughTail(48000,origin,longest);
assert.equal(restored.revision,5);
for (const [id,pcm] of held) {
  const padded = Buffer.alloc(2*longest);
  pcm.copy(padded);
  assert.deepEqual(restored.packets.get(id).subarray(24),padded);
}
const seam = session.readThroughTail(48000,shortEnd-1,2);
assert.equal(seam.packets.get(lead).readInt16LE(24),11);
assert.equal(seam.packets.get(lead).readInt16LE(26),0);
assert.equal(seam.packets.get(lower).readInt16LE(26),-13);
const last = Math.ceil((origin+longest)*rate/48000)-1;
const edge = session.readThroughTail(rate,last,1);
assert.equal(edge.start,Math.floor(last*48000/rate));
assert.equal(edge.packets.get(lower).readInt16LE(24+2*(origin+longest-1-edge.start)),11);
assert(edge.packets.get(lead).subarray(24).every(x=>x===0));
if (rate === 96000) assert.equal(edge.packets.get(lower).readInt16LE(26),0);
assert.throws(() => session.readThroughTail(rate,last,2),/outside aligned/);
assert.throws(() => session.readThroughTail(rate,0,1),/outside aligned/);
if (process.argv[3]) {
  const first = Math.floor(shortEnd*rate/48000)-145, count = 320;
  const part = session.readThroughTail(rate,first,count);
  for (const [id,pcm] of held) {
    const name = id===lead ? "lead" : "lower";
    const sample = pos => pos < pcm.length/2 ? pcm.readInt16LE(2*pos) : 0;
    const floats = Buffer.alloc(4*count);
    for (let j=0;j<count;j++) {
      const t = (first+j)*48000-origin*rate;
      const i = Math.floor(t/rate), r = t%rate;
      floats.writeFloatLE((sample(i)*(rate-r)+sample(i+1)*r)/(32768*rate),4*j);
    }
    assert(floats.some(x=>x!==0));
    writeFileSync(join(process.argv[3],"whole-"+name),restored.packets.get(id));
    writeFileSync(join(process.argv[3],"region-"+name),part.packets.get(id));
    writeFileSync(join(process.argv[3],name+".f32le"),floats);
  }
  writeFileSync(join(process.argv[3],"window.txt"),[rate,first,count].join(" "));
}
console.log("PASS adopted undo and unequal tails",rate);


// Boundary probes with a nonzero first sample. They are not singing receipts.
const probes = new Map();
for (const [id, stem] of initial) {
  const pcm = Buffer.from(stem.pcm);
  pcm.writeInt16LE(id === lead ? 8192 : -4096,0);
  pcm.writeInt16LE(2048,2);
  probes.set(id,{...stem,pcm});
}
const transport = createSelectionSession(7,probes);
const onset = Math.ceil(origin*rate/48000), finish = last+1;
assert.equal(transport.readBlock(rate,onset-1,1).leadingSilence,1);
assert.equal(transport.readBlock(rate,finish,1).trailingSilence,1);
assert.equal(transport.readBlock(rate,0,1).body,null);
assert.equal(transport.readBlock(rate,finish,512).body,null);
assert.throws(() => transport.readBlock(rate,-1,1),/invalid transport/);
const staggered = new Map(probes);
staggered.set(lead,{...probes.get(lead),origin:origin+1});
assert.throws(() => createSelectionSession(7,staggered).readBlock(rate,onset,1),/unaligned/);

function checkEdge(first,count,dir) {
  const block = transport.readBlock(rate,first,count);
  assert.equal(block.revision,7);
  const {leadingSilence,body,trailingSilence} = block;
  assert.equal(leadingSilence+body.count+trailingSilence,count);
  assert.equal(body.first,first+leadingSilence);
  assert.equal(body.count,320);
  for (const [id,{pcm}] of probes) {
    const reference = Buffer.alloc(count*4);
    const sample = i => i < pcm.length/2 ? pcm.readInt16LE(2*i) : 0;
    for (let j=0;j<count;j++) {
      const t = (first+j)*48000-origin*rate;
      if (t<0 || t>=pcm.length/2*rate) continue;
      const i = Math.floor(t/rate), r = t%rate;
      reference.writeFloatLE((sample(i)*(rate-r)+sample(i+1)*r)/(32768*rate),4*j);
    }
    for (const size of [1,257,512]) {
      const actual = Buffer.alloc(count*4);
      for (let n=0;n<count;n+=size) {
        const part = transport.readBlock(rate,first+n,Math.min(size,count-n));
        if (!part.body) continue;
        const bytes = part.body.packets.get(id);
        const base = Number(bytes.readBigUInt64LE(16));
        for (let j=0;j<part.body.count;j++) {
          const tick = (part.body.first+j)*48000-base*rate;
          const offset = 24+2*Math.floor(tick/rate), rem = tick%rate;
          const a = bytes.readInt16LE(offset), b = rem ? bytes.readInt16LE(offset+2) : a;
          actual.writeFloatLE((a*(rate-rem)+b*rem)/(32768*rate),4*(n+part.leadingSilence+j));
        }
      }
      assert.deepEqual(actual,reference);
    }
    if (dir) {
      const name = id===lead ? "lead" : "lower";
      // The native oracle requires the right interpolation neighbor in whole.
      const whole = Buffer.alloc(24+2*(longest+1));
      whole.write("OSTFPCM1");
      whole.writeUInt32LE(48000,8);
      whole.writeUInt32LE(longest+1,12);
      whole.writeBigUInt64LE(BigInt(origin),16);
      pcm.copy(whole,24);
      writeFileSync(join(dir,"whole-"+name),whole);
      writeFileSync(join(dir,"region-"+name),body.packets.get(id));
      writeFileSync(join(dir,name+".f32le"),reference.subarray(4*leadingSilence,4*(count-trailingSilence)));
    }
  }
  if (dir) writeFileSync(join(dir,"window.txt"),[rate,body.first,body.count].join(" "));
}
checkEdge(onset-257,577,process.argv[4]);
checkEdge(finish-320,577,process.argv[5]);
const across = transport.readBlock(rate,onset-1,finish-onset+2);
assert.equal(across.leadingSilence,1);
assert.equal(across.trailingSilence,1);
assert.equal(across.body.count,finish-onset);
console.log("PASS host silence and clipped blocks",rate,onset,finish);

// Use the OSTF-projected phone positions, with independent marker buffers.
const placed = new Map();
const gate = entrances[lead].note.startFrame;
assert.equal(entrances[lead].phone.symbol,"s");
assert.equal(entrances[lead].phone.endFrame,gate);
assert.equal(gate-entrances[lead].phone.startFrame,3000);
assert.equal(entrances[lower].phone.startFrame,gate);
assert.equal(entrances[lower].note.startFrame,gate);
for (const id of [lower,lead]) {
  const origin = entrances[id].phone.startFrame;
  const pcm = Buffer.alloc(2*(gate-origin+(id===lead ? 700 : 900)));
  pcm.writeInt16LE(8192,0);
  pcm.writeInt16LE(id===lead ? 4096 : -4096,2*(gate-origin));
  pcm.writeInt16LE(-2048,pcm.length-2);
  placed.set(id,{origin,pcm,requestId:"marker-"+id});
}
const parts = createSelectionSession(8,placed);
const entry = Math.ceil(placed.get(lead).origin*rate/48000);
const together = gate*rate/48000;
const solo = parts.readVoiceBlocks(rate,entry,together-entry);
assert.equal(solo.voices.get(lower).body,null);
assert.equal(solo.voices.get(lead).body.count,together-entry);
const pair = parts.readVoiceBlocks(rate,together-257,577);
assert.equal(pair.voices.get(lead).leadingSilence,0);
assert.equal(pair.voices.get(lower).leadingSilence,257);
assert.equal(pair.voices.get(lower).body.first,together);
const endOfLead = Math.ceil((gate+700)*rate/48000);
const endOfLower = Math.ceil((gate+900)*rate/48000);
const tailOnly = parts.readVoiceBlocks(rate,endOfLead,endOfLower-endOfLead);
assert.equal(tailOnly.voices.get(lead).body,null);
assert.equal(tailOnly.voices.get(lower).body.first,endOfLead);
const overlap = parts.readVoiceBlocks(rate,together,320);
const loopStart = entry-1, loopEnd = together+320, length = loopEnd-loopStart;
const restart = loopEnd-17, loopCount = 3*length+39;
const loop = parts.readVoiceLoop(rate,restart,loopCount,loopStart,loopEnd);
assert.equal(loop.wraps,4);
assert.equal(loop.nextFrame,loopStart+22);
assert.equal(loop.revision,8);
const shift = 2000000000;
const lateParts = createSelectionSession(8,new Map([...placed].map(([id,s]) =>
  [id,{...s,origin:s.origin+shift*48000}])));
const lateLoop = lateParts.readVoiceLoop(rate,restart+shift*rate,loopCount,
                                         loopStart+shift*rate,loopEnd+shift*rate);
assert.deepEqual(lateLoop.pcmF32LE,loop.pcmF32LE);
const one = parts.readVoiceLoop(rate,together,8192,together,together+1);
assert.equal(one.wraps,8192);
assert.equal(one.nextFrame,together);
for (const id of [lead,lower]) {
  const value = id===lead ? 0.125 : -0.125;
  for (let i=0;i<8192;i++) assert.equal(one.pcmF32LE.get(id).readFloatLE(4*i),value);
}
for (const args of [[rate,0,1,1,2],[rate,2,1,1,2],[rate,0,1,0,0],
                    [rate,0,0,0,1],[rate,0,2880001,0,1],[rate,0,1,0,2147483647*rate+1],
                    [32000,0,1,0,1],[rate,0,1.5,0,1]])
  assert.throws(() => parts.readVoiceLoop(...args));
for (const size of [1,257,512]) {
  let cursor = restart, wraps = 0;
  for (let n=0;n<loopCount;n+=size) {
    const fragment = parts.readVoiceLoop(rate,cursor,Math.min(size,loopCount-n),loopStart,loopEnd);
    for (const [id,bytes] of fragment.pcmF32LE)
      assert.deepEqual(bytes,loop.pcmF32LE.get(id).subarray(4*n,4*n+bytes.length));
    cursor = fragment.nextFrame;
    wraps += fragment.wraps;
  }
  assert.equal(cursor,loop.nextFrame);
  assert.equal(wraps,loop.wraps);
}
console.log("PASS voice loop",rate,loop.wraps,loop.nextFrame,"late seek, 8192 wraps");
for (const [id,{origin,pcm}] of placed) {
  const first = entry-1, count = endOfLower-first+1;
  const reference = Buffer.alloc(4*count);
  for (let j=0;j<count;j++) {
    const t = (first+j)*48000-origin*rate;
    if (t<0 || t>=pcm.length/2*rate) continue;
    const i = Math.floor(t/rate), r = t%rate;
    const b = i+1 < pcm.length/2 ? pcm.readInt16LE(2*i+2) : 0;
    reference.writeFloatLE((pcm.readInt16LE(2*i)*(rate-r)+b*r)/(32768*rate),4*j);
  }
  // Independent linear reference above includes silence and both voice entrances.
  const repeated = loop.pcmF32LE.get(id);
  for (let n=0;n<loopCount;n++) {
    const frame = loopStart+(restart-loopStart+n)%length;
    assert.equal(repeated.readFloatLE(4*n),reference.readFloatLE(4*(frame-first)));
  }
  for (const size of [1,257,512,count]) {
    const out = Buffer.alloc(4*count);
    for (let n=0;n<count;n+=size) {
      const block = parts.readVoiceBlocks(rate,first+n,Math.min(size,count-n));
      const {leadingSilence,body,trailingSilence} = block.voices.get(id);
      assert.equal(leadingSilence+(body?.count??0)+trailingSilence,block.count);
      if (!body) continue;
      const base = Number(body.packet.readBigUInt64LE(16));
      for (let j=0;j<body.count;j++) {
        const tick = (body.first+j)*48000-base*rate, r = tick%rate;
        const pos = 24+2*Math.floor(tick/rate);
        const a = body.packet.readInt16LE(pos), b = r ? body.packet.readInt16LE(pos+2) : a;
        out.writeFloatLE((a*(rate-r)+b*r)/(32768*rate),4*(n+leadingSilence+j));
      }
    }
    assert.deepEqual(out,reference);
  }
  if (process.argv[6]) {
    const name = id===lead ? "lead" : "lower";
    const full = Buffer.alloc(24+2*3900);
    full.write("OSTFPCM1");
    full.writeUInt32LE(48000,8);
    full.writeUInt32LE(3900,12);
    full.writeBigUInt64LE(BigInt(gate-3000),16);
    pcm.copy(full,24+2*(origin-gate+3000));
    const offset = 4*(17+together-loopStart);
    writeFileSync(join(process.argv[6],"whole-"+name),full);
    writeFileSync(join(process.argv[6],"region-"+name),overlap.voices.get(id).body.packet);
    writeFileSync(join(process.argv[6],name+".f32le"),repeated.subarray(offset,offset+4*320));
  }
}
if (process.argv[6]) writeFileSync(join(process.argv[6],"window.txt"),[rate,together,320].join(" "));
console.log("PASS independent voice starts",rate,entry,together,together-entry);

// Both edited voices must switch at the same host offset, including exact block ends.
for (const item of Object.values(pairedPacket.stems)) item.payload = Buffer.from(item.payload,"base64");
const at = rate*13/4;
const startLoop = at-3, endLoop = at+4;
const priorSession = createSelectionSession(0,initial);
const newSession = createSelectionSession(0,initial);
assert(newSession.reserve(pairedExpected).prepare(pairedPacket)());
const previous = priorSession.readVoiceLoop(rate,startLoop,36,startLoop,endLoop);
const updated = newSession.readVoiceLoop(rate,startLoop,36,startLoop,endLoop);
for (const id of [lead,lower]) {
  assert.notDeepEqual(previous.pcmF32LE.get(id),updated.pcmF32LE.get(id));
  assert.equal(updated.pcmF32LE.get(id).readFloatLE(12),(id===lead ? -17 : 19)/32768);
}
for (const split of [2,7,36]) {
  const player = createSelectionSession(0,initial);
  const edit = player.reserve(pairedExpected);
  const advance = edit.prepareLoop(pairedPacket);
  assert.throws(()=>advance(rate,startLoop,0,startLoop,endLoop));
  const a = advance(rate,startLoop,split,startLoop,endLoop);
  assert.equal(a.previousRevision,0);
  assert.equal(a.switchOffset,split<7 ? null : 7);
  assert.equal(a.revision,split<7 ? 0 : 1);
  let b;
  if (split<7) {
    assert.throws(()=>advance(rate,startLoop,34,startLoop,endLoop),/discontinuous/);
    assert.throws(()=>advance(rate,a.nextFrame,34,startLoop,endLoop+1),/discontinuous/);
    assert.equal(player.readVoiceLoop(rate,startLoop,36,startLoop,endLoop).revision,0);
    b = advance(rate,a.nextFrame,36-split,startLoop,endLoop);
    assert.equal(b.switchOffset,7-split);
    assert(!a.isCurrent());
  } else if (split<36) {
    b = player.readVoiceLoop(rate,a.nextFrame,36-split,startLoop,endLoop);
  }
  assert.equal(advance(rate,startLoop,1,startLoop,endLoop),null);
  assert.equal(edit.cancel(),false);
  assert.equal((b??a).revision,1);
  assert((b??a).isCurrent());
  for (const id of [lead,lower]) {
    const bytes = b ? Buffer.concat([a.pcmF32LE.get(id),b.pcmF32LE.get(id)]) : a.pcmF32LE.get(id);
    assert.deepEqual(bytes.subarray(0,28),previous.pcmF32LE.get(id).subarray(0,28));
    assert.deepEqual(bytes.subarray(28),updated.pcmF32LE.get(id).subarray(28));
  }
}
for (const supersede of [false,true]) {
  const player = createSelectionSession(0,initial);
  const edit = player.reserve(pairedExpected);
  const advance = edit.prepareLoop(pairedPacket);
  const head = advance(rate,at,2,startLoop,endLoop);
  if (supersede) player.reserve({...pairedExpected,revision:2});
  else assert(edit.cancel());
  assert.equal(advance(rate,head.nextFrame,10,startLoop,endLoop),null);
  assert(head.isCurrent());
  assert.deepEqual(player.readVoiceLoop(rate,startLoop,36,startLoop,endLoop).pcmF32LE,previous.pcmF32LE);
}
console.log("PASS paired loop adoption",rate,"inside, exact, multiple, cancel, supersede");

// Compare the old loop, the first transition and the next turn separately.
function guarded(limit, expectedEdit=pairedExpected, patch=pairedPacket) {
  const host = createSelectionSession(0,initial);
  const edit = host.reserve(expectedEdit);
  const advance = edit.prepareLoop(patch,{maxIncrease:limit});
  return {host,edit,advance};
}
for (const bad of [-1,NaN,Infinity,"0",null,undefined]) assert.throws(()=>guarded(bad),/threshold/);
const guard = guarded(0);
const lastOnly = guard.advance.seamReport(rate,at-4,at+1);
assert(lastOnly.blocked);
for (const row of lastOnly.seams) {
  // Last sample changed, first sample unchanged. A first-wrap-only check misses this.
  assert.equal(row.baseStep,row.switchStep);
  assert.equal(row.editedStep,(row.voiceId===lead ? 17 : 19)/32768);
  assert.equal(row.warning,"step-increase");
}
const single = guard.advance.seamReport(rate,at,at+1);
assert(single.blocked);
for (const row of single.seams) {
  assert.equal(row.baseStep,0);
  assert.equal(row.editedStep,0);
  const priorValue = held.get(row.voiceId).readInt16LE(2*(156000-initial.get(row.voiceId).origin));
  assert.equal(row.switchStep,Math.abs(priorValue-(row.voiceId===lead ? -17 : 19))/32768);
}
const limit = Math.max(...single.seams.map(row=>row.increase));
single.blocked = false;
single.seams.length = 0;
const blocked = guard.advance(rate,at,12,at,at+1);
assert(blocked.seamReport.blocked && blocked.isCurrent());
assert.equal(blocked.revision,0);
assert.equal(blocked.switchOffset,null);
assert.deepEqual(blocked.pcmF32LE,priorSession.readVoiceLoop(rate,at,12,at,at+1).pcmF32LE);
assert.equal(guard.advance.seamReport(rate,at,at+1),null);
assert.equal(guard.advance(rate,at,12,at,at+1),null);
const allowed = guarded(limit).advance(rate,at,12,at,at+1);
assert.equal(allowed.revision,1);
assert.equal(allowed.switchOffset,1);
assert(!allowed.seamReport.blocked);
for (const id of [lead,lower]) {
  assert.equal(allowed.pcmF32LE.get(id).readFloatLE(0),blocked.pcmF32LE.get(id).readFloatLE(0));
  assert.equal(allowed.pcmF32LE.get(id).readFloatLE(4),(id===lead ? -17 : 19)/32768);
}
// Only the lower voice changed. Reject the whole reservation at an exact boundary.
const partial = guarded(0,expected,packet);
const head = partial.advance(rate,at,2,at,at+4);
assert.equal(head.switchOffset,null);
const refused = partial.advance(rate,head.nextFrame,2,at,at+4);
assert.equal(refused.revision,0);
assert.deepEqual(refused.seamReport.seams.filter(x=>x.warning).map(x=>x.voiceId),[lower]);
assert.equal(partial.edit.cancel(),false);
const quiet = guarded(0).advance(rate,at-3,36,at-3,at+4);
assert.equal(quiet.revision,1);
assert.equal(quiet.switchOffset,7);
assert(!quiet.seamReport.blocked);
console.log("PASS seam guard",rate,"single, following, equality, exact, aggregate",limit);

// Search only inside the permitted range. A preview cannot approve a patch.
const search = guarded(0);
const delta = rate === 96000 ? 2 : 1;
const inspect = search.advance.suggestLoop;
const unchanged = search.host.readVoiceLoop(rate,at,12,at,at+1);
const tight = inspect(rate,at,at+1,at,at+5);
assert.equal(tight.examined,4);
assert.equal(tight.candidate,null);
const clean = inspect(rate,at-4,at+5,at-5,at+6);
assert.equal(clean.examined,0);
assert.equal(clean.candidate,null);
const left = inspect(rate,at,at+5,at-4,at+5);
const right = inspect(rate,at-4,at+1,at-4,at+5);
assert.equal(left.candidate.loopStart,at-delta);
assert.equal(right.candidate.loopEnd,at+1+delta);
const suggestion = inspect(rate,at,at+1,at-4,at+5);
assert(suggestion.original.blocked && suggestion.isCurrent());
assert.equal(suggestion.examined,24);
const choice = suggestion.candidate;
assert.equal(choice.loopStart,at-delta);
assert.equal(choice.loopEnd,at+1+delta);
assert.equal(choice.addedFrames,2*delta);
assert.equal(choice.peak,0);
assert(!choice.blocked);
assert.deepEqual(choice.seams,search.advance.seamReport(rate,choice.loopStart,choice.loopEnd).seams);
assert(unchanged.isCurrent());
assert.deepEqual(search.host.readVoiceLoop(rate,at,12,at,at+1).pcmF32LE,unchanged.pcmF32LE);
for (const bounds of [[at+1,at+1],[at,at],[at-64,at+65],[-1,at+1],[at-0.5,at+1]])
  assert.throws(()=>inspect(rate,at,at+1,...bounds),/bounds/);
assert.throws(()=>guardedWithoutLimit(),/unstarted guarded/);
function guardedWithoutLimit() {
  const player = createSelectionSession(0,initial);
  player.reserve(pairedExpected).prepareLoop(pairedPacket).suggestLoop(rate,at,at+1,at-1,at+2);
}
choice.seams.length = 0;
const previewHead = search.advance(rate,choice.loopStart,1,choice.loopStart,choice.loopEnd);
assert.equal(previewHead.switchOffset,null);
assert(!suggestion.isCurrent());
assert.throws(()=>inspect(rate,at,at+1,at-1,at+2),/unstarted guarded/);
const acceptedLoop = search.advance(rate,previewHead.nextFrame,15,choice.loopStart,choice.loopEnd);
assert.equal(acceptedLoop.revision,1);
assert.equal(acceptedLoop.seamReport.seams.length,2);
assert.equal(acceptedLoop.switchOffset,2*delta);
assert.equal(inspect(rate,at,at+1,at-1,at+2),null);
const aborted = guarded(0);
const stale = aborted.advance.suggestLoop(rate,at,at+1,at-4,at+5);
aborted.edit.cancel();
assert(!stale.isCurrent());
assert.equal(aborted.advance.suggestLoop(rate,at,at+1,at-4,at+5),null);
console.log("PASS loop suggestion",rate,choice.loopStart,choice.loopEnd,choice.peak);

// Host-pinned score intervals are independent of the synthesized marker values.
function protectedEdit(start,end,review=pairedExpected) {
  const host = createSelectionSession(0,initial);
  const rule = {rateHz:rate,loopStart:start,loopEnd:end};
  const advance = host.reserve(review).prepareLoop(pairedPacket,{maxIncrease:0,protectLoop:rule});
  rule.loopStart = 0;
  return advance;
}
const anchored = protectedEdit(at,at+1);
const restricted = anchored.suggestLoop(rate,at,at+1,at-4,at+5);
assert.equal(restricted.protection.earliest,at);
assert.equal(restricted.protection.latest,rate*17/4);
assert.equal(restricted.examined,4);
assert.equal(restricted.candidate,null);
for (const id of [lead,lower]) {
  const rows = restricted.protection.edges.filter(e=>e.side==="left" && e.voiceId===id);
  assert.equal(rows.length,2);
  assert(rows.some(e=>e.kind==="phoneme" && e.unitId==="u.2"));
  assert(rows.some(e=>e.kind==="note" && e.endFrame===at));
}
restricted.protection.earliest = 0;
assert.throws(()=>anchored(rate,at,12,at-1,at+1),/outside protected/);
assert.throws(()=>anchored(rate,at,12,at,rate*17/4+1),/outside protected/);
assert.throws(()=>anchored.suggestLoop(rate,at-1,at+1,at-4,at+5),/wrong protected/);
assert.equal(anchored(rate,at,12,at,at+1).revision,0);

// The upper voice alone has a lead-in before the shared note gate.
const onsetGuard = protectedEdit(together,together+1);
const entryFence = onsetGuard.suggestLoop(rate,together,together+1,together-1,together+2);
const leftEvents = entryFence.protection.edges.filter(e=>e.side==="left");
assert.deepEqual(leftEvents.map(e=>[e.voiceId,e.id,e.noteId,e.unitId]),[[lead,"s.lead","lead.a","unit.sa"]]);
assert.throws(()=>onsetGuard(rate,together,1,together-1,together+1),/outside protected/);
assert.equal(onsetGuard(rate,together,1,together,together+1).revision,1);

// Preserve an existing overlap while extending into an already included event.
const inside = protectedEdit(at-4,at+1);
const approved = inside.suggestLoop(rate,at-4,at+1,at-4,at+5).candidate;
assert.equal(approved.loopEnd,at+1+delta);
assert.equal(inside(rate,at,12,approved.loopStart,approved.loopEnd).revision,1);
for (const corrupt of [
  row=>delete row.loopEvents,
  row=>row.hostRateHz++,
  row=>row.loopEvents.push(row.loopEvents[0]),
  row=>row.loopEvents[0].endFrame=row.loopEvents[0].startFrame,
  row=>row.loopEvents.find(e=>e.kind==="phoneme").noteId="missing"
]) {
  const stale = structuredClone(pairedExpected);
  corrupt(stale.selectionImpact[lower]);
  assert.throws(()=>protectedEdit(at,at+1,stale),/event|ownership/);
}
console.log("PASS protected loop",rate,restricted.examined,leftEvents[0].id,approved.loopEnd);
