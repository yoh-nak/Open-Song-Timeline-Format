// Independent PCM comparison. The spawned receiver only has its executable and data.
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { spawnSync } from "node:child_process";
import { mkdirSync,readFileSync,writeFileSync } from "node:fs";
import { resolve,join } from "node:path";
import { playbackReceipt } from "./playback_receipt.mjs";
import { openSingingProject } from "./singing_project.mjs";
import { readBlock } from "./singing_host.mjs";

const [exe,project,pin,out]=process.argv.slice(2);
const source=readFileSync(project);
const digest=b=>createHash("sha256").update(b).digest("hex");
mkdirSync(out);
const dir=resolve(out);
const archive=join(dir,"input.ostfp");
writeFileSync(archive,source);
const trusted=resolve(exe);
function run(file,receipt,hash,name,success) {
  const sidecar=join(dir,name+".txt");
  writeFileSync(sidecar,receipt,{flag:"wx"});
  const dest=join(dir,name);
  const r=spawnSync(trusted,[file,sidecar,hash,dest],{cwd:dir,timeout:30000,
    env:{SystemRoot:process.env.SystemRoot,PATH:""},encoding:"utf8"});
  if (r.error) throw r.error;
  assert.equal(r.status,success ? 0 : 1,r.stderr);
  if (!success) assert.throws(()=>readFileSync(join(dest,"mix.s16le")),{code:"ENOENT"});
  return r;
}

const policy="allow-approximation";
const mixed=["extended","compact"];
await assert.rejects(playbackReceipt(source,pin,mixed),/IPA approval/);
await assert.rejects(playbackReceipt(source,"0".repeat(64),mixed,policy),/unconfirmed project/);
for (const [name,cast,mode] of [["exact",["extended","extended"],"exact"],
                               ["mixed",mixed,policy],["swap",["compact","extended"],policy]]) {
  const {receipt,receiptSha256}=await playbackReceipt(source,pin,cast,mode);
  const host=await openSingingProject(source,pin,cast,mode);
  const reference=await host.render();
  const result=run(archive,receipt,receiptSha256,name,true);
  const {startFrame:start,frameCount:frames}=reference.pcm;
  const lines=result.stdout.trim().split(/\r?\n/);
  assert.equal(lines[0],start+" "+frames+" "+mode);
  const folder=join(dir,name);
  for (const [i,stem] of reference.stems.entries()) {
    assert.equal(lines[i+1],stem.voiceId+" "+stem.singer+" "+stem.approximations.length);
    assert.deepEqual(readFileSync(join(folder,stem.voiceId+".s16le")),stem.audio);
  }
  assert.deepEqual(readFileSync(join(folder,"mix.s16le")),reference.audio);
  const blocks=readFileSync(join(folder,"blocks.f32"));
  const block=new Float32Array(257);
  let offset=0;
  for (let at=start-37;at<start+frames+257;at+=257) {
    readBlock(reference,at,block);
    for (const v of block) {
      assert.equal(blocks.readFloatLE(offset),v);
      offset+=4;
    }
  }
  assert.equal(offset,blocks.length);
  console.log(name,start,frames,offset/4,"float samples verified");
  if (name!=="mixed") continue;
  const broken=Buffer.from(source);
  broken[100]^=1;
  const file=join(dir,"broken.ostfp");
  writeFileSync(file,broken);
  run(file,receipt,receiptSha256,"damaged",false);
  run(archive,receipt,"0".repeat(64),"bad-pin",false);
  const wrong=Buffer.from(receipt.toString().replace("compact","extended"));
  run(archive,wrong,receiptSha256,"edited",false);
  const mutations = [[1,"0".repeat(64)],[2,"0".repeat(64)],[4,"0"],[4,String(frames-1)],
                     [5,"exact"],[6,"voice.lower"],[7,"unknown"],[9,"0".repeat(64)],
                     [11,"extended"],[12,"-1"],[13,"0".repeat(64)],[14,"extra\n"]];
  for (const [i,[index,value]] of mutations.entries()) {
    const fields=receipt.toString().split("\n");
    fields[index]=value;
    const bytes=Buffer.from(fields.join("\n"));
    run(archive,bytes,digest(bytes),"invalid-"+i,false);
  }
}
console.log("15 native refusals and 2 sender refusals verified");
