import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { fileURLToPath } from "node:url";
import { readFileSync } from "node:fs";
import { inventory, issues, receive, render, select } from "./receive_transfer.mjs";

const [file, pin, python] = process.argv.slice(2);
const bytes = readFileSync(file);
const {transfer:t, stems} = await receive(bytes, pin);
const local = inventory();
const stored = select(t, stems, null, null);
assert.deepEqual(stored.errors.map(e => e.code), ["missing-or-different-engine"]);
const fresh = select(t, stems, python, local);
assert.deepEqual(fresh.errors, []);
function frequency(pcm, start) {
  const crossings = [];
  for (let f=start-21000; f<start-21000+4000; ++f) {
    if (pcm.readInt16LE(2*f-2)<=0 && pcm.readInt16LE(2*f)>0) crossings.push(f);
  }
  return 48000*(crossings.length-1)/(crossings.at(-1)-crossings[0]);
}
for (const [i,{j,raw}] of stems.entries()) {
  const other = JSON.parse(execFileSync(process.execPath, [fileURLToPath(new URL("./harmonic.mjs",import.meta.url))],
    {input:JSON.stringify(j), timeout:30000, maxBuffer:2_000_000}));
  assert.deepEqual([other.requestId,other.voiceId,other.pcm], [j.requestId,j.voice.id,j.pcm]);
  assert.deepEqual(other.diagnostics.map(e => e.eventId), i ? [] : ["s.lead","s.lead.2"]);
  const alt = Buffer.from(other.audio,"base64");
  assert.equal(alt.length,raw.length);
  for (const pcm of [raw,alt]) {
    const hz = [28000,46000].map(a => frequency(pcm,a));
    const base = 440*2**((j.notes[0].midi-69)/12);
    const cents = i ? [0,100] : [25,75];
    assert.ok(hz.every((f,k) => Math.abs(f-base*2**(cents[k]/1200))<0.6));
    console.log(j.voice.id, pcm === raw ? "tone" : "harmonic", hz.map(f=>f.toFixed(2)));
  }
  const slice = (a,b) => raw.subarray(2*(a-21000),2*(b-21000));
  assert.ok(raw.equals(fresh.outputs[i]) && raw.equals(stored.outputs[i]));
  assert.equal(slice(21000,24000).some(Boolean), i===0);
  assert.ok(slice(59950,60000).some(Boolean) && slice(60000,60050).some(Boolean));
  assert.ok(slice(191950,192000).some(Boolean) && !slice(192000,204000).some(Boolean));
  assert.ok(slice(204000,204050).some(Boolean));
  for (const [a,b] of [[33999,41001],[92731,112003],[193000,203000],[193001,214111]]) {
    assert.ok(render(python,j,a,b).equals(slice(a,b)));
  }
  console.log(j.voice.id, "stored/full 231000 frames, 4 windows identical, rest 12000 frames");
}
for (const key of ["model","voicebank"]) {
  const dep = {id:key,version:"1",sha256:"1".repeat(64)};
  const offer = {...t,[key]:dep};
  assert.equal(select(offer,stems,null,local).errors[0].code,"missing-or-different-"+key);
  assert.deepEqual(issues(offer,{...local,[key]:dep}),[]);
}
for (const change of [{version:"2"},{sha256:"2".repeat(64)}]) {
  assert.equal(select(t,stems,null,{...local,engine:{...local.engine,...change}}).errors[0].code,
               "missing-or-different-engine");
}
const noS = select(t,stems,null,{...local,phones:{ipa:["a"]}});
assert.deepEqual(noS.errors.map(e => e.event), ["s.lead","s.lead.2"]);
assert.ok(noS.outputs[0].equals(stems[0].raw));
assert.equal(issues(t,{...local,languages:["en"]}).length,12);
assert.equal(select(t,stems,"",local).errors[0].code,"render-failed");
await assert.rejects(receive(bytes,"0".repeat(64)),/unconfirmed project/);
console.log("missing engine, dependency mismatch, unsupported IPA/language, failed render and stale pin checked");
