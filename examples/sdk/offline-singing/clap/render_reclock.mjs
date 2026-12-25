// SPDX-License-Identifier: MIT
// Offline control thread. Only the host chooses the executable directory.
import {createHash} from "node:crypto";
import {execFileSync} from "node:child_process";
import {mkdtempSync,readFileSync,rmSync,writeFileSync} from "node:fs";
import {tmpdir} from "node:os";
import {join,resolve} from "node:path";
import {isDeepStrictEqual} from "node:util";
import {joinTransportReceipts,sourceWindow} from "../cast_receiver.mjs";
import {matchesStoredCast} from "../play_stored_cast.mjs";
import {storedVoicePolicy} from "../stored_voice_policy.mjs";

// Bind the host's expected interval independently of the returned group.
// Use the existing native bus once per isolated stem. Publish only a full set.
export function renderReclock(native,group,options) {
  const {packets,rateHz,startFrame,frameCount,blockSize}=verify(group,options);
  return renderStems(native,packets,rateHz,startFrame,frameCount,blockSize);
}

// The independent host retains report and ranges. The receipt correlates
// trusted output, including after ticket restart. It is not authentication.
function checkDelivery(groups,report,ranges) {
  if (!Array.isArray(ranges) || !ranges.length || ranges.length>64 ||
      groups.length!==ranges.length || typeof report?.publicationId!=="string" ||
      !report.publicationId || groups.some(g=>g.publicationId!==report.publicationId))
    throw Error("cast: wrong publication");
  const intervals=[];
  for (const group of groups) {
    for (const {receipt:r} of group.windows) {
      intervals.push({ticket:r.ticket,transport:r.transport,
        pcm:{rateHz:r.rateHz,startFrame:r.startFrame,frameCount:r.frameCount}});
      const voices=r.voices.map(v=>({voiceId:v.voiceId,route:v.route,
        source:v.mode==="stored"?"stored":"local"}));
      const ids=Object.fromEntries(r.voices.map(v=>[v.voiceId,v.requestId]));
      if (!isDeepStrictEqual(voices,report.voices) || !isDeepStrictEqual(ids,report.requestIds) ||
          r.stateSha256!==report.stateSha256 || r.storedProjectSha256!==report.storedProjectSha256)
        throw Error("cast: wrong publication voices");
    }
  }
  if (!isDeepStrictEqual(intervals,report.intervals)) throw Error("cast: wrong publication intervals");
}

function outputReceipt(outputs,report,ranges) {
  if (!Array.isArray(outputs) || !Array.isArray(ranges) || !ranges.length ||
      ranges.length>64 || outputs.length!==ranges.length || !report?.publicationId)
    throw Error("cast: invalid output batch");
  const parts=outputs.map(({rateHz,startFrame,frameCount,format,stems},index)=>{
    const transport={rateHz,startFrame,frameCount};
    sourceWindow(rateHz,startFrame,frameCount);
    if (!isDeepStrictEqual(transport,ranges[index]) || format!=="f32le" ||
        !(stems instanceof Map) || !isDeepStrictEqual([...stems.keys()],report.voices.map(v=>v.voiceId)))
      throw Error("cast: wrong output interval or voice order");
    const voices=report.voices.map(({voiceId,route,source})=>{
      const pcm=stems.get(voiceId);
      if (!Buffer.isBuffer(pcm) || pcm.length!==4*frameCount) throw Error("cast: wrong output length");
      return {voiceId,route,source,requestId:report.requestIds[voiceId],
        sha256:createHash("sha256").update(pcm).digest("hex")};
    });
    return {transport,format,voices};
  });
  return {publicationId:report.publicationId,stateSha256:report.stateSha256,
    storedProjectSha256:report.storedProjectSha256,intervals:structuredClone(report.intervals),parts};
}

// A writer must see the original native batch. Keep the expected digest
// private so replacing PCM and its matching row before export cannot pass.
const renderedReceipts=new WeakMap();

export function renderPublishedWindows(native,result,report,options) {
  const groups=Array.isArray(result)?result:[result];
  const {ranges}=options;
  checkDelivery(groups,report,ranges);
  // Validate every range and approval before starting the first native child.
  const plans=groups.map((group,i)=>{
    const {rateHz,startFrame,frameCount}=ranges[i];
    const transport={rateHz,startFrame,frameCount};
    if (!isDeepStrictEqual(ranges[i],transport)) throw Error("cast: invalid publication range");
    return verify({transport,...group},{...options,...transport});
  });
  const outputs=plans.map(({packets,rateHz,startFrame,frameCount,blockSize})=>
    renderStems(native,packets,rateHz,startFrame,frameCount,blockSize));
  const batch={outputs,receipt:outputReceipt(outputs,report,ranges)};
  renderedReceipts.set(batch,createHash("sha256").update(JSON.stringify(batch.receipt)).digest("hex"));
  return batch;
}

export function receivePublishedWindows({outputs,receipt},report,ranges) {
  if (!isDeepStrictEqual(receipt,outputReceipt(outputs,report,ranges)))
    throw Error("cast: wrong native publication receipt");
  return outputs;
}

// Prepare a fresh directory per publication. Keep the returned host bytes
// and their pin outside it. The host publishes the path only after success.
export function writePublishedWindows(parent,batch,report,ranges,voiceIds=undefined) {
  const outputs=receivePublishedWindows(batch,report,ranges);
  const original=Buffer.from(JSON.stringify(batch.receipt));
  if (renderedReceipts.get(batch)!==createHash("sha256").update(original).digest("hex"))
    throw Error("cast: unrecognized or modified native batch");
  // Bind the transfer subset separately from the full render. File indices
  // stay in cast order even when the caller requests voices in reverse.
  const ids=report.voices.map(v=>v.voiceId);
  let deliveredVoiceIds;
  if (voiceIds!==undefined) {
    if (!Array.isArray(voiceIds) || !voiceIds.length || voiceIds.length>ids.length)
      throw Error("cast: invalid delivery voices");
    deliveredVoiceIds=ids.filter(id=>voiceIds.includes(id));
    if (deliveredVoiceIds.length!==voiceIds.length)
      throw Error("cast: invalid delivery voices");
  }
  const raw=deliveredVoiceIds ? Buffer.from(JSON.stringify({...batch.receipt,deliveredVoiceIds})) : original;
  const receiptSha256=createHash("sha256").update(raw).digest("hex");
  const expected=Buffer.from(JSON.stringify({report,ranges,receiptSha256,deliveredVoiceIds}));
  if (raw.length>1048576 || expected.length>1048576)
    throw Error("cast: oversized publication metadata");
  const sha256=createHash("sha256").update(expected).digest("hex");
  const directory=mkdtempSync(join(resolve(parent),"ostf-output-"));
  try {
    outputs.forEach(({stems},i)=>report.voices.forEach(({voiceId},j)=>{
      if (!deliveredVoiceIds || deliveredVoiceIds.includes(voiceId))
        writeFileSync(join(directory,i+"-"+j+".f32le"),stems.get(voiceId),{flag:"wx"});
    }));
    writeFileSync(join(directory,"receipt.json"),raw,{flag:"wx"});
    return {directory,expected,sha256};
  } catch (error) {
    rmSync(directory,{recursive:true,force:true});
    throw error;
  }
}

// Ordered, non-overlapping absolute host ranges. Gaps are intentionally
// skipped for selective refresh. Validate the complete batch before launch.
export function renderReclockParts(native,group,options,ranges) {
  const {packets,rateHz,startFrame,frameCount,blockSize}=verify(group,options);
  if (!Array.isArray(ranges) || !ranges.length || ranges.length>64)
    throw Error("cast: invalid native range list");
  let cursor=startFrame;
  const spans=[];
  for (const range of ranges) {
    const first=range?.startFrame, count=range?.frameCount;
    if (!Number.isSafeInteger(first) || first<cursor || !Number.isSafeInteger(count) ||
        count<1 || count>startFrame+frameCount-first)
      throw Error("cast: unordered or out-of-bounds native range");
    spans.push({first,count});
    cursor=first+count;
  }
  // Keep local stems local. The archive is only a reference for verify().
  // Adjacent output spans can share one source interpolation neighbor.
  return spans.map(({first,count})=>{
    const {start,frames}=sourceWindow(rateHz,first,count);
    const subset=new Map();
    for (const [id,packet] of packets) {
      const offset=24+2*(start-Number(packet.readBigUInt64LE(16)));
      if (offset<24 || offset+frames*2>packet.length)
        throw Error("cast: incomplete native source range");
      const part=Buffer.alloc(24+2*frames);
      packet.copy(part,0,0,12);
      part.writeUInt32LE(frames,12);
      part.writeBigUInt64LE(BigInt(start),16);
      packet.copy(part,24,offset,offset+2*frames);
      subset.set(id,part);
    }
    return renderStems(native,subset,rateHz,first,count,blockSize);
  });
}

function verify(group,{handle,bytes,pin,approved,storedVoiceIds,
    rateHz,startFrame,frameCount,blockSize=257}) {
  if (!matchesStoredCast(handle,pin,approved) ||
      !isDeepStrictEqual(group?.transport,{rateHz,startFrame,frameCount}) ||
      !Number.isSafeInteger(blockSize) || blockSize<1 || blockSize>512 ||
      frameCount>60*rateHz)
    throw Error("cast: invalid native transport binding");
  const packets=joinTransportReceipts(group.windows,bytes,pin,rateHz,startFrame,frameCount,approved);
  if (![2,3].includes(packets.size) || !isDeepStrictEqual(packets,group.packets) ||
      !isDeepStrictEqual(packets,handle.read(rateHz,startFrame,frameCount).packets))
    throw Error("cast: native group differs from reviewed audio");
  const policy=storedVoicePolicy(storedVoiceIds,[...packets.keys()]);
  for (const {receipt} of group.windows) policy.checkReceipt(receipt);

  return {packets,rateHz,startFrame,frameCount,blockSize};
}

function renderStems(native,packets,rateHz,startFrame,frameCount,blockSize) {
  const work=mkdtempSync(join(tmpdir(),"ostf-rate-"));
  try {
    const ids=[...packets.keys()], stems=new Map();
    ids.forEach((id,i)=>writeFileSync(join(work,i+".pcm"),packets.get(id),{flag:"wx"}));
    for (const [slot,id] of ids.entries()) {
      const lanes=ids.map((_,i)=>"1 0 "+Number(i===slot));
      writeFileSync(join(work,"gains.txt"),[startFrame,frameCount,blockSize,...lanes].join(" "));
      const out=join(work,slot+".f32le");
      execFileSync(resolve(native,"host.exe"),[resolve(native,"voice.clap"),"--gain-bus",
        work,String(ids.length),String(rateHz),out],{timeout:30000,windowsHide:true});
      const pcm=readFileSync(out);
      if (pcm.length!==frameCount*4) throw Error("cast: incomplete native stem");
      for (let pos=0;pos<pcm.length;pos+=4)
        if (!Number.isFinite(pcm.readFloatLE(pos))) throw Error("cast: invalid native sample");
      stems.set(id,pcm);
    }
    return {rateHz,startFrame,frameCount,format:"f32le",stems};
  } finally {
    rmSync(work,{recursive:true,force:true});
  }
}
