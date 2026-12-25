// Two adjacent score ticks straddle 80 ms at 60 BPM and 960 PPQ.
import assert from "node:assert/strict";
import {execFileSync} from "node:child_process";
import {createHash} from "node:crypto";
import {readFileSync,writeFileSync} from "node:fs";
import {fileURLToPath} from "node:url";
import {receiveCast} from "./cast_receiver.mjs";

const [python,output]=process.argv.slice(2);
const raw=readFileSync(new URL("mixed.ostf",import.meta.url));
const ids=["voice.lead","voice.lower"];
const binding={format:"offline-singer/1",model:null,voicebank:null,singer:{
  id:"extended",version:"1",sha256:"ca44c7be0f98f5e976bee2d0634bf1cc36b5cefedc0f874b605520853c507ba5"}};
const cast={format:"offline-cast/1",sourceSha256:createHash("sha256").update(raw).digest("hex"),
  voices:Object.fromEntries(ids.map(id=>[id,{route:"extended",binding}]))};
const jobs=[3850,3800].map((length,index)=>({protocol:"offline-cast-worker/1",ticket:index+1,
  score:raw.toString("base64"),cast,start:84000,frames:72000,eventPlan:{
    format:"singing-region-events/1",moves:[{voiceId:ids[0],left:"a.lead.1",right:"s.lead.2",
      fromFrame:102000,toFrame:108000-length}]}}));
const clips=[];
for (const mode of ["--anchor-pickup-s","--smooth-pickup-s"]) {
  const lines=execFileSync(python,["-I","-B","-X","utf8",
    fileURLToPath(new URL("cast_worker.py",import.meta.url)),"--event-plan",mode],
    {input:jobs.map(job=>JSON.stringify(job)+"\n").join(""),encoding:"utf8",windowsHide:true,
     maxBuffer:4*1024*1024,timeout:120000}).trim().split("\n").map(line=>JSON.parse(line));
  const [a,b]=jobs.map((job,i)=>receiveCast(job,lines[i+1],ids));
  assert.deepEqual(a.get(ids[1]),b.get(ids[1]));
  const [left,right]=[a,b].map(p=>p.get(ids[0]).subarray(24));
  assert.ok(left.subarray(0,2*20150).equals(right.subarray(0,2*20150)));
  assert.ok(!left.subarray(2*20150,48000).equals(right.subarray(2*20150,48000)));
  const equal=left.subarray(48000).equals(right.subarray(48000));
  assert.equal(equal,mode==="--smooth-pickup-s");
  console.log(mode,"unchanged 48000 vowel frames",equal);
  clips.push(left,right);
}
if (output) {
  const h=Buffer.alloc(44);
  h.write("RIFF"); h.write("WAVEfmt ",8); h.writeUInt32LE(16,16);
  h.writeUInt16LE(1,20); h.writeUInt16LE(1,22); h.writeUInt32LE(48000,24);
  h.writeUInt32LE(96000,28); h.writeUInt16LE(2,32); h.writeUInt16LE(16,34); h.write("data",36);
  const pcm=Buffer.alloc((4*72000+3*16800)*2);
  clips.forEach((clip,i)=>{
    for (let j=0;j<72000;j++) {
      const gain=Math.min(1,j/479,(71999-j)/479);
      pcm.writeInt16LE(Math.round(clip.readInt16LE(2*j)*gain),2*(i*88800+j));
    }
  });
  h.writeUInt32LE(36+pcm.length,4); h.writeUInt32LE(pcm.length,40);
  writeFileSync(output,Buffer.concat([h,pcm]),{flag:"wx"});
}
