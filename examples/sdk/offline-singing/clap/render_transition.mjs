// Trusted offline control process. Never invoke from a plug-in audio callback.
import {execFileSync} from "node:child_process";
import {createHash} from "node:crypto";
import {closeSync,fstatSync,mkdirSync,mkdtempSync,openSync,readFileSync,rmSync,writeFileSync} from "node:fs";
import {tmpdir} from "node:os";
import {isAbsolute,join,resolve} from "node:path";
import {pathToFileURL} from "node:url";
import {isDeepStrictEqual} from "node:util";
import {readAuthoredPitchPoint,prepareReviewedCast,saveReviewedCastState,inspectCastState,restoreCastState,readCastState,sourceWindow} from "../cast_receiver.mjs";
import {bindTransitionReports} from "./playback_reports.mjs";

function check(ok,message) {
  if (!ok) throw Error("transition: "+message);
}

function read(path,limit=1048576) {
  const fd=openSync(path,"r");
  try {
    const stat=fstatSync(fd);
    check(stat.isFile() && stat.size<=limit,"invalid file size");
    const data=readFileSync(fd);
    check(data.length===stat.size,"file changed while reading");
    return data;
  } finally { closeSync(fd); }
}

function side(dir,sha256,order) {
  const bytes=read(join(dir,"state.json")),state=readCastState(bytes,sha256);
  const ids=JSON.parse(read(join(dir,"voices.json")));
  check(isDeepStrictEqual(ids,state.voiceOrder),"directory order mismatch");
  const orderedPackets=order.map(id=>{
    const index=ids.indexOf(id);
    check(index>=0,"unknown voice");
    const size=24+2*state.frames;
    const pcm=read(join(dir,index+".pcm"),size);
    check(pcm.length===size && pcm.subarray(0,8).equals(Buffer.from("OSTFPCM1")) &&
          pcm.readUInt32LE(8)===48000 && pcm.readUInt32LE(12)===state.frames &&
          pcm.readBigUInt64LE(16)===BigInt(state.start),"packet extent mismatch");
    return [id,pcm];
  });
  return {bytes,sha256,state,orderedPackets};
}

function encodeLane(points,hz) {
  check(Array.isArray(points) && points.length>0 && points.length<=4096,"invalid gain lane");
  let previous=-1;
  const fields=[points.length];
  for (const point of points) {
    check(Array.isArray(point) && point.length===2,"invalid gain point");
    const [frame,gain]=point;
    check(Number.isSafeInteger(frame) && frame>previous && frame<=2147483647*hz &&
          Number.isFinite(gain) && Number.isFinite(Math.fround(gain)),"invalid gain point");
    previous=frame;
    fields.push(frame,Math.fround(gain));
  }
  return fields.join(" ");
}

function prepare(beforeDir,afterDir,request) {
  return prepareSources(request,order=>[side(beforeDir,request.beforeSha256,order),
    side(afterDir,request.afterSha256,order)]);
}

function prepareSources(request,load) {
  const {format,voiceOrder:order,voiceId,gains,first,frames,block,rateHz,start48,length48,
         beforeSha256,afterSha256}=request;
  check(format==="offline-gain-transition/1" && Array.isArray(order) && [2,3].includes(order.length)
        && new Set(order).size===order.length && order.includes(voiceId),"invalid routing");
  check(gains && !Array.isArray(gains) && Object.keys(gains).length===order.length &&
        order.every(id=>Object.hasOwn(gains,id)),"gain voices mismatch");
  const window=sourceWindow(rateHz,first,frames);
  check(Number.isInteger(block) && block>0 && block<=512 && frames<=60*rateHz,"invalid block or duration");
  const lanes=order.map(id=>encodeLane(gains[id],rateHz)).join("\n")+"\n";
  const [before,after]=load(order);
  // Reuse the same state, routing and packet checks as the diagnostic receiver.
  bindTransitionReports(before,after);
  const a=before.state,b=after.state,end=a.start+a.frames;
  check(window.start>=a.start && window.start+window.frames<=end,"transport outside audio");
  check(Number.isSafeInteger(start48) && Number.isSafeInteger(length48) && length48>=2 &&
        start48>=a.start && start48<=end-length48,"fade outside audio");
  for (const id of order) {
    const same=isDeepStrictEqual(a.cast.voices[id],b.cast.voices[id]);
    if (id===voiceId) check(!same,"unchanged singer");
    else check(same && a.packetSha256[id]===b.packetSha256[id],"other voice changed");
  }
  const slot=order.indexOf(voiceId);
  function part(first,frames) {
    check(first>=request.first && frames>0 && first+frames<=request.first+request.frames,"invalid part");
    const spec=[first,frames,block].join(" ")+"\n"+lanes;
    // Bind effective float32 gains in player order, independent of JSON key order.
    const planSha256=createHash("sha256").update(JSON.stringify([format,beforeSha256,afterSha256,
      order,voiceId,rateHz,start48,length48,spec])).digest("hex");
    function receipt(pcm) {
      check(pcm.length===frames*4,"short bus");
      for (let i=0;i<pcm.length;i+=4) check(Number.isFinite(pcm.readFloatLE(i)),"invalid bus sample");
      return {format:"offline-gain-result/1",beforeSha256,afterSha256,planSha256,
      fromRequestId:a.requestIds[voiceId],toRequestId:b.requestIds[voiceId],block,
      voiceOrder:[...order],voiceId,from:a.cast.voices[voiceId],to:b.cast.voices[voiceId],
      rateHz,first,frames,start48,length48,pcmSha256:createHash("sha256").update(pcm).digest("hex")};
    }
    function render(native) {
      const work=mkdtempSync(join(tmpdir(),"ostf-gain-"));
      try {
        before.orderedPackets.forEach(([,pcm],i)=>writeFileSync(join(work,i+".pcm"),pcm));
        writeFileSync(join(work,"replacement.pcm"),after.orderedPackets[slot][1]);
        writeFileSync(join(work,"transition.txt"),[slot,start48,length48].join(" ")+"\n");
        writeFileSync(join(work,"gains.txt"),spec);
        const file=join(work,"bus.f32le");
        execFileSync(resolve(native,"host.exe"),[resolve(native,"voice.clap"),"--gain-transition",
          work,String(order.length),String(rateHz),file],{stdio:"pipe",windowsHide:true,timeout:120000});
        const pcm=read(file,frames*4);
        return {pcm,receipt:receipt(pcm)};
      } finally { rmSync(work,{recursive:true,force:true}); }
    }
    return {render,receipt};
  }
  return Object.assign(part,{before,after});
}

// Derive identities only from the pinned states. Worker diagnostics carry voice
// IDs, never file paths or replacement bindings. Keep both sides of each use.
function collectMissingBanks(sources,idsBySide) {
  const byDigest=new Map();
  for (const [i,ids] of idsBySide.entries()) {
    const state=sources[i].state;
    for (const voiceId of state.voiceOrder) {
      if (!ids.has(voiceId)) continue;
      const {route,binding}=state.cast.voices[voiceId];
      const bank=binding.voicebank;
      check(bank && typeof bank.sha256==="string" && /^[0-9a-f]{64}$/.test(bank.sha256),
        "missing-bank diagnostic without saved bank");
      if (!byDigest.has(bank.sha256))
        byDigest.set(bank.sha256,{voicebank:structuredClone(bank),uses:[]});
      const entry=byDigest.get(bank.sha256);
      check(isDeepStrictEqual(bank,entry.voicebank),"inconsistent saved bank identity");
      entry.uses.push({side:i?"after":"before",voiceId,route});
    }
  }
  return [...byDigest.values()];
}

function checkedReopenRequest(requestBytes,placement) {
  const {requestSha256}=placement;
  check(Buffer.isBuffer(requestBytes) && requestBytes.length<=1048576 &&
    createHash("sha256").update(requestBytes).digest("hex")===requestSha256,"wrong reopened request");
  const job=JSON.parse(requestBytes);
  check(["rateHz","first","frames","voiceId"].every(k=>job[k]===placement[k]),"wrong reopened placement");
  return job;
}

// Only the trusted host supplies paths and existing --bank arguments.
// Validate the complete selection before returning a new argv for a fresh worker.
function remapBanks(snapshot,registration,locations,refresh=false) {
  const [requestBytes,placement,before,after,score]=snapshot;
  const job=checkedReopenRequest(requestBytes,placement);
  const aliases=new Map(),scoreHash=createHash("sha256").update(score).digest("hex");
  for (const [bytes,pin] of [[before,job.beforeSha256],[after,job.afterSha256]]) {
    const state=readCastState(bytes,pin);
    check(state.cast.sourceSha256===scoreHash,"wrong relocation score");
    for (const id of state.voiceOrder) {
      const {route,binding}=state.cast.voices[id];
      const digest=binding.voicebank?.sha256;
      check(!aliases.has(route) || aliases.get(route)===digest,"conflicting saved route");
      aliases.set(route,digest);
    }
  }
  check(Array.isArray(registration) && registration.length%4===0 &&
    locations instanceof Map && (refresh ? locations.size===0 : locations.size>0),"invalid bank selection");
  const result=registration.slice(),seen=new Set(),applied=new Set();
  for (let i=0;i<result.length;i+=4) {
    const [flag,alias,oldPath,digest]=result.slice(i,i+4);
    check(flag==="--bank" && typeof alias==="string" && alias.trim() && !seen.has(alias) &&
      typeof oldPath==="string" && oldPath && typeof digest==="string" &&
      /^[0-9a-f]{64}$/.test(digest),"invalid bank registration");
    seen.add(alias);
    if (!aliases.has(alias)) continue;
    check(aliases.get(alias)===digest,"registration differs from saved bank");
    if (!locations.has(digest)) continue;
    const path=locations.get(digest);
    check(typeof path==="string" && isAbsolute(path),"expected absolute host bank path");
    if (!applied.has(digest)) {
      check(createHash("sha256").update(read(path,16384)).digest("hex")===digest,
        "relocated bank digest mismatch");
      applied.add(digest);
    }
    result[i+2]=path;
  }
  check(applied.size===locations.size,"unknown bank selection");
  for (const [alias,digest] of aliases)
    if (digest && locations.has(digest)) check(seen.has(alias),"missing bank registration");
  return result;
}

// Placement must come from a successful, independently pinned history reopen.
// Source recovery is optional. Never use it to replace a verified bus on failure.
export function prepareTransitionRecall(requestBytes,placement,beforeBytes,afterBytes,score,hello,ticket) {
  const {pcmSha256}=placement;
  const job=checkedReopenRequest(requestBytes,placement);
  const sources=[beforeBytes,afterBytes].map((input,i)=>{
    const bytes=Buffer.from(input),sha256=i?job.afterSha256:job.beforeSha256;
    const state=readCastState(bytes,sha256);
    const report=inspectCastState(bytes,sha256,score,hello);
    return {bytes,sha256,state,report};
  });
  const diagnostics={before:sources[0].report,after:sources[1].report};
  if (!sources.every(s=>s.report.local)) {
    const missingBanks=collectMissingBanks(sources,sources.map(s=>new Set(
      s.report.voices.filter(v=>v.status==="missing-bank").map(v=>v.voiceId))));
    return {mode:"stored",diagnostics,missingBanks};
  }
  const recalls=sources.map((s,i)=>restoreCastState(s.bytes,s.sha256,score,hello,ticket+i));
  return {mode:"pending",diagnostics,requests:recalls.map(r=>r.request),accept(native,replies) {
    check(Array.isArray(replies) && replies.length===2,"expected two cast replies");
    // A missing bank on the first side must not mask an invalid second reply.
    const absent=[new Set(),new Set()];
    let missing;
    const groups=recalls.map((r,i)=>{
      let packets;
      try {
        packets=r.accept(replies[i]);
      } catch (error) {
        // receiveCast checks protocol and ticket before propagating worker diagnostics.
        const rows=error.diagnostics;
        const ids=sources[i].state.voiceOrder;
        if (Array.isArray(rows) && rows.length && rows.length<=ids.length &&
            rows.every(row=>row?.code===rows[0]?.code && ids.includes(row.voiceId)) &&
            new Set(rows.map(row=>row.voiceId)).size===rows.length) {
          const detail={side:i?"after":"before",voiceIds:rows.map(row=>row.voiceId)};
          if (rows[0].code==="bank-digest-mismatch") error.bankMismatch=detail;
          if (rows[0].code==="missing-bank") {
            error.missingBank=detail;
            absent[i]=new Set(detail.voiceIds);
            missing ??= error;
            return null;
          }
        }
        throw error;
      }
      const orderedPackets=job.voiceOrder.map(id=>[id,packets.get(id)]);
      return {...sources[i],orderedPackets};
    });
    if (missing) {
      missing.missingBank.missingBanks=collectMissingBanks(sources,absent);
      throw missing;
    }
    function render(request) {
      const plan=prepareSources(request,()=>groups);
      return plan(request.first,request.frames).render(native);
    }
    const restored=render(job);
    check(restored.receipt.pcmSha256===pcmSha256,"reopened mix differs");
    return {mode:"editable",pcm:restored.pcm,render({gains=job.gains,start48=job.start48,length48=job.length48}) {
      return render({...job,gains,start48,length48});
    }};
  }};
}

function reviewedSide(saved,pin,score,hello,ticket) {
  const state=readCastState(saved,pin);
  const {castReview,start,frames,...candidate}=restoreCastState(saved,pin,score,hello,ticket).request;
  check(castReview && hello.eventPlan==="singing-region-events/1","expected reviewed event plan");
  candidate.preflight=hello.preflight;
  return {state,start,frames,candidate};
}

// A transition pins two casts. A host can replace one endpoint without
// changing the selected score, its authored pitch or its pronunciation edits.
function singerCandidates(snapshot,hello,ticket,change,timing,edits) {
  const [bytes,placement,before,after,score]=snapshot;
  const job=checkedReopenRequest(bytes,placement);
  const {voiceId,side,current,selection}=change??{};
  const index=["before","after"].indexOf(side);
  check(index>=0 && voiceId===job.voiceId && Object.keys(change).length===4 &&
    selection && Object.keys(selection).length===2 && typeof selection.route==="string" &&
    Object.hasOwn(hello.routes,selection.route) && selection.binding &&
    isDeepStrictEqual(hello.routes[selection.route],selection.binding),"invalid singer selection");
  const sides=[before,after].map((saved,i)=>{
    const pin=i?job.afterSha256:job.beforeSha256;
    const take=edits?.sides[i]??reviewedSide(saved,pin,score,hello,ticket+i);
    check(take.candidate.eventPlan && take.state.boundaryMoves!==null,"expected reviewed event plan");
    const old=take.state.cast.voices[voiceId];
    if (i===index) {
      check(isDeepStrictEqual(current,old),"stale singer selection");
      take.candidate.cast=structuredClone(take.candidate.cast);
      take.candidate.cast.voices[voiceId]=structuredClone(selection);
    }
    check(!isDeepStrictEqual(old.binding,selection.binding),"unchanged or duplicate singer");
    return take;
  });
  // Musical edits affect both endpoints. Only the selected endpoint also
  // permits a different packet for the singer's voice.
  return {timing,touched:new Set(),...edits,job,sides,singerSide:index};
}

// Override authored points in reviewed v2 casts, preserving the score's
// expectedCents and every unrelated point. Never rewrite the source score.
function pitchCandidates(snapshot,hello,ticket,changes) {
  const [bytes,placement,before,after,score]=snapshot;
  const job=checkedReopenRequest(bytes,placement);
  check(hello.pitchBatch==="clip-point-cents/2" && Array.isArray(changes) &&
    changes.length>=1 && changes.length<=64,"expected pitch batch");
  const ids=new Set(),touched=new Set(),document=JSON.parse(score);
  const key=p=>JSON.stringify([p.voiceId,p.clipId,p.noteId,p.curveId,p.at]);
  for (const change of changes) {
    check(change && Object.keys(change).length===7 && job.voiceOrder.includes(change.voiceId) &&
      [change.clipId,change.noteId,change.curveId].every(id=>typeof id==="string" && id.length) &&
      Number.isSafeInteger(change.at) && change.at>=0 && Number.isFinite(change.currentCents) &&
      (Object.hasOwn(change,"reset") ? change.reset===true && !Object.hasOwn(change,"cents") :
        Number.isFinite(change.cents) && Math.abs(change.cents)<=2400 && change.cents!==change.currentCents) &&
      !ids.has(key(change)),"invalid pitch change");
    ids.add(key(change));
    touched.add(change.voiceId);
  }
  const sides=[before,after].map((saved,i)=>{
    const pin=i?job.afterSha256:job.beforeSha256;
    const {state,start,frames,candidate}=reviewedSide(saved,pin,score,hello,ticket+i);
    candidate.eventPlan ??= {format:hello.eventPlan};
    const edit=candidate.eventPlan.pitchEdit ?? {version:2,sourceSha256:state.cast.sourceSha256,points:[]};
    check(edit.version===2,"expected reviewed pitch overrides");
    const pending=new Map(edit.points.map(point=>[key(point),point]));
    for (const change of changes) {
      const identity=key(change),point=pending.get(identity);
      const authored=readAuthoredPitchPoint(document,change);
      check(authored && (point?.cents??authored.value)===change.currentCents,"stale or unknown pitch point");
      if (change.reset===true) {
        check(point,"no pitch override to reset");
        pending.delete(identity);
      } else {
        check(authored.value!==change.cents,"use reset to remove an override");
        if (point) point.cents=change.cents;
        else {
          const {currentCents,...row}=change;
          pending.set(identity,{...row,expectedCents:currentCents});
        }
      }
    }
    check(pending.size<=64,"too many pitch overrides");
    if (pending.size) candidate.eventPlan.pitchEdit={...edit,points:[...pending.values()]};
    else delete candidate.eventPlan.pitchEdit;
    return {candidate,state,start,frames};
  });
  return {job,sides,touched};
}

// Compare each singer against its own recalled performance. Pitch segments
// can change, but the note binding and clipped PCM interval must stay fixed.
function voiceTiming(reply) {
  return Object.fromEntries(Object.entries(reply.voices).map(([id,voice])=>[id,
    (voice.events??[]).map(({eventId,unitId,symbol,alphabet,requestedIPA,sourceNoteId,resolvedNoteId,
      noteMidi,startFrame,endFrame,noteOffsetFrames,noteEndFrame,offsetFrames,frameCount})=>
      ({eventId,unitId,symbol,alphabet,requestedIPA,sourceNoteId,resolvedNoteId,
        noteMidi,startFrame,endFrame,noteOffsetFrames,noteEndFrame,offsetFrames,frameCount}))]));
}

// The editor addresses the audible boundary. The worker always needs the
// original score position, including on the second drag of the same handle.
function boundaryCandidates(snapshot,hello,ticket,move,timing,pitch) {
  const [bytes,placement,before,after,score]=snapshot;
  const job=checkedReopenRequest(bytes,placement);
  const edits=Array.isArray(move)?move:[move];
  check(edits.length>=1 && edits.length<=64,"invalid boundary batch");
  const key=m=>JSON.stringify([m.voiceId,m.left,m.right]);
  const keys=new Set(),touched=new Set(pitch?.touched);
  for (const row of edits) {
    const {voiceId,left,right,currentFrame,toFrame}=row??{};
    check(row && Object.keys(row).length===5 && job.voiceOrder.includes(voiceId) &&
      [left,right].every(id=>typeof id==="string" && id.length) && left!==right &&
      [currentFrame,toFrame].every(Number.isSafeInteger) && currentFrame!==toFrame &&
      !keys.has(key(row)),"invalid boundary edit");
    keys.add(key(row));
    touched.add(voiceId);
  }
  const matches=m=>keys.has(key(m));
  const expected=structuredClone(timing);
  const sides=[before,after].map((saved,i)=>{
    const pin=i?job.afterSha256:job.beforeSha256;
    const {state,start,frames,candidate}=pitch?.sides[i]??reviewedSide(saved,pin,score,hello,ticket+i);
    check(state.boundaryMoves!==null && candidate.eventPlan,"expected reviewed event plan");
    const moves=candidate.eventPlan.moves??[];
    // Read all handles from the same revision. Adjacent handles may move
    // beyond each other's old positions as long as the final span is positive.
    for (const row of edits) {
      const {voiceId,left,right,currentFrame,toFrame}=row;
      const events=expected[i][voiceId];
      const index=events.findIndex(e=>e.eventId===left);
      const a=events[index],b=events[index+1];
      check(a && b?.eventId===right && a.endFrame===currentFrame && b.startFrame===currentFrame &&
        toFrame>start && toFrame<start+frames,"stale or invalid phoneme boundary");
      const delta=toFrame-currentFrame;
      a.endFrame=toFrame;
      a.frameCount+=delta;
      b.startFrame=toFrame;
      b.noteOffsetFrames+=delta;
      b.offsetFrames+=delta;
      b.frameCount-=delta;
      const previous=moves.find(m=>key(m)===key(row));
      const fromFrame=previous?.fromFrame??currentFrame;
      if (fromFrame===toFrame) moves.splice(moves.indexOf(previous),1);
      else if (previous) previous.toFrame=toFrame;
      else moves.push({voiceId,left,right,fromFrame,toFrame});
    }
    for (const id of touched) check(expected[i][id].every(e=>e.frameCount>0 && e.startFrame<e.endFrame),
      "collapsed phoneme boundary");
    if (moves.length) candidate.eventPlan.moves=moves;
    else delete candidate.eventPlan.moves;
    return {candidate,state,start,frames};
  });
  return {job,sides,touched,timing:expected,matches,combined:!!pitch};
}

async function renderEditPreview(plan,ticket,native,exchange,ensureCurrent) {
  const {job,sides,touched}=plan;
  const send=async requests=>{
    const replies=await exchange(structuredClone(requests));
    ensureCurrent();
    check(Array.isArray(replies) && replies.length===2,plan.matches ? "expected paired boundary replies" : "expected paired pitch replies");
    return replies;
  };
  const reviews=await send(sides.map(s=>s.candidate));
  const takes=sides.map(({candidate,state,start,frames},i)=>
    prepareReviewedCast(candidate,reviews[i],state.voiceOrder,ticket+2+i,start,frames));
  const replies=await send(takes.map(t=>t.request));
  const groups=takes.map((take,i)=>{
    const old=sides[i].state;
    const packets=take.accept(replies[i]);
    const timing=voiceTiming(replies[i]);
    // Reviewed /4 renders without an event plan have no timing baseline.
    check((old.boundaryMoves===null || isDeepStrictEqual(plan.timing[i],timing)) &&
      (plan.matches ? isDeepStrictEqual(old.boundaryMoves.filter(m=>!plan.matches(m)),
        replies[i].eventPlan.moves.filter(m=>!plan.matches(m))) :
        isDeepStrictEqual(old.boundaryMoves??[],replies[i].eventPlan.moves)),"changed phoneme timing");
    const saved=saveReviewedCastState(take.request,replies[i],old.voiceOrder);
    const state=readCastState(saved.bytes,saved.sha256);
    if (plan.singerSide!==undefined) check(isDeepStrictEqual(state.cast.voices,
      sides[i].candidate.cast.voices),"changed singer during edit");
    if (plan.combined) check(isDeepStrictEqual(sides[i].candidate.eventPlan.pitchEdit,state.pitchEdit),
      "changed pitch during combined edit");
    else if (plan.matches || plan.singerSide!==undefined) check(isDeepStrictEqual(old.pitchEdit,state.pitchEdit) &&
      isDeepStrictEqual(old.pitchReceipt,state.pitchReceipt),"changed pitch during boundary edit");
    for (const id of old.voiceOrder) {
      if (!touched.has(id) && !(plan.singerSide===i && id===job.voiceId))
        check(state.packetSha256[id]===old.packetSha256[id],"unexpected stem change");
    }
    return {...saved,state,packets,timing,orderedPackets:job.voiceOrder.map(id=>[id,packets.get(id)])};
  });
  const request={...job,beforeSha256:groups[0].sha256,afterSha256:groups[1].sha256};
  const mix=prepareSources(request,()=>groups)(job.first,job.frames).render(native);
  const output=({bytes,sha256,packets,timing})=>({bytes,sha256,packets,timing});
  // Freeze metadata before exposing mutable preview objects. Verify the audio
  // again on save, without retaining a second full-length PCM buffer.
  const encode=value=>Buffer.from(JSON.stringify(value)+"\n");
  const digest=data=>createHash("sha256").update(data).digest("hex");
  const raw=encode(mix.receipt),requestBytes=encode(request);
  const pins=encode([digest(raw)]),pcmSha256=mix.receipt.pcmSha256;
  const states=groups.map(g=>Buffer.from(g.bytes));
  function save(directory) {
    ensureCurrent();
    check(digest(mix.pcm)===pcmSha256,"preview PCM changed");
    check(requestBytes.length<=1048576 && raw.length<=1048576,"preview metadata too large");
    writeParts(directory,[{raw,pcm:mix.pcm}]);
    for (const [name,data] of [["before",states[0]],["after",states[1]],["request",requestBytes],["pins",pins]])
      writeFileSync(join(directory,name+".json"),data,{flag:"wx"});
    return {requestSha256:digest(requestBytes),pinsSha256:digest(pins),pcmSha256};
  }
  return {...mix,request,before:output(groups[0]),after:output(groups[1]),save};
}

// Host calls disconnect before a worker restart, even when its greeting fails.
// Keep the verified WAV outside this controller for every non-editable state.
export function createTransitionRecallController(requestBytes,placement,beforeBytes,afterBytes,score) {
  let snapshot=[Buffer.from(requestBytes),structuredClone(placement),Buffer.from(beforeBytes),
    Buffer.from(afterBytes),Buffer.from(score)];
  let active,timing,mode="stored",lastTicket=0,editEpoch=0;
  let latest,recalling,workerClosed=Promise.resolve(),generation=0;
  function disconnect() {
    generation++;
    active=timing=undefined;
    mode="stored";
    const previous=recalling;
    recalling=undefined;
    latest?.abort();
    previous?.abort();
  }
  // Select another independently verified history entry for this same score.
  // Validate before retiring either the pending worker or the live editor.
  function checkedRevision(bytes,receipt,a,b,pcm) {
    const candidate=[Buffer.from(bytes),structuredClone(receipt),Buffer.from(a),Buffer.from(b),snapshot[4]];
    const job=checkedReopenRequest(candidate[0],candidate[1]);
    const digest=createHash("sha256").update(snapshot[4]).digest("hex");
    for (const [state,pin] of [[candidate[2],job.beforeSha256],[candidate[3],job.afterSha256]])
      check(readCastState(state,pin).cast.sourceSha256===digest,"wrong revision score");
    check(Buffer.isBuffer(pcm) && pcm.length===job.frames*4 &&
      createHash("sha256").update(pcm).digest("hex")===candidate[1].pcmSha256,"wrong revision PCM");
    return {candidate,job};
  }
  function adoptRevision(candidate) {
    snapshot=candidate;
    editEpoch++;
    disconnect();
  }
  function selectRevision(bytes,receipt,a,b,pcm) {
    adoptRevision(checkedRevision(bytes,receipt,a,b,pcm).candidate);
  }
  // A host restoring history can await retirement of a latest-preview worker
  // before opening another process. Never return audio for a superseded entry.
  async function selectRevisionAndWait(bytes,receipt,a,b,pcm) {
    const {candidate,job}=checkedRevision(bytes,receipt,a,b,pcm);
    const audio=Buffer.from(pcm),closing=workerClosed,expected=generation+1;
    adoptRevision(candidate);
    const retired=await closing;
    check(snapshot===candidate && generation===expected && mode==="stored","stale revision selection");
    if (retired?.error) throw retired.error;
    // Preserve verified mix bytes separately from caller-owned buffers.
    // This reader remains usable while a bank is missing or reconnecting.
    function readFrames(first,frames) {
      check(snapshot===candidate,"stale stored mix");
      check(Number.isSafeInteger(first) && Number.isSafeInteger(frames) && frames>0 &&
        first>=job.first && first-job.first<=job.frames-frames,"outside stored mix");
      const offset=(first-job.first)*4;
      return Buffer.from(audio.subarray(offset,offset+frames*4));
    }
    function playback() {
      return {mode:"stored",rateHz:job.rateHz,first:job.first,frames:job.frames,
        pcm:Buffer.from(audio),readFrames,recall,bankRecovery};
    }
    // A host may queue an already resolved result for a later UI turn.
    // Check the controller's reservation, not mutable result properties.
    function delivered(ticket,result) {
      const selected=generation;
      return {...result,recallTicket:ticket,isCurrent:()=>snapshot===candidate &&
        generation===selected && lastTicket===ticket+1};
    }
    // A relocation session belongs to one verified history entry. Keep paths
    // in host memory only and commit each step after the worker closes cleanly.
    function bankRecovery(registration) {
      check(snapshot===candidate && Array.isArray(registration),"invalid bank recovery");
      let accepted=registration.slice(),closing,ownedSignal;
      const pending=new Set();
      function close() {
        if (closing) return closing;
        // Publish the barrier before abort listeners can re-enter the host.
        closing=Promise.all([...pending]).then(results=>{
          const errors=results.filter(result=>result.failed).map(result=>result.error);
          if (errors.length) throw new AggregateError(errors,"bank worker cleanup failed");
        });
        if (ownedSignal && recalling?.signal===ownedSignal) disconnect();
        return closing;
      }
      async function resolveBanks(...args) {
        check(snapshot===candidate,"stale stored mix");
        check(!closing,"closed bank recovery");
        // Register before reserve() or the launcher can call close() synchronously.
        let finish;
        const done=new Promise(resolve=>{finish=resolve;});
        pending.add(done);
        const cleanup={failed:false};
        try {
          return await runBanks(...args,error=>{cleanup.failed=true;cleanup.error=error;});
        } finally {
          pending.delete(done);
          finish(cleanup);
        }
      }
      async function runBanks(locations,ticket,native,startWorker,refresh,cleanupFailed) {
        check(typeof startWorker==="function","expected worker launcher");
        let proposed;
        const result=await reconnectRegistered(accepted,locations,ticket,native,(args,signal)=>{
          ownedSignal=signal;
          if (closing) {
            disconnect();
            throw Error("closed bank recovery");
          }
          proposed=args.slice();
          return startWorker(args,signal);
        },refresh,cleanupFailed);
        check(snapshot===candidate && lastTicket===ticket+1 && mode===result.mode,"stale bank recovery");
        if (result.mode==="stored" && result.diagnostics) requirePinnedBanks(result);
        accepted=proposed;
        if (result.mode==="editable") return delivered(ticket,result);
        return delivered(ticket,{...playback(),phase:result.diagnostics?"hello":"render",
          missingBanks:result.missingBanks});
      }
      return {
        close,
        restore:(locations,ticket,native,startWorker)=>resolveBanks(locations,ticket,native,startWorker,false),
        refresh:(ticket,native,startWorker)=>resolveBanks(new Map(),ticket,native,startWorker,true),
        registration() {
          check(snapshot===candidate,"stale stored mix");
          return accepted.slice();
        }
      };
    }
    // Never combine a newly rendered endpoint with half of the saved mix.
    // Only a missing pinned bank qualifies for this automatic fallback.
    async function recall(hello,ticket,native,exchange) {
      check(snapshot===candidate,"stale stored mix");
      check(typeof exchange==="function","expected recall exchange");
      const attempt=beginRecall(hello,ticket,true);
      if (attempt.mode==="stored")
        return delivered(ticket,{...playback(),phase:"hello",missingBanks:attempt.missingBanks});
      const pending=active,controller=new AbortController();
      const {signal}=controller;
      recalling=controller;
      let cancel;
      const interrupted=new Promise((_,reject)=>{
        cancel=()=>reject(signal.reason);
        signal.addEventListener("abort",cancel,{once:true});
      });
      try {
        // Match worker.exchange's optional controls argument. A host callback
        // may ignore cancellation, so retire the wait independently as well.
        const response=Promise.resolve().then(()=>{
          signal.throwIfAborted();
          return exchange(structuredClone(attempt.requests),undefined,{signal});
        });
        const replies=await Promise.race([response,interrupted]);
        signal.throwIfAborted();
        recalling=undefined;
        const result=attempt.acceptOrKeep(native,replies);
        if (result.mode==="editable") return delivered(ticket,result);
        return delivered(ticket,{...playback(),phase:"render",missingBanks:result.missingBanks});
      } catch (error) {
        if (recalling===controller) recalling=undefined;
        if (active===pending) disconnect();
        throw error;
      } finally {
        signal.removeEventListener("abort",cancel);
      }
    }
    return playback();
  }
  function checkTicket(ticket) {
    check(Number.isSafeInteger(ticket) && ticket>lastTicket && Number.isSafeInteger(ticket+1),
      "expected fresh recall tickets");
  }
  function reserve(ticket) {
    checkTicket(ticket);
    // Abort listeners run synchronously and can select a newer take or issue
    // another request. Never overwrite their reservation when we unwind.
    const expected=generation+1;
    lastTicket=ticket+1;
    disconnect();
    if (generation!==expected) throw new DOMException("superseded recall","AbortError");
  }
  function requirePinnedBanks(attempt) {
    const reports=Object.values(attempt.diagnostics);
    if (!attempt.missingBanks.length || reports.some(report=>report.voices.some(
      row=>row.status!=="available" && row.status!=="missing-bank")))
      throw Object.assign(Error("transition: incompatible stored cast"),{diagnostics:attempt.diagnostics});
  }
  function beginRecall(hello,ticket,requirePinned) {
    checkTicket(ticket);
    const attempt=prepareTransitionRecall(...snapshot,hello,ticket);
    if (requirePinned && attempt.mode==="stored") requirePinnedBanks(attempt);
    reserve(ticket);
    return track(attempt);
  }
  function connect(hello,ticket) {
    return beginRecall(hello,ticket,false);
  }
  function track(attempt) {
    if (attempt.mode==="stored") return attempt;
    active=attempt;
    mode="pending";
    function accept(native,replies) {
      check(active===attempt && mode==="pending","stale recall");
      disconnect();
      const session=attempt.accept(native,replies);
      timing=replies.map(voiceTiming);
      active=session;
      mode="editable";
      return {...session,render(edit) {
        check(active===session,"stale edit session");
        return session.render(edit);
      }};
    }
    return {...attempt,accept,acceptOrKeep(native,replies) {
      try {
        return accept(native,replies);
      } catch (error) {
        if (!error.missingBank) throw error;
        return {mode:"stored",...error.missingBank};
      }
    }};
  }
  async function reconnectBanks(registration,locations,ticket,native,startWorker) {
    return reconnectRegistered(registration,locations,ticket,native,startWorker,false);
  }
  async function reconnectRegistered(registration,locations,ticket,native,startWorker,refresh,cleanupFailed) {
    // Validate before interrupting a working session or reserving tickets.
    const args=remapBanks(snapshot,registration,locations,refresh);
    check(typeof startWorker==="function","expected worker launcher");
    reserve(ticket);
    const launch={};
    active=launch;
    mode="pending";
    // Only the recovery launcher accepts a startup signal. Keep the original
    // reconnectBanks callback and exchange argument counts unchanged.
    const controller=cleanupFailed ? new AbortController() : undefined;
    if (controller) recalling=controller;
    let attempt,replies;
    const selected=snapshot;
    try {
      const worker=await (controller ? startWorker(args,controller.signal) : startWorker(args));
      try {
        check(active===launch,"stale bank launch");
        attempt=prepareTransitionRecall(...selected,worker.hello,ticket);
        if (attempt.mode==="pending") {
          check(active===launch,"stale bank launch");
          replies=await (controller
            ? worker.exchange(attempt.requests,undefined,{signal:controller.signal})
            : worker.exchange(attempt.requests));
        }
      } finally {
        try { await worker.close(); }
        catch (error) {
          cleanupFailed?.(error);
          throw error;
        }
      }
      check(active===launch,"stale bank launch");
      if (recalling===controller) recalling=undefined;
    } catch (error) {
      if (recalling===controller) recalling=undefined;
      if (active!==launch) {
        throw Object.assign(Error("transition: stale bank launch",{cause:error}),{code:"OSTF_STALE_RECALL"});
      }
      disconnect();
      throw error;
    }
    disconnect();
    if (attempt.mode==="stored") return attempt;
    return track(attempt).acceptOrKeep(native,replies);
  }
  async function previewEdit(hello,ticket,changes,native,exchange,kind,replace=false,options={}) {
    check(mode==="editable" && typeof exchange==="function","expected editable session");
    check(options && typeof options==="object" && !Array.isArray(options) &&
      Object.keys(options).every(k=>k==="retryTransport" && typeof options[k]==="boolean"),
      "invalid preview options");
    const retry=Object.hasOwn(options,"retryTransport") && options.retryTransport;
    const endTicket=ticket+(retry?7:3);
    check(Number.isSafeInteger(ticket) && ticket>lastTicket && Number.isSafeInteger(endTicket),
      "expected "+(retry?"eight":"four")+" fresh "+kind+" tickets");
    let plan;
    if (kind==="combined") {
      const fields=Object.keys(changes??{});
      const singer=fields.includes("singer"),points=fields.includes("pitch"),moves=fields.includes("boundaries");
      check(fields.length>=2 && fields.every(k=>["singer","pitch","boundaries"].includes(k)) &&
        (!points || Array.isArray(changes.pitch)) && (!moves || Array.isArray(changes.boundaries)),
        "expected combined edits");
      // Build one pair of candidates from the selected revision. Validate all
      // changes before replacing a playing preview or reserving any tickets.
      const pitch=points ? pitchCandidates(snapshot,hello,ticket,changes.pitch) : undefined;
      plan=moves ? boundaryCandidates(snapshot,hello,ticket,changes.boundaries,timing,pitch) :
        {...pitch,timing,combined:true};
      if (singer) plan=singerCandidates(snapshot,hello,ticket,changes.singer,timing,plan);
    } else if (kind==="boundary") plan=boundaryCandidates(snapshot,hello,ticket,changes,timing);
    else if (kind==="singer") plan=singerCandidates(snapshot,hello,ticket,changes,timing);
    else plan={...pitchCandidates(snapshot,hello,ticket,changes),timing};
    const editor=active;
    lastTicket=endTicket;
    editEpoch++;
    const ensureCurrent=()=>check(active===editor && lastTicket===endTicket,"stale "+kind+" preview");
    if (replace) return renderLatest(plan,ticket,native,exchange,hello,ensureCurrent,retry);
    latest?.abort();
    ensureCurrent();
    return renderEditPreview(plan,ticket,native,exchange,ensureCurrent);
  }
  // Only validated edits take the slot. Wait for the previous dedicated
  // worker to close, skipping any revisions replaced while waiting.
  async function renderLatest(plan,ticket,native,launch,hello,ensureCurrent,retry) {
    const previous=latest,prior=workerClosed,controller=new AbortController();
    const greeting=structuredClone(hello);
    const {signal}=controller;
    let release,cleanup;
    workerClosed=new Promise(resolve=>{ release=resolve; });
    latest=controller;
    previous?.abort();
    try {
      cleanup=await prior;
      signal.throwIfAborted();
      if (cleanup?.error) throw cleanup.error;
      for (let attempt=0; ; attempt++) {
        const worker=await launch(signal);
        let lost=false;
        try {
          signal.throwIfAborted();
          check(isDeepStrictEqual(worker.hello,greeting),"changed preview worker greeting");
          const send=async jobs=>{
            try { return await worker.exchange(jobs,undefined,{signal}); }
            catch (error) {
              lost=error?.code==="OSTF_TRANSPORT_LOST" && error.name!=="AbortError";
              throw error;
            }
          };
          // A replacement gets a new review and both renders. No partial
          // packets, worker receipts or old tickets cross the restart.
          const first=ticket+4*attempt;
          const sides=plan.sides.map((side,i)=>({...side,candidate:{...side.candidate,ticket:first+i}}));
          return await renderEditPreview({...plan,sides},first,native,send,ensureCurrent);
        } catch (error) {
          if (!retry || attempt!==0 || !lost) throw error;
        } finally {
          try { await worker.close(); }
          catch (error) { cleanup={error}; throw error; }
          signal.throwIfAborted();
          ensureCurrent();
        }
      }
    } catch (error) {
      signal.throwIfAborted();
      throw error;
    } finally {
      if (latest===controller) latest=undefined;
      if (cleanup && !latest) workerClosed=Promise.resolve();
      release(cleanup);
    }
  }
  // Keep only the host edit, never a partially returned pair of PCM packets.
  // A new connection may replay the edit only against the same selected take.
  function prepareCombined(changes) {
    check(mode==="editable","expected editable session");
    const draft=structuredClone(changes);
    let epoch=editEpoch,status="ready";
    const current=()=>epoch===editEpoch;
    async function run(hello,ticket,native,exchange) {
      check(current(),"stale combined draft");
      check(status==="ready" || status==="retryable","combined draft unavailable");
      check(mode==="editable" && typeof exchange==="function","expected editable session");
      check(Number.isSafeInteger(ticket) && ticket>lastTicket && Number.isSafeInteger(ticket+3),
        "expected four fresh combined tickets");
      const retry=status==="retryable";
      status="running";
      let transportFailure=false,dispatched=false;
      try {
        const result=await previewEdit(hello,ticket,draft,native,async jobs=>{
          // The first dispatch follows validation and reserves the edit epoch.
          if (!dispatched) {
            dispatched=true;
            epoch=editEpoch;
          }
          try { return await exchange(jobs); }
          catch (error) {
            transportFailure=error?.code==="OSTF_TRANSPORT_LOST" && error.name!=="AbortError";
            throw error;
          }
        },"combined");
        check(current(),"stale combined draft");
        status="done";
        return result;
      } catch (error) {
        status=transportFailure && !retry && current() ? "retryable" : "failed";
        throw error;
      }
    }
    return {run,get status() { return current()?status:"stale"; }};
  }
  return {connect,disconnect,reconnectBanks,selectRevision,selectRevisionAndWait,prepareCombined,
    previewPitch:(hello,ticket,changes,native,exchange)=>previewEdit(hello,ticket,changes,native,exchange,"pitch"),
    previewBoundary:(hello,ticket,move,native,exchange)=>previewEdit(hello,ticket,move,native,exchange,"boundary"),
    latestSinger:(hello,ticket,change,native,launch)=>previewEdit(hello,ticket,change,native,launch,"singer",true),
    latestCombined:(hello,ticket,changes,native,launch,options)=>previewEdit(hello,ticket,changes,native,launch,"combined",true,options),
    previewCombined:(hello,ticket,changes,native,exchange)=>previewEdit(hello,ticket,changes,native,exchange,"combined"),
    get mode() { return mode; },
    remapBanks:(registration,locations)=>remapBanks(snapshot,registration,locations)};
}

export function renderTransition(native,beforeDir,afterDir,request) {
  return prepare(beforeDir,afterDir,request)(request.first,request.frames).render(native);
}

// Cuts are absolute host-frame boundaries strictly inside the requested span.
export function renderParts(native,before,after,request,cuts,directory) {
  const {first,frames,rateHz}=request;
  sourceWindow(rateHz,first,frames);
  check(frames<=60*rateHz && Array.isArray(cuts) && cuts.length<=63,"invalid split size");
  const end=first+frames;
  let cursor=first;
  for (const cut of cuts) {
    check(Number.isSafeInteger(cut) && cut>cursor && cut<end,"invalid split boundary");
    cursor=cut;
  }
  // Keep the bounded audio in memory until all native renders have succeeded.
  const plan=prepare(before,after,request);
  cursor=first;
  const parts=[...cuts,end].map(stop=>{
    const {pcm,receipt}=plan(cursor,stop-cursor).render(native);
    cursor=stop;
    return {pcm,raw:Buffer.from(JSON.stringify(receipt)+"\n")};
  });
  return writeParts(directory,parts);
}

function writeParts(directory,parts) {
  mkdirSync(directory);
  return parts.map(({pcm,raw},i)=>{
    writeFileSync(join(directory,i+".json"),raw,{flag:"wx"});
    writeFileSync(join(directory,i+".f32le"),pcm,{flag:"wx"});
    return createHash("sha256").update(raw).digest("hex");
  });
}

// Include the neighbors that control interpolation at each edge. An exact
// control point needs no neighbor on its outer side. Hold the first/last
// gain outside the lane. Compare float32 inputs, not JSON spelling.
function dependencies(points,first,last) {
  let left=0,right=points.length-1;
  while (left<right && points[left+1][0]<=first) left++;
  while (right>left && points[right-1][0]>=last) right--;
  return points.slice(left,right+1).map(([t,x])=>[t,Math.fround(x) || 0]);
}

// Offline gain edits only. Verify the entire previous transfer before the
// first native call. Unchanged audio receives a receipt for the new plan.
export function editGainParts(native,before,after,previous,edited,source,pins,destination) {
  const {gains:oldGains,...oldContext}=previous;
  const {gains:newGains,...newContext}=edited;
  check(isDeepStrictEqual(oldContext,newContext),"only gain edits supported");
  const oldPlan=prepare(before,after,previous),newPlan=prepare(before,after,edited);
  return editParts(native,previous,source,pins,destination,oldPlan,newPlan,(first,frames)=>
    previous.voiceOrder.every(id=>isDeepStrictEqual(
      dependencies(oldGains[id],first,first+frames-1),dependencies(newGains[id],first,first+frames-1))));
}

export function editFadeParts(native,before,after,previous,edited,source,pins,destination) {
  const {start48:a,length48:n,...context}=previous;
  const {start48:b,length48:m,...next}=edited;
  check(isDeepStrictEqual(context,next),"only fade edits supported");
  const oldPlan=prepare(before,after,previous),newPlan=prepare(before,after,edited);
  return editParts(native,previous,source,pins,destination,oldPlan,newPlan,fadeReuse(previous,edited));
}

function fadeReuse({start48:a,length48:n,rateHz},{start48:b,length48:m}) {
  // Whole parts outside both fades must use the same endpoint.
  const hz=BigInt(rateHz);
  const begin=BigInt(Math.min(a,b))*hz;
  const end=BigInt(Math.max(a+n-1,b+m-1))*hz;
  return (first,frames)=>(a===b && n===m) ||
    BigInt(first+frames-1)*48000n<=begin || BigInt(first)*48000n>=end;
}

export function editSingerParts(native,oldBefore,oldAfter,newBefore,newAfter,previous,edited,source,pins,destination) {
  const {beforeSha256:a,afterSha256:b,...context}=previous;
  const {beforeSha256:c,afterSha256:d,...next}=edited;
  check(isDeepStrictEqual(context,next),"only singer edits supported");
  return editMixParts(native,oldBefore,oldAfter,newBefore,newAfter,previous,edited,source,pins,destination);
}

// Coalesce a singer replacement with gain and fade changes before rendering.
// Evaluate fade changes first so singer dependencies can use the new clock.
export function editMixParts(native,oldBefore,oldAfter,newBefore,newAfter,previous,edited,source,pins,destination) {
  const {beforeSha256:a,afterSha256:b,gains:oldGains,start48:oldStart,length48:oldLength,...oldContext}=previous;
  const {beforeSha256:c,afterSha256:d,gains:newGains,start48,length48,...context}=edited;
  check(isDeepStrictEqual(oldContext,context),"routing or transport changed");
  const oldPlan=prepare(oldBefore,oldAfter,previous),newPlan=prepare(newBefore,newAfter,edited);
  const {voiceOrder,voiceId,rateHz}=context;
  const sameFade=fadeReuse(previous,edited);
  const slot=voiceOrder.indexOf(voiceId);
  let changed=false;
  for (const side of ["before","after"]) {
    const x=oldPlan[side].state,y=newPlan[side].state;
    check(x.cast.sourceSha256===y.cast.sourceSha256 && x.start===y.start && x.frames===y.frames,
      "score or extent changed");
    for (const id of voiceOrder) {
      const same=isDeepStrictEqual(x.cast.voices[id],y.cast.voices[id]);
      if (id===voiceId) changed ||= !same;
      else check(same && x.packetSha256[id]===y.packetSha256[id],"retained voice changed");
    }
  }
  check(changed,"no singer edit");
  // Match VoiceFade's strict inequalities, including non-integral host positions.
  const hz=BigInt(rateHz);
  const incomingFirst=Number(BigInt(start48)*hz/48000n)+1;
  const outgoingEnd=Number((BigInt(start48+length48-1)*hz+47999n)/48000n);
  function sameAudio(side,first,end) {
    if (first>=end) return true;
    const {start,frames}=sourceWindow(rateHz,first,end-first);
    const offset=24+2*(start-oldPlan[side].state.start);
    const slice=plan=>plan[side].orderedPackets[slot][1].subarray(offset,offset+2*frames);
    return slice(oldPlan).equals(slice(newPlan));
  }
  return editParts(native,previous,source,pins,destination,oldPlan,newPlan,(first,frames)=>
    sameFade(first,frames) && voiceOrder.every(id=>isDeepStrictEqual(
      dependencies(oldGains[id],first,first+frames-1),dependencies(newGains[id],first,first+frames-1))) &&
    (a===c || sameAudio("before",first,Math.min(first+frames,outgoingEnd))) &&
    (b===d || sameAudio("after",Math.max(first,incomingFirst),first+frames)));
}

function editParts(native,previous,source,pins,destination,oldPlan,newPlan,canReuse) {
  check(Array.isArray(pins) && pins.length>=1 && pins.length<=64,"invalid receipt count");
  let cursor=previous.first;
  const end=cursor+previous.frames;
  const verified=pins.map((pin,i)=>{
    const raw=read(join(source,i+".json"));
    check(createHash("sha256").update(raw).digest("hex")===pin,"unapproved receipt");
    const row=JSON.parse(raw);
    const {first,frames}=row;
    check(first===cursor && Number.isSafeInteger(frames) && frames>0 && frames<=end-cursor,
      "discontinuous transfer");
    const pcm=read(join(source,i+".f32le"),frames*4);
    check(isDeepStrictEqual(oldPlan(first,frames).receipt(pcm),row),"previous plan or audio mismatch");
    cursor+=frames;
    const reuse=canReuse(first,frames);
    return {first,frames,pcm,reuse};
  });
  check(cursor===end,"incomplete transfer");
  const parts=verified.map(({first,frames,pcm,reuse})=>{
    const plan=newPlan(first,frames);
    const result=reuse ? {pcm,receipt:plan.receipt(pcm)} : plan.render(native);
    return {pcm:result.pcm,raw:Buffer.from(JSON.stringify(result.receipt)+"\n")};
  });
  const updated=writeParts(destination,parts);
  const decisions=verified.map(({first,frames,reuse})=>({first,frames,mode:reuse?"reuse":"render"}));
  writeFileSync(join(destination,"reuse.json"),JSON.stringify(decisions),{flag:"wx"});
  return updated;
}

if (process.argv[1] && import.meta.url===pathToFileURL(process.argv[1]).href) {
  try {
    if (["--edit-singer","--edit-mix"].includes(process.argv[2])) {
      const edit=process.argv[2]==="--edit-mix"?editMixParts:editSingerParts;
      check(process.argv.length===13,"expected --edit-singer or --edit-mix NATIVE OLD_BEFORE OLD_AFTER NEW_BEFORE NEW_AFTER OLD.json NEW.json PARTS PINS.json NEW_DIR");
      const [native,a,b,c,d,oldPath,newPath,source,list,dir]=process.argv.slice(3);
      console.log(JSON.stringify(edit(native,a,b,c,d,JSON.parse(read(oldPath)),JSON.parse(read(newPath)),
        source,JSON.parse(read(list)),dir)));
    } else if (["--edit-gains","--edit-fade"].includes(process.argv[2])) {
      const edit=process.argv[2]==="--edit-fade"?editFadeParts:editGainParts;
      check(process.argv.length===11,"expected --edit-gains or --edit-fade NATIVE BEFORE AFTER OLD.json NEW.json PARTS PINS.json NEW_DIR");
      const [native,before,after,oldPath,newPath,source,list,dir]=process.argv.slice(3);
      const updated=edit(native,before,after,JSON.parse(read(oldPath)),JSON.parse(read(newPath)),
        source,JSON.parse(read(list)),dir);
      console.log(JSON.stringify(updated));
    } else if (process.argv[2]==="--split") {
      check(process.argv.length>=8,"expected --split NATIVE BEFORE AFTER REQUEST.json NEW_DIR [CUT ...]");
      const [native,before,after,path,dir,...cuts]=process.argv.slice(3);
      check(cuts.every(x=>/^(0|[1-9][0-9]*)$/.test(x)),"invalid split boundary");
      const pins=renderParts(native,before,after,JSON.parse(read(path)),cuts.map(Number),dir);
      console.log(JSON.stringify(pins));
    } else {
      check(process.argv.length===7,"expected NATIVE BEFORE AFTER REQUEST.json NEW.f32le");
      const [native,before,after,path,out]=process.argv.slice(2);
      const {pcm,receipt}=renderTransition(native,before,after,JSON.parse(read(path)));
      writeFileSync(out,pcm,{flag:"wx"});
      console.log(JSON.stringify(receipt));
    }
  } catch (error) { console.error(error.message); process.exitCode=1; }
}
