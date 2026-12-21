// Offline handoff to a native receiver. Keep the printed pin outside the package.
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readFileSync,writeFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { openVariants,selectCast } from "./receive_variants.mjs";

const digest = data => createHash("sha256").update(data).digest("hex");

export async function playbackReceipt(bytes,pin,cast,policy="exact") {
  assert.ok(policy==="exact" || policy==="allow-approximation","invalid IPA policy");
  const archive=Buffer.from(bytes);
  const names=[...cast];
  const bundle=await openVariants(archive,pin);
  const stems=selectCast(bundle,names,policy==="allow-approximation");
  const {startFrame,frameCount}=stems[0].job.pcm;
  const rows=["singing-playback/1",pin,bundle.transfer.scoreSha256,
              String(startFrame),String(frameCount+480),policy];
  for (const v of stems) {
    assert.equal(v.raw.length,2*(frameCount+480));
    rows.push(v.job.voice.id,v.singer,String(v.changes.length),digest(v.wav));
  }
  const receipt=Buffer.from(rows.join("\n")+"\n","ascii");
  return {receipt,receiptSha256:digest(receipt),changes:stems.map(v=>v.changes)};
}

if (process.argv[1]===fileURLToPath(import.meta.url)) {
  const [file,pin,lead,lower,policy,out,...extra]=process.argv.slice(2);
  assert.ok(out && !extra.length,"FILE PACKAGE_SHA256 LEAD LOWER POLICY NEW_RECEIPT");
  const result=await playbackReceipt(readFileSync(file),pin,[lead,lower],policy);
  writeFileSync(out,result.receipt,{flag:"wx"});
  console.error(JSON.stringify(result.changes));
  console.log(result.receiptSha256);
}
