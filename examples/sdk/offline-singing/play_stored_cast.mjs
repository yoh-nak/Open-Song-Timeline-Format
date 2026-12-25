// Control thread only. Use independently approved state and project bytes.
import {storedVoicePolicy} from "./stored_voice_policy.mjs";
import {execFileSync} from "node:child_process";
import {createHash,randomUUID} from "node:crypto";
import {fileURLToPath} from "node:url";
import {isDeepStrictEqual} from "node:util";
import {describeAcceptedCast,withTransportInterval,saveReviewedCastState,saveArchiveCastState,knownStates,readCastState,inspectCastState,sourceWindow,prepareArchiveRecast,restoreCastState,prepareRecall,prepareTransportCast} from "./cast_receiver.mjs";

// Bind the private decoded samples to both approvals. A copied object or
// a handle for a different reviewed edit cannot stand in for this archive.
const verified=new WeakMap();
// Preserve the unrounded explicit seek independently of a reclocked result.
const windowAnchors=new WeakMap();
// A cancelled request can still lose its transport while being drained.
const disconnectedWindows=new WeakSet();
export function matchesStoredCast(handle,pin,approved) {
  const identity=verified.get(handle);
  return !!identity && identity.pin===pin && identity.approved===approved;
}

// One control-thread playback destination. Each replacement owns a separate
// serial connection. The host remains responsible for retiring its processes.
export function createWindowDestination() {
  let active=null, closed=false;
  function replace({handle,pin,approved,score,hello,host}) {
    if (closed) throw Error("cast: closed window destination");
    if (!matchesStoredCast(handle,pin,approved))
      throw Error("cast: wrong window destination approval");
    // Validate the proposed score, worker greeting and archive together
    // before retiring a usable binding. No ticket is sent by prepareSeek.
    handle.prepareSeek(score,hello,1,48000,handle.firstFrame,1);
    const source=Buffer.from(score);
    const {ids:storedVoiceIds}=storedVoicePolicy(host.storedVoiceIds);
    const retryOnBankLoss=host.retryOnBankLoss===true;
    let session=handle.createWindowSession(source,hello,host);
    active?.close();
    active=session;
    let latest=null, published=null, lost=false, recovering=false;
    let reservation=null;
    async function request(method,args,replay=false,reservedId=null) {
      if (active!==session) return null;
      reservation=null;
      const token={}, owner=session;
      latest=token;
      const current=()=>active===owner && latest===token;
      const inputs=structuredClone(args);
      let result;
      try {
        result=await owner[method](...inputs);
      } catch (error) {
        if (!current()) return null;
        if (replay) owner.close();
        if (replay || error.code==="OSTF_TRANSPORT_LOST") lost=true;
        throw error;
      }
      if (!current() || result===null) return null;
      const first=Array.isArray(result)?result[0]:result;
      // Verified groups have a single source assignment for every fragment.
      // Compare against delivered audio, never cancelled or merely ready work.
      const receipt=first.windows[0].receipt;
      const voices=receipt.voices.map(({voiceId,route,mode})=>({
        voiceId,route,source:mode==="stored"?"stored":"local"
      }));
      const stored=voices.filter(v=>v.source==="stored").map(v=>v.voiceId);
      const changes=[];
      if (published) for (const {voiceId,route,source:to} of voices) {
        const from=published.stored.includes(voiceId)?"stored":"local";
        if (from!==to) changes.push({voiceId,route,from,to});
      }
      // Superseding a recovery with a normal seek must not silently authorize
      // a different source before the first replacement packet is published.
      if (recovering && !retryOnBankLoss && stored.some(id=>!published.stored.includes(id))) {
        owner.close();
        lost=true;
        const diagnostics=changes.filter(v=>v.to==="stored").map(({voiceId,route})=>({
          code:"bank-loss-opt-in-required",voiceId,route
        }));
        throw Object.assign(Error("cast: bank loss on recovery requires opt-in"),{diagnostics});
      }
      const saved={method,inputs,stored,anchor:windowAnchors.get(owner)};
      // Never expose packets before the final synchronous publication gate.
      function deliver(consume,withSources) {
        if (!current()) return false;
        if (typeof consume!=="function") throw Error("cast: invalid window consumer");
        latest=null;
        if (withSources) {
          // Only final accepted fragments belong to the handoff. Preserve host
          // gaps and shared interpolation samples as distinct clock intervals.
          const groups=Array.isArray(result)?result:[result];
          const intervals=groups.flatMap(group=>group.windows.map(({receipt:r})=>({
            ticket:r.ticket,transport:{...r.transport},
            pcm:{rateHz:r.rateHz,startFrame:r.startFrame,frameCount:r.frameCount}
          })));
          // Tickets restart on a fresh connection, even for the same score.
          const publicationId=reservedId??randomUUID();
          const requestIds=Object.fromEntries(receipt.voices.map(v=>[v.voiceId,v.requestId]));
          const tagged=groups.map(group=>({...group,publicationId}));
          consume(Array.isArray(result)?tagged:tagged[0],{publicationId,requestIds,
            stateSha256:pin,storedProjectSha256:receipt.storedProjectSha256,voices,changes,intervals});
        } else consume(result);
        published=saved;
        recovering=false;
        return true;
      }
      return Object.freeze({
        publish:consume=>deliver(consume,false),
        publishWithSources:consume=>deliver(consume,true)
      });
    }
    return Object.freeze({
      render:(...args)=>request("render",args),
      renderRanges:(...args)=>request("renderRanges",args),
      prepareRanges(rateHz,ranges) {
        if (active!==session) throw Error("cast: inactive window destination");
        if (!Array.isArray(ranges) || !ranges.length || ranges.length>64)
          throw Error("cast: invalid seek range list");
        const requestedRanges=Object.freeze(ranges.map(({startFrame,frameCount})=>
          Object.freeze({rateHz,startFrame,frameCount})));
        const args=[rateHz,requestedRanges];
        const publicationId=randomUUID();
        reservation=publicationId;
        return Object.freeze({publicationId,requestedRanges,async start() {
          if (active!==session || reservation!==publicationId) return null;
          return request("renderRanges",args,false,publicationId);
        }});
      },
      reclock:(...args)=>request("reclock",args),
      async recover(worker) {
        if (active!==session) return null;
        if (!published || !(lost || disconnectedWindows.has(session) || (recovering && !latest)))
          throw Error("cast: no published seek to recover");
        // The replacement supplies only a fresh transport. It cannot change
        // the score, project approval, or host fallback policy.
        if (typeof worker?.nextTicket!=="function" || typeof worker.exchange!=="function")
          throw Error("cast: invalid recovery connection");
        handle.prepareSeek(source,worker.hello,1,48000,handle.firstFrame,1);
        const next=handle.createWindowSession(source,worker.hello,{
          storedVoiceIds,retryOnBankLoss,
          nextTicket:()=>worker.nextTicket(),exchange:q=>worker.exchange(q)
        });
        if (published.anchor) windowAnchors.set(next,published.anchor);
        session.close();
        active=session=next;
        lost=false;
        recovering=true;
        return request(published.method,published.inputs,true);
      },
      cancel(){reservation=null;latest=null;session.cancel();}
    });
  }
  return Object.freeze({replace,close(){
    closed=true;
    active?.close();
    active=null;
  }});
}

// Independent checks on the control thread. Never let a broken archive mask
// available local resources or a failed worker prevent explicit stored playback.
export function assessCastRecall(bytes,pin,score,hello,project,approved) {
  const state=readCastState(bytes,pin);
  if (!Buffer.isBuffer(score) || !score.length || score.length>1048576 ||
      state.cast.sourceSha256!==createHash("sha256").update(score).digest("hex"))
    throw Error("cast: wrong saved score");

  let resources={status:"no-worker",ready:false,voices:[]};
  let registeredLoss=false;
  if (hello!=null) {
    try {
      const {voices,local,canCheckArchive}=inspectCastState(bytes,pin,score,hello);
      resources={status:local?"available":"unavailable",ready:local,voices};
      registeredLoss=canCheckArchive;
    } catch (error) {
      const mismatch=!isDeepStrictEqual(state.renderProfile,hello.renderProfile);
      resources={status:mismatch?"profile-mismatch":"worker-rejected",ready:false,
                 voices:[],reason:error.message};
    }
  }

  let playback={status:"not-provided",ready:false};
  let handle=null;
  if (project!=null || approved!=null) {
    if (typeof project!=="string" || !project || typeof approved!=="string" ||
        !/^[0-9a-f]{64}$/.test(approved)) {
      playback={status:"incomplete",ready:false};
    } else {
      try {
        handle=openStoredCast(bytes,pin,project,approved);
        playback={status:"verified",ready:true,firstFrame:handle.firstFrame,endFrame:handle.endFrame};
      } catch (error) {
        playback={status:"rejected",ready:false,reason:error.message};
      }
    }
  }
  return {resources,playback,handle,automaticFallback:registeredLoss && playback.ready};
}

// Control thread only. The host owns the transport cursor. Both sources use
// absolute positions in the saved audition, so recovery never rewinds a seek.
export function createCastRecovery(bytes,pin,score,handle,approved) {
  if (!matchesStoredCast(handle,pin,approved)) throw Error("cast: unverified recovery handle");
  const state=readCastState(bytes,pin);
  if (!Buffer.isBuffer(score) || !score.length || score.length>1048576 ||
      state.cast.sourceSha256!==createHash("sha256").update(score).digest("hex"))
    throw Error("cast: wrong saved score");
  const session=Buffer.from(bytes), source=Buffer.from(score);
  const {start,frames,voiceOrder}=state;
  let local=null, pending=null, lastTicket=0, recast=null, replacement=null;

  // Attach host-facing context only to errors from the receiver, never to
  // arbitrary launcher/transport exceptions. Preserve the original reports.
  function checked(phase,ticket,receive,cast=state.cast) {
    try { return receive(); }
    catch (error) {
      let issues;
      if (phase==="hello" && error?.report?.voices) {
        issues=error.report.voices.filter(v=>v.status!=="available");
      } else if (phase==="preflight" && error?.checks) {
        issues=voiceOrder.filter(id=>error.checks[id].status==="blocked")
          .map(voiceId=>({voiceId,route:cast.voices[voiceId].route,status:"pronunciation-blocked"}));
        // Join the checked event identity to the pinned score. Never use
        // engine-supplied lyric labels or infer a reading from display text.
        const units=new Map();
        for (const unit of JSON.parse(source.toString("utf8")).lyrics?.units??[])
          units.set(unit.id,units.has(unit.id)?null:unit);
        error.pronunciationIssues=issues.flatMap(({voiceId,route})=>
          error.checks[voiceId].diagnostics.map(d=>{
            const unit=units.get(d.unitId);
            const row={voiceId,route,eventId:d.eventId,unitId:d.unitId,code:d.code,
              text:unit?.text??null,pronunciation:unit?.pronunciation??null,
              alphabet:d.inputAlphabet??d.alphabet,symbol:d.inputSymbol??d.symbol};
            if (["unsupported-language","unsupported-language-phoneme","unresolved-language",
                 "unsupported-phoneme"].includes(d.code))
              Object.assign(row,{resolvedNoteId:d.resolvedNoteId,language:d.language??null,
                requested:d.requested??null,rateHz:48000,startFrame:d.startFrame,endFrame:d.endFrame});
            return row;
          }));
      } else if ((phase==="response" || phase==="preflight") && Array.isArray(error?.diagnostics)) {
        const byVoice=new Map();
        for (const row of error.diagnostics) {
          const id=row?.voiceId;
          if (!voiceOrder.includes(id) || byVoice.has(id) ||
              !["missing-bank","bank-digest-mismatch"].includes(row.code)) throw error;
          const {route,binding}=cast.voices[id];
          if (!binding.voicebank?.sha256) throw error;
          byVoice.set(id,row.code==="missing-bank" ? {voiceId:id,route,status:"missing-bank"} :
            {voiceId:id,route,status:"binding-mismatch",fields:["voicebank.sha256"]});
        }
        // An engine must report every voice using the affected registration.
        // Never infer a missing voice from another alias or from a digest.
        const affected=new Set([...byVoice.values()].map(v=>v.route));
        const omitted=voiceOrder.filter(id=>affected.has(cast.voices[id].route) && !byVoice.has(id));
        if (omitted.length) {
          throw Object.assign(Error("cast: incomplete shared bank report",{cause:error}),{
            code:"OSTF_INCOMPLETE_BANK_REPORT",ticket,diagnostics:error.diagnostics,
            omitted:omitted.map(voiceId=>({voiceId,route:cast.voices[voiceId].route}))
          });
        }
        issues=voiceOrder.filter(id=>byVoice.has(id)).map(id=>byVoice.get(id));
      }
      if (issues?.length) error.recovery={phase,ticket,voices:structuredClone(issues),
        active:local?"local":"stored"};
      throw error;
    }
  }

  function useStored() {
    local=null;
    recast=null;
    replacement=null;
    const old=pending;
    pending=null;
    old?.retire();
  }

  async function recover(hello,ticket,exchange,{startupTimeoutMs,timeoutMs,retry,change,renderTicket,onMissingBank}={}) {
    // Opt in only for the cast covered by this session's verified archive.
    // A temporary replacement belongs to a different approval domain.
    const resolveSource=onMissingBank==="stored";
    if (onMissingBank!==undefined && (!resolveSource || change!==undefined || recast))
      throw Error("cast: invalid stored recovery policy");
    const superseded=()=>resolveSource ? {mode:"superseded"} : false;
    const candidate=structuredClone(change);
    if (candidate!==undefined && recast) throw Error("cast: invalid or stale archive recast");
    const prepare=candidate===undefined ? undefined : prepareArchiveRecast(session,pin,source,candidate);
    if (!Number.isSafeInteger(ticket) || ticket<=lastTicket || typeof exchange!=="function")
      throw Error("cast: invalid recovery request");
    for (const ms of [startupTimeoutMs,timeoutMs,retry?.startupTimeoutMs,retry?.timeoutMs])
      if (ms!==undefined && (!Number.isSafeInteger(ms) || ms<1 || ms>2147483647))
        throw Error("cast: invalid recovery timeout");
    if (retry!==undefined && (timeoutMs===undefined || !Number.isSafeInteger(retry?.ticket) ||
        retry.ticket<=ticket || typeof retry.exchange!=="function"))
      throw Error("cast: invalid recovery retry");
    const reviewed=!!prepare && state.format!=="offline-cast-state/2";
    const attempts=[{hello,ticket,exchange,startupTimeoutMs,timeoutMs,renderTicket}];
    if (retry) attempts.push({
      hello:typeof retry.hello==="function" ? retry.hello : structuredClone(retry.hello),
      ticket:retry.ticket,renderTicket:retry.renderTicket,exchange:retry.exchange,timeoutMs:retry.timeoutMs ?? timeoutMs,
      startupTimeoutMs:retry.startupTimeoutMs ?? startupTimeoutMs
    });
    if (attempts.some(a=>reviewed ? !Number.isSafeInteger(a.renderTicket) || a.renderTicket<=a.ticket
                                   : a.renderTicket!==undefined) || (retry && reviewed && retry.ticket<=renderTicket))
      throw Error("cast: invalid recovery render ticket");
    if (attempts.some(a=>typeof a.hello==="function" && a.startupTimeoutMs===undefined))
      throw Error("cast: missing recovery startup timeout");
    const old=pending;
    const operation={};
    pending=operation;
    lastTicket=ticket;
    let controller,reportedLoss;
    function checkConfirmation(error) {
      if (!reportedLoss || !error.recovery ||
          isDeepStrictEqual(reportedLoss.voices,error.recovery.voices)) return;
      // Keep the failing receiver's details, including any binding mismatch.
      // No attempt is allowed to replace the previous group on a conflict.
      throw Object.assign(Error("cast: inconsistent missing bank confirmation",{cause:error}),{
        code:"OSTF_BANK_CONFIRMATION_CONFLICT",recovery:error.recovery,
        ...(error.report ? {report:error.report} : {diagnostics:error.diagnostics}),
        confirmation:structuredClone({reported:reportedLoss,observed:error.recovery})
      });
    }
    const retired=new Promise(resolve=>{
      operation.retire=()=>{
        resolve();
        controller?.abort();
      };
    });
    old?.retire();
    try {
      for (const attempt of attempts) {
        if (pending!==operation) return superseded();
        lastTicket=attempt.renderTicket??attempt.ticket;
        controller=new AbortController();
        const {signal}=controller;
        let expiration;
        async function waitFor(phase,limit,send) {
          let timer;
          const guards=[retired];
          if (limit!==undefined) guards.push(new Promise((_,reject)=>{
            timer=setTimeout(()=>{
              expiration=Object.assign(Error("cast: recovery "+phase+" timeout"),{
                name:"TimeoutError",phase,ticket:phase==="response"?lastTicket:attempt.ticket,timeoutMs:limit,
                code:phase==="startup" ? "OSTF_RECOVERY_STARTUP_TIMEOUT" : "OSTF_RECOVERY_TIMEOUT"
              });
              reject(expiration);
              controller.abort(expiration);
            },limit);
          }));
          try {
            guards.push(send());
            return await Promise.race(guards);
          } finally {
            clearTimeout(timer);
          }
        }
        let plan, reply;
        try {
          // A late greeting must never dispatch a score, even if the transport
          // ignores cancellation. Recheck bindings on every new connection.
          const greeting=typeof attempt.hello==="function"
            ? await waitFor("startup",attempt.startupTimeoutMs,()=>attempt.hello(signal))
            : attempt.hello;
          if (pending!==operation) return superseded();
          try {
            plan=checked("hello",attempt.ticket,()=>candidate===undefined
              ? restoreCastState(session,pin,source,greeting,attempt.ticket)
              : prepare(greeting,attempt.ticket));
          } catch (error) {
            // Only a receiver-verified greeting can authorize fallback. A
            // transport exception or a worker error packet cannot do so.
            checkConfirmation(error);
            if (!resolveSource || !error.report?.canCheckArchive ||
                !error.recovery?.voices.every(v=>v.status==="missing-bank")) throw error;
            if (pending!==operation) return superseded();
            local=null;
            return {mode:"stored",ticket:attempt.ticket,missing:error.recovery.voices};
          }
          if (reviewed) {
            const report=await waitFor("preflight",attempt.timeoutMs,()=>
              attempt.exchange(structuredClone(plan.request),signal));
            if (pending!==operation) return superseded();
            // The verified handle and our private local map have the same
            // packet pins. Never advertise the stem being reassigned.
            const held=greeting.stateReuse==="ostfpcm1-sha256/1" ? local??handle.saved() : undefined;
            plan=checked("preflight",attempt.ticket,
              ()=>plan.prepare(report,attempt.renderTicket,held),plan.request.cast);
          }
          reply=await waitFor("response",attempt.timeoutMs,()=>
            attempt.exchange(structuredClone(plan.request),signal));
        } catch (error) {
          if (pending!==operation) return superseded();
          if (expiration && error===expiration && attempt!==attempts.at(-1)) continue;
          if (typeof attempt.hello==="function") controller.abort(error);
          throw error;
        }
        if (pending!==operation) return superseded();
        let packets;
        try {
          packets=checked("response",plan.request.ticket,()=>plan.accept(reply),plan.request.cast);
        } catch (error) {
          // A worker can report a lost file, but cannot authorize playback.
          // Spend the explicit spare on a new greeting, never on a cached one.
          checkConfirmation(error);
          const issues=error.recovery?.voices;
          if (!resolveSource || attempt===attempts.at(-1) || typeof attempts[1].hello!=="function" ||
              !issues?.length || !issues.every(v=>v.status==="missing-bank") ||
              typeof reply.error!=="string" || !reply.error ||
              Object.keys(reply).some(k=>!["protocol","ticket","error","diagnostics"].includes(k)) ||
              !reply.diagnostics.every(row=>Object.keys(row).length===2)) throw error;
          reportedLoss=structuredClone(error.recovery);
          if (typeof attempt.hello==="function") controller.abort(error);
          continue;
        }
        if (pending!==operation) return superseded();
        // Snapshot only the accepted state, not the worker reply or audio.
        // The original archive digest never authorizes a different cast.
        let saved=null;
        if (candidate) {
          const request=plan.request;
          saved=reviewed ? saveReviewedCastState(request,reply,voiceOrder,packets)
            : saveArchiveCastState({...request,
                castBytes:Buffer.from(JSON.stringify(request.cast)).toString("base64")},reply,voiceOrder);
          readCastState(saved.bytes,saved.sha256);
        }
        if (pending!==operation) return superseded();
        local=packets;
        recast=candidate??null;
        replacement=saved;
        return resolveSource ? {mode:"local",ticket:attempt.ticket} : true;
      }
    } finally {
      if (pending===operation) pending=null;
    }
  }

  function read(rateHz,first,count) {
    const window=sourceWindow(rateHz,first,count);
    const offset=window.start-start;
    if (offset<0 || offset+window.frames>frames)
      throw Error("cast: outside saved audition");
    if (!local) return {mode:"stored", ...handle.read(rateHz,first,count)};
    const packets=new Map();
    for (const id of voiceOrder) {
      const full=local.get(id);
      const packet=Buffer.alloc(24+2*window.frames);
      full.copy(packet,0,0,24);
      packet.writeUInt32LE(window.frames,12);
      packet.writeBigUInt64LE(BigInt(window.start),16);
      full.copy(packet,24,24+2*offset,24+2*(offset+window.frames));
      packets.set(id,packet);
    }
    return {mode:"local", ...window, packets};
  }

  function exportRecast() {
    if (pending || !replacement) throw Error("cast: no settled recast to export");
    return {bytes:Buffer.from(replacement.bytes),sha256:replacement.sha256};
  }
  return Object.freeze({read,recover,useStored,exportRecast,activeChange:()=>structuredClone(recast)});
}

export function playStoredCast(bytes,pin,project,approved) {
  return openStoredCast(bytes,pin,project,approved).saved();
}

// Verify the archive and the original audition once. Keep decoded stems private.
// Opening a replacement file or accepting a new edit requires a new handle.
export function openStoredCast(bytes,pin,project,approved) {
  const state=readCastState(bytes,pin);
  const preview=["offline-cast-state/3","offline-cast-state/4","offline-cast-state/5"].includes(state.format);
  if ((!preview && state.format!=="offline-cast-state/2") || typeof approved!=="string" ||
      !/^[0-9a-f]{64}$/.test(approved)) throw Error("cast: missing archive binding");
  const {start,frames,voiceOrder}=state;
  const query={approved,score:state.cast.sourceSha256,cast:state.castSha256,
    start,end:start+frames,hybrid:true};
  if (preview) {
    query.cast=createHash("sha256").update(JSON.stringify(state.cast)).digest("hex");
    query.edits=pin;
  } else {
    bindProfile(query,state.renderProfile);
  }
  const reader=fileURLToPath(new URL("../phoneme-window/read_cast.mjs",import.meta.url));
  const bundle=JSON.parse(execFileSync(process.execPath,[reader,project],{
    input:JSON.stringify(query),maxBuffer:8000000,timeout:30000,windowsHide:true,stdio:["pipe","pipe","pipe"]}));
  const rows=new Map(bundle.stems.map(row=>[row.voiceId,row]));
  if (rows.size!==voiceOrder.length || rows.size!==bundle.stems.length)
    throw Error("cast: wrong stored voice set");
  const audio=new Map();
  for (const id of voiceOrder) {
    const stem=rows.get(id);
    if (!stem || stem.requestId!==state.requestIds[id]) throw Error("cast: wrong stored render identity");
    audio.set(id,Buffer.from(stem.audio,"base64"));
  }
  const firstFrame=bundle.startFrame,endFrame=firstFrame+bundle.frameCount;
  function read(rateHz,first,count) {
    const {start,frames}=sourceWindow(rateHz,first,count);
    if (start<firstFrame || start+frames>endFrame || frames*audio.size>11520000)
      throw Error("cast: outside stored window or packet limit");
    const offset=2*(start-firstFrame);
    const packets=new Map();
    for (const [id,pcm] of audio) {
      // Shorter voices end in silence, but never extrapolate past the full mix.
      const packet=Buffer.alloc(24+2*frames);
      packet.write("OSTFPCM1");
      packet.writeUInt32LE(48000,8);
      packet.writeUInt32LE(frames,12);
      packet.writeBigUInt64LE(BigInt(start),16);
      pcm.subarray(offset,offset+2*frames).copy(packet,24);
      packets.set(id,packet);
    }
    return {start,frames,packets};
  }
  const saved=()=>read(48000,start,frames).packets;
  if (!isDeepStrictEqual(knownStates(saved()),state.packetSha256))
    throw Error("cast: stored audio differs from saved render");
  // The saved packet digests describe only the audition. Derive each seek's
  // reference from the same approved archive, never from the worker reply.
  const session=Buffer.from(bytes);
  function prepareSeek(score,hello,ticket,rateHz,first,count) {
    if (!preview) throw Error("cast: seek requires a preview or reviewed state");
    const {request}=restoreCastState(session,pin,score,hello,ticket,approved);
    const region=read(rateHz,first,count);
    request.start=region.start;
    request.frames=region.frames;
    const plan=prepareRecall(request,state,request.previewSha256 ? approved : undefined,
      knownStates(region.packets),hello.hybridPreview && new Set(hello.hybridPreview.bankRoutes));
    // Bind the host transport and per-voice provenance to the verified reply.
    // Do not derive the source from the startup greeting: a bank may return.
    return {...plan,acceptWithReceipt(reply) {
      const packets=plan.accept(reply);
      const receipt=withTransportInterval(describeAcceptedCast(packets,reply,pin),rateHz,first,count);
      return {packets,receipt};
    }};
  }
  // One host playback destination and worker connection. Only a complete,
  // accepted window advances the per-voice source history.
  function createSeekSession(score,hello,{storedVoiceIds}={}) {
    const policy=storedVoicePolicy(storedVoiceIds,voiceOrder);
    if (!Buffer.isBuffer(score)) throw Error("cast: expected score bytes");
    const source=Buffer.from(score), greeting=structuredClone(hello);
    let last=0, previous=null, pending=null;
    function prepare(ticket,rateHz,first,count) {
      if (!Number.isSafeInteger(ticket) || ticket<=last) throw Error("cast: stale seek ticket");
      const plan=prepareSeek(source,greeting,ticket,rateHz,first,count);
      last=ticket;
      pending=plan;
      return {request:plan.request,accept(reply) {
        if (pending!==plan) throw Error("cast: superseded or consumed seek");
        pending=null;
        const {packets,receipt}=plan.acceptWithReceipt(reply);
        policy.checkReceipt(receipt);
        const next=new Map(), changes=[];
        for (const {voiceId,route,mode} of receipt.voices) {
          const to=mode==="stored"?"stored":"local";
          next.set(voiceId,to);
          if (previous && previous.get(voiceId)!==to)
            changes.push({voiceId,route,from:previous.get(voiceId),to});
        }
        previous=next;
        return {packets,receipt,changes};
      }};
    }
    return Object.freeze({prepare,cancel(){pending=null;}});
  }
  // Serialize control-thread requests. A change of source discards all
  // fragments, including their shared interpolation samples.
  async function renderWindows(score,hello,rateHz,first,counts,host) {
    return renderGroup(score,hello,rateHz,first,counts,host,false);
  }
  async function renderWindowsWithReceipts(score,hello,rateHz,first,counts,host) {
    return renderGroup(score,hello,rateHz,first,counts,host,true);
  }
  async function renderGroup(score,hello,rateHz,first,counts,host,collect) {
    if (!Array.isArray(counts) || !counts.length || counts.length>64 ||
        !counts.every(n=>Number.isSafeInteger(n) && n>0) || !Buffer.isBuffer(score))
      throw Error("cast: invalid stored windows");
    const sizes=[...counts], count=sizes.reduce((a,b)=>a+b,0);
    const extent=sourceWindow(rateHz,first,count);
    if (extent.start<firstFrame || extent.start+extent.frames>endFrame ||
        extent.frames*audio.size>11520000) throw Error("cast: outside stored window or packet limit");
    const source=Buffer.from(score), greeting=structuredClone(hello);
    const check=()=>{
      if (host.isCurrent()!==true) throw Error("cast: superseded snapshot");
    };
    const policy=storedVoicePolicy(host.storedVoiceIds,voiceOrder);
    const windows=[];
    let retried=false;
    async function verified(plan) {
      check();
      const reply=structuredClone(await host.exchange(structuredClone(plan.request)));
      check();
      // Startup availability can be stale on a persistent connection.
      // Check each verified fragment before scheduling another or retrying.
      if (collect || policy.ids) {
        const window=plan.acceptWithReceipt(reply);
        policy.checkReceipt(window.receipt);
        if (collect) windows.push(window);
      } else plan.accept(reply);
      return reply;
    }
    const parts=[];
    let cursor=first,last=0;
    for (const size of sizes) {
      check();
      const ticket=host.nextTicket();
      if (!Number.isSafeInteger(ticket) || ticket<=last) throw Error("cast: stale window ticket");
      last=ticket;
      const plan=prepareSeek(source,greeting,ticket,rateHz,cursor,size);
      const reply=await verified(plan);
      parts.push({first:cursor,count:size,request:plan.request,reply});
      cursor+=size;
    }
    const packets=await prepareTransportCast(parts,voiceOrder,rateHz,first,count,approved,{
      isCurrent:()=>host.isCurrent(),nextTicket:()=>host.nextTicket(),
      retryOnBankLoss:host.retryOnBankLoss===true,
      exchange(request) {
        const retry=prepareSeek(source,greeting,request.ticket,rateHz,first,count);
        if (!isDeepStrictEqual(request,retry.request)) throw Error("cast: changed retry snapshot");
        // Superseded fragments must not appear in the host receipt list.
        windows.length=0;
        retried=true;
        return verified(retry);
      }
    });
    check();
    return collect ? {packets,windows,retried} : packets;
  }
  // One serial transport per session. Resolve a superseded group immediately,
  // but drain its outstanding worker reply before dispatching the latest seek.
  function createWindowSession(score,hello,host) {
    if (!Buffer.isBuffer(score) || typeof host?.exchange!=="function" ||
        typeof host.nextTicket!=="function") throw Error("cast: invalid window session");
    const source=Buffer.from(score), greeting=structuredClone(hello);
    const {ids:storedVoiceIds}=storedVoicePolicy(host.storedVoiceIds,voiceOrder);
    const retryOnBankLoss=host.retryOnBankLoss===true;
    let current=null, busy=false, closed=false, last=0;
    function cancel() {
      current?.resolve(null);
      current=null;
    }
    async function pump() {
      if (busy) return;
      busy=true;
      try {
        while (current) {
          const job=current;
          try {
            const transportHost={
              retryOnBankLoss,storedVoiceIds,isCurrent:()=>job===current,
              nextTicket() {
                const ticket=host.nextTicket();
                if (!Number.isSafeInteger(ticket) || ticket<=last) throw Error("cast: stale session ticket");
                last=ticket;
                return ticket;
              },
              async exchange(request) {
                const {protocol,ticket}=request;
                try {
                  const reply=await host.exchange(request);
                  if (reply?.protocol!==protocol || reply.ticket!==ticket)
                    throw Error("cast: mismatched window response");
                  return reply;
                } catch (error) {
                  // A transport failure leaves serial alignment unknown.
                  if (error?.code==="OSTF_TRANSPORT_LOST") disconnectedWindows.add(controller);
                  closed=true;
                  current?.reject(error);
                  current=null;
                  throw error;
                }
              }
            };
            if (job.ranges) {
              const groups=[];
              let modes;
              for (const transport of job.ranges) {
                if (current!==job) break;
                const part=await renderWindowsWithReceipts(source,greeting,job.rate,
                  transport.startFrame,[transport.frameCount],transportHost);
                // A bank can return between distant edits. Never commit a
                // partial batch or mix stored/local sources across the gap.
                const stored=part.windows[0].receipt.voices.map(v=>v.mode==="stored");
                if (modes && !isDeepStrictEqual(modes,stored))
                  throw Error("cast: changed audio source across ranges");
                modes=stored;
                groups.push({...part,transport});
              }
              if (current===job) job.resolve(groups);
              continue;
            }
            const result=await renderWindowsWithReceipts(source,greeting,job.rate,
              job.first,job.sizes,transportHost);
            if (current===job) {
              // Only an accepted explicit seek establishes a new time span.
              // Never compound rounding from an intermediate device rate.
              if (!job.transport)
                windowAnchors.set(controller,{rate:job.rate,first:job.first,count:job.sizes.reduce((a,b)=>a+b,0)});
              job.resolve(job.transport?{...result,transport:job.transport}:result);
            }
          } catch (error) {
            if (current===job) job.reject(error);
          } finally {
            if (current===job) current=null;
          }
        }
      } finally { busy=false; }
    }
    function enqueue(rate,first,sizes,transport,ranges) {
      cancel();
      return new Promise((resolve,reject)=>{
        current={rate,first,sizes,transport,ranges,resolve,reject};
        void pump();
      });
    }
    const controller=Object.freeze({
      render(rate,first,counts) {
        if (closed) return Promise.reject(Error("cast: closed window session"));
        return enqueue(rate,first,structuredClone(counts));
      },
      // Sparse refresh does not move the explicit playback anchor.
      async renderRanges(rateHz,ranges) {
        if (closed) throw Error("cast: closed window session");
        if (!Array.isArray(ranges) || !ranges.length || ranges.length>64)
          throw Error("cast: invalid seek range list");
        const spans=[];
        let cursor=0, total=0;
        for (const range of ranges) {
          const startFrame=range?.startFrame, frameCount=range?.frameCount;
          const {start,frames}=sourceWindow(rateHz,startFrame,frameCount);
          total+=frames;
          if (startFrame<cursor || start<firstFrame || start+frames>endFrame ||
              frameCount>60*rateHz || total>2880000 || total*audio.size>11520000)
            throw Error("cast: unordered or excessive seek ranges");
          spans.push({rateHz,startFrame,frameCount});
          cursor=startFrame+frameCount;
        }
        return enqueue(rateHz,undefined,undefined,undefined,spans);
      },
      async reclock(rateHz,maxFrames) {
        if (closed) throw Error("cast: closed window session");
        const anchor=windowAnchors.get(controller);
        if (!anchor) throw Error("cast: no accepted transport interval");
        if (![44100,48000,96000].includes(rateHz) ||
            !Number.isSafeInteger(maxFrames) || maxFrames<1)
          throw Error("cast: invalid reclock options");
        const hz=BigInt(anchor.rate);
        // Include exactly the destination frame timestamps in [start,end).
        const boundary=n=>Number((BigInt(n)*BigInt(rateHz)+hz-1n)/hz);
        const startFrame=boundary(anchor.first);
        const frameCount=boundary(anchor.first+anchor.count)-startFrame;
        if (!frameCount || frameCount>64*maxFrames)
          throw Error("cast: empty or oversized reclock group");
        const sizes=[];
        for (let n=frameCount;n>0;n-=maxFrames) sizes.push(Math.min(n,maxFrames));
        return enqueue(rateHz,startFrame,sizes,{rateHz,startFrame,frameCount});
      },
      cancel,
      close(){closed=true;cancel();}
    });
    return controller;
  }
  const handle=Object.freeze({firstFrame,endFrame,saved,read,prepareSeek,createSeekSession,
    renderWindows,renderWindowsWithReceipts,createWindowSession});
  verified.set(handle,{pin,approved});
  return handle;
}

function bindProfile(query,profile) {
  const renderProfile=Object.fromEntries(Object.keys(profile).sort().map(key=>[key,profile[key]]));
  query.profileEdits=createHash("sha256").update(JSON.stringify({renderProfile})).digest("hex");
  // Legacy archives carried no settings. Only the original default clock can use them.
  if (profile.engineId==="glottal-formants/1" && profile.settingsId==="pickup-default.nasals-default/1")
    query.edits=createHash("sha256").update("{}").digest("hex");
}
