// A fresh host process. Worker arguments come only from the local operator.
import {execFileSync,spawn} from "node:child_process";
import {createHash} from "node:crypto";
import {scoreClock} from "./score_clock.mjs";
import {isDeepStrictEqual} from "node:util";
import {once} from "node:events";
import {createInterface} from "node:readline";
import {openSync,closeSync,readSync,mkdirSync,writeFileSync} from "node:fs";
import {join} from "node:path";
import {fileURLToPath} from "node:url";
import {joinTransportReceipts,sourceWindow,withTransportInterval,describeAcceptedCast,describeStoredCast,inspectCastState,readCastState,restoreCastState,prepareReviewedSeek,receiveCastPreflight,prepareReviewedCast,saveReviewedCastState} from "./cast_receiver.mjs";

function read(path,limit=1048576) {
  const fd=openSync(path,"r");
  try {
    const bytes=Buffer.alloc(limit+1);
    let n=0;
    while (n<bytes.length) {
      const count=readSync(fd,bytes,n,bytes.length-n,null);
      if (!count) return bytes.subarray(0,n);
      n+=count;
    }
    throw Error("input exceeds "+(limit/1048576)+" MiB");
  } finally { closeSync(fd); }
}

// Inspect independent paths. The only worker input is EOF (hello, no job).
async function inspect([state,pin,project,approved,...local]) {
  const snapshot=local[0]==="--greeting";
  if (!approved || (local.length && ((snapshot ? local.length!==3 : local[0]!=="--worker") ||
      !local[1] || !local[2])))
    throw Error("expected --inspect STATE PIN OSTFP APPROVED [--worker PYTHON SCORE ...options | --greeting HELLO.json SCORE]");
  const bytes=read(state);
  const report={playback:{verified:false},resynthesis:{checked:false}};
  try {
    const {playStoredCast}=await import("./play_stored_cast.mjs");
    const packets=playStoredCast(bytes,pin,project,approved);
    report.playback={verified:true,voiceOrder:[...packets.keys()]};
  } catch (err) {
    report.playback.error=err.message.slice(0,450);
  }
  if (local.length) {
    const [,input,source,...flags]=local;
    const result=report.resynthesis;
    result.source=snapshot ? "snapshot" : "worker";
    let stage=snapshot ? "greeting-read" : "worker-start";
    try {
      const greeting=snapshot ? read(input).toString("utf8") :
        execFileSync(input,["-I","-B","-X","utf8",
          fileURLToPath(new URL("cast_worker.py",import.meta.url)),"--pin-profile",...flags],
          {input:"",encoding:"utf8",stdio:["pipe","pipe","pipe"],maxBuffer:1048576,
           windowsHide:true,timeout:30000});
      stage="greeting-json";
      const hello=JSON.parse(greeting);
      stage="score-read";
      const score=read(source);
      stage="state-check";
      const {cast}=readCastState(bytes,pin);
      stage="compatibility-check";
      const {local:ready,voices}=inspectCastState(bytes,pin,score,hello);
      for (const row of voices) {
        if (row.status!=="binding-mismatch") continue;
        const required=cast.voices[row.voiceId].binding;
        const offered=hello.routes[row.route];
        const versions={};
        for (const part of ["singer","model","voicebank"]) {
          if (!row.fields.includes(part+".version")) continue;
          const expected=required[part]?.version, actual=offered?.[part]?.version;
          versions[part]={required:typeof expected==="string"?expected:null,
                          offered:typeof actual==="string"?actual:null};
        }
        if (Object.keys(versions).length) row.versions=versions;
      }
      Object.assign(result,{checked:true,ready,voices});
    } catch (err) {
      if (stage==="worker-start") {
        result.code=err.code==="ETIMEDOUT" ? "worker-timeout" :
          Number.isInteger(err.status) ? "worker-exit" : "worker-unavailable";
        result.error="worker greeting unavailable";
      } else {
        result.code=stage;
        result.error=stage==="greeting-json" ? "invalid worker greeting JSON" :
          String(err.message).slice(0,450);
      }
    }
  }
  console.log(JSON.stringify(report));
}

function writePackets(out,packets) {
  mkdirSync(out);
  const order=[];
  for (const [id,packet] of packets) {
    writeFileSync(join(out,order.length+".pcm"),packet,{flag:"wx"});
    order.push(id);
  }
  writeFileSync(join(out,"voices.json"),JSON.stringify(order),{flag:"wx"});
}

// The receipt is the final file. Consumers must also check process exit.
function writeAccepted(out,packets,saved,description) {
  const receipt=description && JSON.stringify({format:"offline-cast-receipt/1",
    ...description,writtenStateSha256:saved?.sha256??null});
  writePackets(out,packets);
  if (saved) writeFileSync(join(out,"state.json"),saved.bytes,{flag:"wx"});
  if (receipt) writeFileSync(join(out,"receipt.json"),receipt,{flag:"wx"});
  if (saved) console.log(saved.sha256);
}

function jobLine(request) {
  const line=JSON.stringify(request)+"\n";
  if (Buffer.byteLength(line)>4194304) throw Error("cast: request exceeds 4 MiB");
  return line;
}

function emitJob(request) {
  process.stdout.write(jobLine(request));
}

// Find the whole inclusive tick range mapped to a 48 kHz frame, even
// where multiple consecutive ticks round to the same sample.
function boundaryOptions(frame,last,target,neighbors=true) {
  if (!Number.isSafeInteger(last) || last<0 || !Number.isSafeInteger(target) ||
      target<0 || target>frame(last)) throw Error("cast: boundary outside timeline");
  function lowerBound(value) {
    let low=0, high=last;
    while (low<high) {
      const mid=low+Math.floor((high-low)/2);
      if (frame(mid)<value) low=mid+1;
      else high=mid;
    }
    return low;
  }
  function span(tick) {
    const value=frame(tick);
    const firstTick=lowerBound(value);
    let low=tick, high=last;
    while (low<high) {
      const mid=low+Math.ceil((high-low)/2);
      if (frame(mid)>value) high=mid-1;
      else low=mid;
    }
    return {frame:value,deltaFrames:value-target,firstTick,lastTick:low};
  }
  const tick=lowerBound(target);
  const exact=frame(tick)===target ? span(tick) : null;
  const status=!exact ? "off-grid" : exact.firstTick===exact.lastTick ? "unique" : "ambiguous";
  const result={targetFrame:target,status,exact};
  if (neighbors) {
    result.earlier=tick>0 ? span(tick-1) : null;
    const next=exact ? exact.lastTick : tick;
    result.later=exact ? (next<last ? span(next+1) : null) : span(tick);
  }
  return result;
}

function inspectBoundaries([path,...frames]) {
  if (!path || !frames.length || frames.length>256)
    throw Error("expected SCORE.ostf and 1 to 256 absolute frames");
  const raw=read(path), score=JSON.parse(raw), frame=scoreClock(score);
  const results=frames.map(value=>{
    if (!/^(0|[1-9][0-9]*)$/.test(value)) throw Error("cast: invalid boundary frame");
    return boundaryOptions(frame,score.timeline.duration,Number(value));
  });
  console.log(JSON.stringify({sourceSha256:createHash("sha256").update(raw).digest("hex"),
    ppq:score.ppq,rateHz:48000,results}));
}

// An authored pitch point has a tick identity. A frame-only edit must
// still identify a unique tick. Never auto-select a nearby position.
function boundaryTick(frame,last,target) {
  const {status,exact}=boundaryOptions(frame,last,target,false);
  if (!exact) throw Error("cast: boundary frame has no exact tick");
  if (status!=="unique") throw Error("cast: ambiguous boundary tick");
  return exact.firstTick;
}

// Host-only selection. Recompute every choice against the same immutable
// score bytes used for dispatch. The worker still sees singing-region-events/1.
function resolveBoundarySelection(plan,sourceSha256,frame,last) {
  if (plan?.format!=="offline-boundary-selection/1") return plan;
  if (plan.sourceSha256!==sourceSha256) throw Error("cast: stale boundary selection");
  if (Object.keys(plan).some(k=>!["format","sourceSha256","moves","pitchEdit"].includes(k)) ||
      !Array.isArray(plan.moves) || !plan.moves.length || plan.moves.length>256)
    throw Error("cast: invalid boundary selection");
  const moves=plan.moves.map(m=>{
    if (!m || Object.keys(m).some(k=>!["voiceId","left","right","fromFrame","targetFrame","choice","toFrame"].includes(k)) ||
        ![m.voiceId,m.left,m.right].every(s=>typeof s==="string" && s.trim()) ||
        !Number.isSafeInteger(m.fromFrame) || m.fromFrame<0 || m.fromFrame>frame(last) ||
        !["earlier","exact","later"].includes(m.choice))
      throw Error("cast: invalid boundary choice");
    const option=boundaryOptions(frame,last,m.targetFrame)[m.choice];
    if (!option || option.frame!==m.toFrame) throw Error("cast: boundary choice mismatch");
    if (option.firstTick!==option.lastTick) throw Error("cast: ambiguous boundary tick");
    const {voiceId,left,right,fromFrame,toFrame}=m;
    return {voiceId,left,right,fromFrame,toFrame};
  });
  return {format:"singing-region-events/1",moves,
    ...(Object.hasOwn(plan,"pitchEdit") ? {pitchEdit:plan.pitchEdit} : {})};
}

// No previous render. Rebuild each job from host inputs before accepting it.
function firstTake([mode,score,greeting,selection,serial,...files],withReceipt=false) {
  const counts={"--first-candidates":2,"--first-compare":4,"--first-preflight":0,"--first-check":2,"--first-render":5,"--first-accept":8};
  const options=new Map();
  while (["--event-plan","--language-policies","--singer-policies"].includes(files[0])) {
    const [flag,path]=files.splice(0,2);
    if (!path || options.has(flag)) throw Error("cast: missing or repeated first take option");
    options.set(flag,path);
  }
  const withPlan=options.has("--event-plan"), planPath=options.get("--event-plan");
  if (!serial || files.length!==counts[mode])
    throw Error("expected SCORE HELLO SELECTION TICKET [--event-plan PLAN] [--language-policies POLICIES | --singer-policies LIBRARY] [SENT REPORT [NEXT START FRAMES [JOB REPLY OUT]]]");
  function integer(value,min) {
    if (!/^(0|[1-9][0-9]*)$/.test(value) || !Number.isSafeInteger(+value) || +value<min)
      throw Error("cast: invalid ticket or frame");
    return +value;
  }
  const json=(path,limit)=>JSON.parse(read(path,limit).toString("utf8"));
  const hello=json(greeting), rows=json(selection), raw=read(score);
  if (hello.protocol!=="offline-cast-worker/1" || hello.preflight!=="offline-cast-preflight/1" ||
      hello.renderProfile?.format!=="offline-render-profile/1" || !hello.routes ||
      !Array.isArray(rows) || !rows.length) throw Error("cast: missing profile, preflight or selection");
  const policyPath=options.get("--singer-policies")??options.get("--language-policies");
  const library=policyPath ? json(policyPath) : null;
  const sourceSha256=createHash("sha256").update(raw).digest("hex");
  const timelineScore=withPlan ? JSON.parse(raw) : null;
  const frame=withPlan ? scoreClock(timelineScore) : null;
  const eventPlan=withPlan ? resolveBoundarySelection(json(planPath),sourceSha256,frame,
    timelineScore.timeline.duration) : null;
  const destinations=Array.isArray(eventPlan?.moves) ?
    eventPlan.moves.map(m=>boundaryTick(frame,timelineScore.timeline.duration,m?.toFrame)) : [];
  function verifyTiming(report) {
    if (!withPlan) return;
    const {moves,pitchEdit}=report;
    const points=pitchEdit?.version===2 ? pitchEdit.points : pitchEdit ? [pitchEdit] : [];
    if (moves.some((m,i)=>frame(m.fromTick)!==m.fromFrame || m.toTick!==destinations[i]) ||
        points.some(p=>frame(p.songTick)!==p.pointFrame))
      throw Error("cast: receipt differs from score clock at ticket "+report.ticket);
  }
  function build(rows,ticket) {
    const voices=Object.create(null), order=[];
    if (Object.keys(hello.renderProfile).length!==4 ||
        !["engineId","settingsId"].every(k=>typeof hello.renderProfile[k]==="string" &&
          hello.renderProfile[k].trim()) || typeof hello.renderProfile.engineSha256!=="string" ||
        !/^[0-9a-f]{64}$/.test(hello.renderProfile.engineSha256))
      throw Error("cast: invalid first take profile");
    for (const row of rows) {
      if (!Array.isArray(row) || row.length!==2 || row.some(x=>typeof x!=="string" || !x.trim()))
        throw Error("cast: expected [voiceId,route]");
      const [id,route]=row;
      if (Object.hasOwn(voices,id) || !Object.hasOwn(hello.routes,route) ||
          hello.routes[route]?.format!=="offline-singer/1" || Object.hasOwn(hello.missingBankPins??{},route))
        throw Error("cast: duplicate voice or unavailable route");
      voices[id]={route,binding:hello.routes[route]};
      order.push(id);
    }
    const candidate={protocol:hello.protocol,ticket,preflight:hello.preflight,
      renderProfile:hello.renderProfile,score:raw.toString("base64"),
      cast:{format:"offline-cast/1",sourceSha256,voices}};
    // Never rebind a previous singer's inventory to a new selection.
    const bySinger=options.has("--singer-policies");
    if (bySinger && options.has("--language-policies"))
      throw Error("cast: select either singer or voice policies");
    if (bySinger || options.has("--language-policies")) {
      const input=library;
      let policies=input;
      if (bySinger) {
        // Host-only library. Keep unused singers out of the job and state.
        if (!Array.isArray(input) || !input.length)
          throw Error("cast: expected an array of singer policies");
        policies=Object.fromEntries(order.map(id=>{
          const matches=input.filter(row=>isDeepStrictEqual(row?.singerBinding,voices[id].binding));
          if (matches.length!==1)
            throw Error("cast: "+(matches.length ? "ambiguous" : "missing")+" singer policy for "+id);
          return [id,matches[0]];
        }));
      }
      if (hello.languagePolicies!=="ipa-by-language/1")
        throw Error("cast: worker lacks language policy support");
      if (!policies || typeof policies!=="object" || Array.isArray(policies) ||
          Object.keys(policies).length!==order.length || order.some(id=>!Object.hasOwn(policies,id)))
        throw Error("cast: language policy voice set differs");
      for (const id of order) {
        const row=policies[id], inventory=row?.ipaByLanguage;
        if (!row || Object.keys(row).length!==2 ||
            !isDeepStrictEqual(row.singerBinding,voices[id].binding))
          throw Error("cast: language policy singer differs for "+id);
        if (!inventory || typeof inventory!=="object" || Array.isArray(inventory) ||
            !Object.keys(inventory).length || Object.entries(inventory).some(([tag,tokens])=>
              !tag.trim() || !Array.isArray(tokens) || !tokens.length ||
              new Set(tokens).size!==tokens.length ||
              tokens.some(token=>typeof token!=="string" || !token.trim())))
          throw Error("cast: invalid IPA inventory for "+id);
      }
      candidate.languagePolicies=policies;
    }
    if (withPlan) {
      const plan=eventPlan;
      if (hello.eventPlan!=="singing-region-events/1" || plan?.format!==hello.eventPlan ||
          Object.keys(plan).some(k=>!["format","moves","pitchEdit"].includes(k)))
        throw Error("cast: unsupported first take event plan");
      if (Object.hasOwn(plan,"moves") && (!Array.isArray(plan.moves) || !plan.moves.length ||
          plan.moves.some(m=>!m || !Object.hasOwn(voices,m.voiceId))))
        throw Error("cast: invalid boundary selection");
      if (Object.hasOwn(plan,"pitchEdit")) {
        const edit=plan.pitchEdit;
        const points=edit?.version===1 ? [edit] : edit?.points;
        if (edit?.sourceSha256!==candidate.cast.sourceSha256 ||
            !(edit.version===1 && hello.pitchEdit==="clip-point-cents/1" ||
              edit.version===2 && hello.pitchBatch==="clip-point-cents/2") ||
            !Array.isArray(points) || !points.length || points.length>64 ||
            points.some(p=>!p || !Object.hasOwn(voices,p.voiceId)))
          throw Error("cast: stale or unsupported pitch selection");
      }
      candidate.eventPlan=plan;
    }
    return {candidate,order};
  }
  const first=integer(serial,1);
  if (mode==="--first-candidates" || mode==="--first-compare") {
    if (!options.has("--singer-policies"))
      throw Error("cast: comparison requires singer policies");
    const [id,list,sent,replies]=files, routes=json(list);
    if (!rows.some(row=>Array.isArray(row) && row[0]===id) ||
        !Array.isArray(routes) || routes.length<2 || routes.length>32 ||
        routes.some(route=>typeof route!=="string" || !route.trim()) ||
        new Set(routes).size!==routes.length || !Number.isSafeInteger(first+(routes.length-1)))
      throw Error("cast: invalid comparison voice, routes or ticket range");
    const comparison=mode==="--first-compare";
    function batch(path) {
      const lines=read(path,33554432).toString("utf8").split("\n");
      if (lines.at(-1)==="") lines.pop();
      if (lines.length!==routes.length) throw Error("cast: incomplete comparison batch");
      return lines;
    }
    const requests=comparison ? batch(sent) : [], reports=comparison ? batch(replies) : [];
    let bytes=0;
    // Check absolute frames independently before comparing singer receipts.
    // A projection failure can have diagnostics but no resolved timing.
    let timing;
    const results=routes.map((route,i)=>{
      const selection=rows.map(row=>Array.isArray(row) && row.length===2 && row[0]===id ?
        [id,route] : row);
      const {candidate}=build(selection,first+i);
      const line=jobLine(candidate);
      bytes+=Buffer.byteLength(line);
      if (bytes>33554432) throw Error("cast: comparison exceeds 32 MiB");
      if (!comparison) return line;
      const actual=JSON.parse(requests[i]);
      if (!isDeepStrictEqual(actual,structuredClone(candidate)) ||
          !isDeepStrictEqual(Object.keys(actual.cast.voices),Object.keys(candidate.cast.voices)))
        throw Error("cast: comparison changed since dispatch");
      const report=JSON.parse(reports[i]);
      const checks=receiveCastPreflight(candidate,report);
      if (report.supported && !report.castReview) throw Error("cast: missing comparison review");
      const result={ticket:candidate.ticket,route,supported:report.supported,checks};
      if (frame) {
        const {moves,pitchEdit}=report;
        const unresolved=Object.values(checks).some(row=>row.diagnostics.some(issue=>
          issue.code==="unmapped-token" || issue.code==="unsupported-notation"));
        if (unresolved) return {...result,timing:null};
        verifyTiming(report);
        const current={moves,pitchEdit};
        if (timing && !isDeepStrictEqual(timing,current))
          throw Error("cast: inconsistent candidate timing at ticket "+candidate.ticket);
        timing=current;
        result.timing=current;
      }
      return result;
    });
    // Do not emit a partial comparison when a later choice fails validation.
    if (comparison) console.log(JSON.stringify({voiceId:id,results}));
    else process.stdout.write(results.join(""));
    return;
  }
  const {candidate,order}=build(rows,first);
  if (mode==="--first-preflight") return emitJob(candidate);
  const [sent,review,next,start,frames,job,answer,out]=files;
  function confirm(path,expected) {
    const actual=json(path,4194304);
    if (!isDeepStrictEqual(actual,structuredClone(expected)) ||
        !isDeepStrictEqual(Object.keys(actual.cast.voices),Object.keys(expected.cast.voices)))
      throw Error("cast: first take changed since dispatch");
  }
  confirm(sent,candidate);
  const report=json(review,33554432);
  if (mode==="--first-check") {
    const checks=receiveCastPreflight(candidate,report);
    verifyTiming(report);
    const receipts=withPlan ? {moves:report.moves,pitchEdit:report.pitchEdit} : {};
    console.log(JSON.stringify({supported:report.supported,checks,...receipts}));
    return;
  }
  const take=prepareReviewedCast(candidate,report,order,integer(next,1),integer(start,0),integer(frames,1));
  verifyTiming(report);
  if (mode==="--first-render") return emitJob(take.request);
  confirm(job,take.request);
  const reply=json(answer,33554432);
  const packets=take.accept(reply);
  const saved=saveReviewedCastState(take.request,reply,order);
  writeAccepted(out,packets,saved,withReceipt && describeAcceptedCast(packets,reply,saved.sha256));
}

// The external host owns the transport and current ticket. Reconstruct the
// expected request at both boundaries. Never trust a job supplied by a reply.
function external([mode,score,state,pin,greeting,serial,...files],withReceipt=false) {
  const transport=mode==="--prepare-transport" || mode==="--accept-transport";
  const seek=transport || mode==="--prepare-seek" || mode==="--accept-seek";
  const send=mode.startsWith("--prepare-");
  const width=transport ? 3 : 2;
  const interval=seek ? files.splice(0,width) : [];
  if (seek && (interval.length!==width || interval.some(v=>!/^(0|[1-9][0-9]*)$/.test(v))))
    throw Error("cast: expected absolute start and frame count");
  const clock=interval.map(Number);
  const region=transport ? sourceWindow(...clock) : null;
  if (!/^[1-9][0-9]*$/.test(serial??"") || !Number.isSafeInteger(Number(serial)) ||
      files.length!==(send ? 0 : 3))
    throw Error("expected SCORE STATE PIN HELLO TICKET [REQUEST REPLY OUT]");
  const bytes=read(state);
  const params=[bytes,pin,read(score),JSON.parse(read(greeting).toString("utf8")),Number(serial)];
  const coordinates=transport ? [region.start,region.frames] : clock;
  const {request,accept}=seek ? prepareReviewedSeek(...params,...coordinates)
    : restoreCastState(...params);
  if (send) return emitJob(request);
  const [sent,reply,out]=files;
  if (!isDeepStrictEqual(JSON.parse(read(sent,4194304).toString("utf8")),request))
    throw Error("cast: sent request differs from current recall");
  const answer=JSON.parse(read(reply,33554432).toString("utf8"));
  const packets=accept(answer);
  const saved=seek && saveReviewedCastState(request,answer,readCastState(bytes,pin).voiceOrder);
  const description=(withReceipt || transport) && describeAcceptedCast(packets,answer,pin);
  writeAccepted(out,packets,saved,transport ? withTransportInterval(description,...clock) : description);
}

// Join only host-selected directories. Receipt fields never supply paths.
// Check extents before reading PCM to bound aggregate input even for bad jobs.
async function joinReceipts([statePath,pin,rate,firstText,countText,out,...dirs]) {
  const archive=dirs[0]==="--archive" ? dirs.splice(0,3) : null;
  if (!out || !dirs.length || dirs.length>64 || (archive && archive.length!==3) ||
      ![rate,firstText,countText].every(x=>/^(0|[1-9][0-9]*)$/.test(x)))
    throw Error("expected STATE PIN RATE FIRST COUNT NEW_DIR [--archive PROJECT PIN] PART_DIR... (1-64)");
  const rateHz=Number(rate), first=Number(firstText), count=Number(countText);
  const bytes=read(statePath), state=readCastState(bytes,pin);
  const {start,frames}=sourceWindow(rateHz,first,count);
  if (frames*state.voiceOrder.length>11520000) throw Error("cast: joined packet limit");
  const hash=raw=>createHash("sha256").update(raw).digest("hex");
  let cursor=first;
  const windows=dirs.map(dir=>{
    const raw=read(join(dir,"receipt.json")), receipt=JSON.parse(raw);
    const t=receipt?.transport;
    if (receipt?.format!=="offline-cast-receipt/1" || !t || t.rateHz!==rateHz ||
        t.startFrame!==cursor || t.frameCount>first+count-cursor)
      throw Error("cast: wrong receipt format or discontinuous transport");
    withTransportInterval(receipt,rateHz,cursor,t.frameCount);
    cursor+=t.frameCount;
    const order=JSON.parse(read(join(dir,"voices.json")));
    if (!isDeepStrictEqual(order,state.voiceOrder)) throw Error("cast: wrong directory voice order");
    const packets=new Map(order.map((id,i)=>[id,read(join(dir,i+".pcm"),24+2*receipt.frameCount)]));
    return {receipt,packets,digest:hash(raw)};
  });
  const packets=joinTransportReceipts(windows,bytes,pin,rateHz,first,count,archive?.[2]);
  if (archive) {
    const {openStoredCast}=await import("./play_stored_cast.mjs");
    const verified=openStoredCast(bytes,pin,archive[1],archive[2]);
    if (!isDeepStrictEqual(packets,verified.read(rateHz,first,count).packets))
      throw Error("cast: joined packets differ from approved archive");
  }
  const summary={format:"offline-cast-join/1",sourceSha256:state.cast.sourceSha256,
    stateSha256:pin,storedProjectSha256:windows[0].receipt.storedProjectSha256,
    transport:{rateHz,startFrame:first,frameCount:count},rateHz:48000,startFrame:start,frameCount:frames,
    voices:state.voiceOrder.map(voiceId=>({voiceId,...state.cast.voices[voiceId],
      requestId:state.requestIds[voiceId],packetSha256:hash(packets.get(voiceId))})),
    parts:windows.map(({receipt:r,digest})=>({receiptSha256:digest,ticket:r.ticket,
      transport:{rateHz,startFrame:r.transport.startFrame,frameCount:r.transport.frameCount},
      modes:r.voices.map(v=>v.mode)}))};
  const data=JSON.stringify(summary);
  writePackets(out,packets);
  writeFileSync(join(out,"join.json"),data,{flag:"wx"});
  console.log(hash(data));
}

if (process.argv[2]==="--join-receipts") await joinReceipts(process.argv.slice(3));
else if (process.argv[2]==="--with-receipt") {
  const args=process.argv.slice(3);
  if (args[0]==="--first-accept") firstTake(args,true);
  else if (["--accept-seek","--accept-reply","--accept-transport"].includes(args[0])) external(args,true);
  else if (["--stored","--stored-seek"].includes(args[0]) || (args[0] && !args[0].startsWith("-")))
    await restore(args,true);
  else throw Error("cast: --with-receipt requires an acceptance command or playback");
}
else if (process.argv[2]==="--boundary-options") inspectBoundaries(process.argv.slice(3));
else if (process.argv[2]?.startsWith("--first-")) firstTake(process.argv.slice(2));
else if (["--prepare-request","--accept-reply","--prepare-seek","--accept-seek",
          "--prepare-transport","--accept-transport"].includes(process.argv[2]))
  external(process.argv.slice(2));
else if (process.argv[2]==="--inspect") await inspect(process.argv.slice(3));
else await restore(process.argv.slice(2));

async function restore([python,score,state,pin,out,...options],withReceipt=false) {
  if (!out) throw Error("expected python score state sha256 output-directory [worker options]");
  const saved=read(state);
  if (python==="--stored" && options.length!==1) throw Error("expected one archive pin");
  let transport;
  function seekStored(open) {
    if (options.length!==4 || !options.slice(1).every(x=>/^(0|[1-9][0-9]*)$/.test(x)))
      throw Error("expected archive pin, rateHz, first, count");
    transport=options.slice(1).map(Number);
    return open(saved,pin,score,options[0]).read(...transport).packets;
  }
  const {packets,reply,approved}=python==="--stored-seek"
    ? {packets:seekStored((await import("./play_stored_cast.mjs")).openStoredCast),approved:options[0]}
    : python==="--stored"
    ? {packets:(await import("./play_stored_cast.mjs")).playStoredCast(saved,pin,score,options[0]),approved:options[0]}
    : await synthesize();
  const description=withReceipt && (reply ? describeAcceptedCast(packets,reply,pin)
    : describeStoredCast(packets,readCastState(saved,pin),pin,approved));
  writeAccepted(out,packets,null,description && transport
    ? withTransportInterval(description,...transport) : description);

  async function synthesize() {
    const raw=read(score);
    const seek=options[0]==="--hybrid-seek";
    const hybrid=seek || options[0]==="--hybrid-preview";
    const fallback=hybrid || options[0]==="--on-missing-bank" ? options.splice(0,3) : null;
    if (fallback && fallback.length!==3) throw Error("expected archive and approval digest");
    const interval=seek ? options.splice(0,3) : [];
    if (seek && (interval.length!==3 || !interval.every(x=>/^(0|[1-9][0-9]*)$/.test(x))))
      throw Error("expected rateHz, first, count");
    const archive=seek ? (await import("./play_stored_cast.mjs")).openStoredCast(saved,pin,fallback[1],fallback[2]) : null;
    if (hybrid) {
      if (!["offline-cast-state/3","offline-cast-state/4","offline-cast-state/5"].includes(JSON.parse(saved).format))
        throw Error("expected preview or reviewed state");
      options.push("--hybrid","--fallback",fallback[1],fallback[2]);
    }
    const worker=spawn(python,["-I","-B","-X","utf8",fileURLToPath(new URL("cast_worker.py",import.meta.url)),
      "--pin-profile",...options],{windowsHide:true,stdio:["pipe","pipe","inherit"]});
    const done=once(worker,"close");
    const timer=setTimeout(()=>worker.kill(),120000);
    const lines=createInterface({input:worker.stdout})[Symbol.asyncIterator]();
    const next=async()=>JSON.parse((await lines.next()).value);
    try {
      const hello=await next();
      if (fallback) {
        const report=inspectCastState(saved,pin,raw,hello);
        console.error(JSON.stringify(report));
        if (report.canCheckArchive && !hybrid) {
          worker.stdin.end();
          const [status]=await done;
          if (status!==0) throw Error("worker failed");
          const {playStoredCast}=await import("./play_stored_cast.mjs");
          return {packets:playStoredCast(saved,pin,fallback[1],fallback[2]),approved:fallback[2]};
        }
      }
      if (seek) transport=interval.map(Number);
      const {request,accept}=seek ? archive.prepareSeek(raw,hello,1,...transport)
        : restoreCastState(saved,pin,raw,hello,1,hybrid ? fallback[2] : undefined);
      worker.stdin.end(JSON.stringify(request)+"\n");
      const reply=await next();
      const packets=accept(reply);
      if (hybrid) console.error(JSON.stringify({sources:Object.fromEntries(
        Object.entries(reply.voices).map(([id,v])=>[id,v.reuse.mode]))}));
      const [status]=await done;
      if (status!==0) throw Error("worker failed");
      return {packets,reply};
    } finally {
      clearTimeout(timer);
      worker.stdin.end();
      if (worker.exitCode===null) worker.kill();
      await done;
    }
  }
}
