// Control-thread receiver for offline-cast-worker/1. Keep the current request host-owned.
import { createHash, randomUUID } from "node:crypto";
import { closeSync, fstatSync, openSync, readSync } from "node:fs";
import { isAbsolute } from "node:path";
import { applyStemPatch } from "../phoneme-window/receive_stem_patch.mjs";
import { isDeepStrictEqual } from "node:util";

// Convert a DAW transport interval to the exact 48 kHz samples touched by
// linear interpolation. Keep the original transport interval for playback.
export function sourceWindow(rateHz,first,count) {
  if (![44100,48000,96000].includes(rateHz) || !Number.isSafeInteger(first) || first<0 ||
      !Number.isSafeInteger(count) || count<1 || first+count>2147483647*rateHz)
    throw Error("cast: invalid transport interval");
  const hz=BigInt(rateHz);
  const start=Number(BigInt(first)*48000n/hz);
  const end=Number((BigInt(first+count-1)*48000n+hz-1n)/hz)+1;
  if (end-start>2880000 || end>2147483647*48000)
    throw Error("cast: source window exceeds worker limits");
  return {start,frames:end-start};
}

// Host asserts possession of immutable whole packets, never just a singer ID.
export function knownStates(packets) {
  return Object.fromEntries([...packets].map(([id,bytes]) => {
    if (!Buffer.isBuffer(bytes)) throw Error("cast: expected packet buffer");
    return [id,createHash("sha256").update(bytes).digest("hex")];
  }));
}

// Expand the optional sparse transport back to one stem-patch/1 payload.
// Never modify the verified base or allocate from an unchecked coordinate.
function expandRanges(packet, patch, data, request) {
  const {ranges,header:h} = patch;
  const {start,frames} = request;
  if (request.patchRanges!=="s16le-ranges/1" || !Array.isArray(ranges) ||
      ranges.length<2 || ranges.length>64 || frames>32*48000 ||
      !Number.isSafeInteger(h.startFrame) || !Number.isSafeInteger(h.endFrame) ||
      h.startFrame<start || h.endFrame>start+frames || h.startFrame>=h.endFrame)
    throw Error("cast: invalid patch ranges");
  const span = Buffer.from(packet.subarray(24+2*(h.startFrame-start),24+2*(h.endFrame-start)));
  let cursor=0, last=h.startFrame;
  for (const r of ranges) {
    if (!Array.isArray(r) || r.length!==2 || !r.every(Number.isSafeInteger) ||
        (cursor===0 ? r[0]!==h.startFrame : r[0]<=last) || r[1]<=r[0] || r[1]>h.endFrame)
      throw Error("cast: invalid patch interval");
    const count=2*(r[1]-r[0]);
    if (cursor+count>data.length) throw Error("cast: truncated patch data");
    data.copy(span,2*(r[0]-h.startFrame),cursor,cursor+count);
    cursor+=count;
    last=r[1];
  }
  if (last!==h.endFrame || cursor!==data.length) throw Error("cast: incomplete patch ranges");
  return span;
}

// A preview moves the value of one existing clip-local tick, never a tempo split.
function checkPitchPoint(request,actual,score) {
  const edit=request.eventPlan?.pitchEdit;
  if (edit===undefined && actual===undefined) return;
  const fail=()=>{throw Error("cast: invalid pitch point receipt");};
  if (edit?.version===2) {
    if (actual?.version!==2 || edit.sourceSha256!==request.cast.sourceSha256 ||
        actual.sourceSha256!==edit.sourceSha256 || !Array.isArray(edit.points) ||
        !edit.points.length || edit.points.length>64 || !Array.isArray(actual.points) ||
        actual.points.length!==edit.points.length) fail();
    const seen=new Set();
    for (const [i,row] of edit.points.entries()) {
      const id=JSON.stringify([row.clipId,row.voiceId,row.noteId,row.curveId,row.at]);
      if (seen.has(id) || "version" in row || "sourceSha256" in row) fail();
      seen.add(id);
      checkAuthoredPoint(row,actual.points[i],score,fail);
    }
    if (!request.renderProfile) fail();
    return;
  }
  if (!request.renderProfile || !edit || !actual || edit.version!==1 ||
      edit.sourceSha256!==request.cast.sourceSha256) fail();
  checkAuthoredPoint(edit,actual,score,fail);
}

function checkAuthoredPoint(edit,actual,score,fail) {
  if (!actual ||
      !Number.isSafeInteger(edit.at) || edit.at<0 || edit.cents===edit.expectedCents ||
      ![edit.expectedCents,edit.cents].every(v=>Number.isFinite(v) && Math.abs(v)<=2400) ||
      Object.keys(edit).some(key=>actual[key]!==edit[key]) ||
      !Number.isSafeInteger(actual.pointFrame) ||
      !(actual.firstPhoneFrame===null || Number.isSafeInteger(actual.firstPhoneFrame))) fail();
  const point=readAuthoredPitchPoint(score,edit);
  if (!point || actual.songTick!==point.songTick || actual.interpolation!==point.interpolation ||
      point.value!==edit.expectedCents) fail();
}

// Resolve only a unique score point, never a derived tempo split.
export function readAuthoredPitchPoint(score,edit) {
  const clips=score.tracks.flatMap(t=>t.clips??[]).filter(c=>c.id===edit.clipId);
  if (clips.length!==1) return;
  const curves=(clips[0].vocalPerformances??[]).filter(p=>p.voiceId===edit.voiceId)
    .flatMap(p=>p.pitchCurves??[]).filter(c=>c.targetNoteId===edit.noteId);
  const curve=curves[0];
  if (curves.length!==1 || curve.id!==edit.curveId || curve.unit!=="cents") return;
  const points=curve.points.filter(p=>p.at===edit.at);
  if (points.length!==1) return;
  return {songTick:clips[0].start+edit.at,interpolation:curve.interpolation,value:points[0].value};
}

// Validate the host-visible projection, not the full score schema.
function checkEvents(request,reply,ids) {
  const plan=reply.eventPlan;
  const fail=()=>{throw Error("cast: invalid event plan");};
  if (!request.eventPlan || request.eventPlan.format!=="singing-region-events/1" ||
      plan?.format!==request.eventPlan.format || plan.rateHz!==48000 ||
      !Array.isArray(plan.lyricUnits) || !Array.isArray(plan.moves) ||
      (Object.hasOwn(reply,"storedProjectSha256") &&
       (!request.renderProfile || (!request.eventPlan.moves?.length && !request.castReview) ||
        typeof request.previewSha256!=="string" || !/^[0-9a-f]{64}$/.test(request.previewSha256) ||
        request.previewSha256!==reply.previewSha256))) fail();
  const moves=request.eventPlan.moves ?? [];
  if (!Array.isArray(moves) || moves.length!==plan.moves.length) fail();
  for (const [i,m] of moves.entries()) {
    const actual=plan.moves[i];
    if (!actual || !ids.has(m.voiceId) || Object.keys(m).some(k=>actual[k]!==m[k]) ||
        actual.actualFrame!==m.toFrame || actual.errorFrames!==0 ||
        !Number.isSafeInteger(actual.fromTick) || !Number.isSafeInteger(actual.toTick)) fail();
  }
  const units=new Map(plan.lyricUnits.map(u=>[u.id,u]));
  const score=JSON.parse(Buffer.from(request.score,"base64").toString("utf8"));
  checkPitchPoint(request,plan.pitchEdit,score);
  const original=new Map(score.lyrics.units.map(u=>[u.id,u]));
  const authored=new Map([...ids].map(id=>[id,new Map()]));
  for (const track of score.tracks) for (const clip of track.clips ?? []) {
    const notes=new Map((clip.notes ?? []).map(n=>[n.id,n]));
    for (const perf of clip.vocalPerformances ?? []) {
      const byId=authored.get(perf.voiceId);
      if (!byId) fail();
      for (const phone of perf.phonemeEvents ?? []) {
        if (byId.has(phone.id)) fail();
        byId.set(phone.id,{phone,notes});
      }
    }
  }
  if (units.size!==plan.lyricUnits.length) fail();
  for (const [id,u] of units) if (!isDeepStrictEqual(u,original.get(id))) fail();
  for (const id of ids) {
    const events=reply.voices[id]?.events;
    if (!Array.isArray(events)) fail();
    const seen=new Set();
    for (const e of events) {
      const authoredEvent=authored.get(id).get(e.eventId);
      if (!authoredEvent) fail();
      const {phone,notes}=authoredEvent;
      if (phone.unitId!==e.unitId || phone.symbol!==e.symbol || phone.alphabet!==e.alphabet ||
          (phone.noteId ?? null)!==e.sourceNoteId ||
          (phone.noteId!=null && phone.noteId!==e.resolvedNoteId) ||
          notes.get(e.resolvedNoteId)?.pitch!==e.noteMidi ||
          (phone.alphabet==="ipa" && phone.symbol!==e.requestedIPA)) fail();
      const left=Math.max(request.start,e.startFrame), right=Math.min(request.start+request.frames,e.endFrame);
      if (!units.has(e.unitId) || !e.eventId || seen.has(e.eventId) || !e.resolvedNoteId ||
          !e.requestedIPA || !Number.isSafeInteger(e.startFrame) || !Number.isSafeInteger(e.endFrame) ||
          left>=right || e.offsetFrames!==left-request.start || e.frameCount!==right-left ||
          !Number.isFinite(e.noteMidi) || !Number.isSafeInteger(e.noteOffsetFrames) ||
          !Number.isSafeInteger(e.noteEndFrame) || !Array.isArray(e.scorePitchSegments)) fail();
      seen.add(e.eventId);
      for (const p of e.scorePitchSegments) {
        if (!Number.isSafeInteger(p.startFrame) || !Number.isSafeInteger(p.endFrame) ||
            p.startFrame<left || p.endFrame>right || p.startFrame>=p.endFrame ||
            !Number.isFinite(p.firstCents) || !Number.isFinite(p.lastCents)) fail();
      }
      for (const m of moves) if (m.voiceId===id &&
          ((m.left===e.eventId && e.endFrame!==m.toFrame) ||
           (m.right===e.eventId && e.startFrame!==m.toFrame))) fail();
    }
    // The sample before a shared boundary belongs to the left phone and
    // the sample at the boundary to the right. Check each voice separately.
    const end=request.start+request.frames;
    for (const m of moves) if (m.voiceId===id) {
      if (request.start<m.toFrame && m.toFrame<=end && !seen.has(m.left)) fail();
      if (request.start<=m.toFrame && m.toFrame<end && !seen.has(m.right)) fail();
    }
  }
}

// Export only a verified preview. The score writer rechecks the original bytes and clock.
export function boundaryRequest(request,reply,voiceOrder,held=undefined) {
  receiveCast(request,reply,voiceOrder,undefined,held);
  if (request.eventPlan?.pitchEdit) throw Error("cast: cannot discard pending pitch edit");
  if (!request.eventPlan?.moves?.length) throw new Error("no boundary moves");
  return {sourceSha256:request.cast.sourceSha256,rateHz:48000,moves:structuredClone(request.eventPlan.moves)};
}

// Export both edits as one proposal against the same immutable score bytes.
export function scoreEditRequest(request,reply,voiceOrder,held=undefined) {
  if (!request.eventPlan?.pitchEdit) return boundaryRequest(request,reply,voiceOrder,held);
  receiveCast(request,reply,voiceOrder,undefined,held);
  return {sourceSha256:request.cast.sourceSha256,rateHz:48000,
    moves:structuredClone(request.eventPlan.moves??[]),pitchEdit:structuredClone(request.eventPlan.pitchEdit)};
}

// Engine and settings IDs are opaque. Never interpret them as argv or paths.
function checkProfile(request,other) {
  if (!Object.hasOwn(request,"renderProfile") && !Object.hasOwn(other,"renderProfile")) return;
  const p=request.renderProfile;
  if (!Object.hasOwn(request,"renderProfile") || !Object.hasOwn(other,"renderProfile") ||
      p?.format!=="offline-render-profile/1" || Object.keys(p).length!==4 ||
      typeof p.engineId!=="string" || !p.engineId.trim() ||
      typeof p.settingsId!=="string" || !p.settingsId.trim() ||
      typeof p.engineSha256!=="string" || !/^[0-9a-f]{64}$/.test(p.engineSha256) ||
      !isDeepStrictEqual(p,other.renderProfile)) throw Error("cast: missing or changed render profile");
}

// Host-private persistence for a completed local render. Keep its digest
// independently in the DAW project. Neither commands nor PCM go in this file.
const sha256=bytes=>createHash("sha256").update(bytes).digest("hex");
const stateFormat="offline-cast-state/1";

export function saveCastState(request,reply,voiceOrder,held=undefined) {
  if (request.languagePolicies) throw Error("cast: language policies require a new preflight");
  if (!request.renderProfile || request.eventPlan?.moves?.length || request.eventPlan?.pitchEdit || reply.storedProjectSha256)
    throw Error("cast: save a pinned local render without pending moves or pitch edits");
  const packets=receiveCast(request,reply,voiceOrder,undefined,held);
  const {cast,renderProfile,start,frames}=request;
  const bytes=Buffer.from(JSON.stringify({format:stateFormat,cast,renderProfile,voiceOrder,
    start,frames,packetSha256:knownStates(packets)}));
  if (bytes.length>1048576) throw Error("cast: state too large");
  return {bytes,sha256:sha256(bytes)};
}

// Host-only, non-destructive timing preview. Never treat an unedited archive
// as the result of a preview, even if the saved interval happens to be silent.
const previewFormat="offline-cast-state/3";
const eventsFormat="singing-region-events/1";
function previewPlan(state) {
  const {boundaryMoves,voiceOrder}=state;
  const seen=new Set();
  if (!Array.isArray(boundaryMoves) || !boundaryMoves.length)
    throw Error("cast: missing preview moves");
  const moves=boundaryMoves.map(m=>{
    const {voiceId,left,right,fromFrame,toFrame,fromTick,toTick,actualFrame,errorFrames}=m??{};
    const key=JSON.stringify([voiceId,left,right]);
    if (!voiceOrder.includes(voiceId) || ![left,right].every(x=>typeof x==="string" && x.length) ||
        left===right || seen.has(key) || Object.keys(m).length!==9 ||
        ![fromFrame,toFrame,fromTick,toTick].every(Number.isSafeInteger) ||
        fromFrame===toFrame || fromTick===toTick || actualFrame!==toFrame || errorFrames!==0)
      throw Error("cast: invalid preview move");
    seen.add(key);
    return {voiceId,left,right,fromFrame,toFrame};
  });
  return {format:eventsFormat,moves};
}

export function savePreviewCastState(request,reply,voiceOrder,held=undefined) {
  if (request.languagePolicies) throw Error("cast: language policies require a new preflight");
  if (!request.renderProfile || !request.eventPlan?.moves?.length)
    throw Error("cast: expected a pinned boundary preview");
  const packets=receiveCast(request,reply,voiceOrder,undefined,held);
  const {cast,renderProfile,start,frames}=request;
  const requestIds=Object.fromEntries(voiceOrder.map(id=>[id,reply.voices[id].requestId]));
  const state={format:previewFormat,cast,renderProfile,voiceOrder,start,frames,
    packetSha256:knownStates(packets),requestIds,boundaryMoves:reply.eventPlan.moves};
  if (!isDeepStrictEqual(previewPlan(state),request.eventPlan))
    throw Error("cast: changed preview plan");
  const bytes=Buffer.from(JSON.stringify(state));
  if (bytes.length>1048576) throw Error("cast: state too large");
  return {bytes,sha256:sha256(bytes)};
}

// Local reviewed take. Preserve the difference between no event plan and
// an explicit request for event metadata with no timing overlay.
const reviewedFormat="offline-cast-state/4";
const pitchFormat="offline-cast-state/5";
const isReviewed=state=>state.format===reviewedFormat || state.format===pitchFormat;
function checkInventories(state,fail) {
  const {languagePolicies:policies,voiceOrder}=state;
  if (policies!==null) {
    if (!policies || Array.isArray(policies) || Object.keys(policies).length!==voiceOrder.length) fail();
    for (const id of voiceOrder) {
      const row=policies[id], inventory=row?.ipaByLanguage;
      if (!Object.hasOwn(policies,id) || !row || Object.keys(row).length!==2 ||
          !isDeepStrictEqual(row.singerBinding,state.cast.voices[id].binding) ||
          !inventory || typeof inventory!=="object" || Array.isArray(inventory) ||
          !Object.keys(inventory).length) fail();
      for (const [tag,tokens] of Object.entries(inventory)) {
        if (!tag.trim() || !Array.isArray(tokens) || !tokens.length ||
            new Set(tokens).size!==tokens.length ||
            tokens.some(token=>typeof token!=="string" || !token.trim())) fail();
      }
    }
  }
}

function reviewedPlan(state) {
  const {voiceOrder,boundaryMoves}=state;
  const fail=()=>{throw Error("cast: invalid reviewed state");};
  if (!validReview(state.castReview)) fail();
  checkInventories(state,fail);
  if (state.format===pitchFormat) {
    const edit=state.pitchEdit;
    if (!Array.isArray(boundaryMoves) || ![1,2].includes(edit?.version) ||
        edit.sourceSha256!==state.cast.sourceSha256 || !state.pitchReceipt) fail();
    const rows=edit.version===2 ? edit.points : [edit];
    if (!Array.isArray(rows) || !rows.length || rows.length>64 ||
        (edit.version===2 && Object.keys(edit).length!==3)) fail();
    const seen=new Set();
    for (const row of rows) {
      const ids=[row?.clipId,row?.voiceId,row?.noteId,row?.curveId];
      const key=JSON.stringify([...ids,row?.at]);
      if (!ids.every(id=>typeof id==="string" && id.trim()) || !voiceOrder.includes(row.voiceId) ||
          Object.keys(row).length!==(edit.version===2?7:9) ||
          !Number.isSafeInteger(row.at) || row.at<0 || seen.has(key) ||
          ![row.cents,row.expectedCents].every(v=>Number.isFinite(v) && Math.abs(v)<=2400) ||
          row.cents===row.expectedCents) fail();
      seen.add(key);
    }
    const plan=boundaryMoves.length ? previewPlan(state) : {format:eventsFormat};
    return {...plan,pitchEdit:edit};
  }
  if (boundaryMoves===null) return undefined;
  if (!Array.isArray(boundaryMoves)) fail();
  return boundaryMoves.length ? previewPlan(state) : {format:eventsFormat};
}

export function saveReviewedCastState(request,reply,voiceOrder,held=undefined) {
  if (!request.renderProfile || !validReview(request.castReview))
    throw Error("cast: expected a reviewed local render");
  const packets=receiveCast(request,reply,voiceOrder,undefined,held);
  const {cast,renderProfile,start,frames,castReview}=request;
  const state={format:reviewedFormat,cast,renderProfile,voiceOrder,start,frames,castReview,
    languagePolicies:request.languagePolicies??null,boundaryMoves:reply.eventPlan?.moves??null,
    packetSha256:knownStates(packets),
    requestIds:Object.fromEntries(voiceOrder.map(id=>[id,reply.voices[id].requestId]))};
  if (request.eventPlan?.pitchEdit) {
    state.format=pitchFormat;
    state.pitchEdit=request.eventPlan.pitchEdit;
    state.pitchReceipt=reply.eventPlan.pitchEdit;
  }
  if (!isDeepStrictEqual(reviewedPlan(state),request.eventPlan))
    throw Error("cast: changed reviewed plan");
  const bytes=Buffer.from(JSON.stringify(state));
  if (bytes.length>1048576) throw Error("cast: state too large");
  return {bytes,sha256:sha256(bytes)};
}

// Opt in only when the host retains the original cast JSON used for OSTFP.
export function saveArchiveCastState(request,reply,voiceOrder,held=undefined) {
  const local=saveCastState(request,reply,voiceOrder,held);
  const castBytes=Buffer.from(request.castBytes??"","base64");
  if (!castBytes.length || castBytes.length>1048576 || castBytes.toString("base64")!==request.castBytes ||
      !isDeepStrictEqual(JSON.parse(castBytes.toString("utf8")),request.cast))
    throw Error("cast: missing or changed cast bytes");
  const state=JSON.parse(local.bytes);
  const requestIds=Object.fromEntries(voiceOrder.map(id=>[id,reply.voices[id].requestId]));
  const bytes=Buffer.from(JSON.stringify({...state,format:"offline-cast-state/2",
    castSha256:sha256(castBytes),requestIds}));
  if (bytes.length>1048576) throw Error("cast: state too large");
  return {bytes,sha256:sha256(bytes)};
}

export function readCastState(bytes,pin) {
  if (!Buffer.isBuffer(bytes) || bytes.length>1048576 || sha256(bytes)!==pin)
    throw Error("cast: unapproved state");
  const state=JSON.parse(bytes.toString("utf8"));
  const archive=state?.format==="offline-cast-state/2";
  const preview=state?.format===previewFormat;
  const reviewed=state && isReviewed(state);
  const identified=archive || preview || reviewed;
  if (!Buffer.from(JSON.stringify(state)).equals(bytes) || (!identified && state?.format!==stateFormat) ||
      Object.keys(state).length!==(state?.format===pitchFormat?13:reviewed?11:identified?9:7) || !state.renderProfile ||
      (archive && (typeof state.castSha256!=="string" || !/^[0-9a-f]{64}$/.test(state.castSha256))))
    throw Error("cast: invalid state");
  const {cast,voiceOrder,start,frames,renderProfile,packetSha256}=state;
  if (cast?.format!=="offline-cast/1" || typeof cast.sourceSha256!=="string" ||
      !/^[0-9a-f]{64}$/.test(cast.sourceSha256)) throw Error("cast: invalid saved cast");
  checkProfile(state,state);
  sourceWindow(48000,start,frames);
  if (!Array.isArray(voiceOrder) || !voiceOrder.length || voiceOrder.length*frames>11520000 ||
      new Set(voiceOrder).size!==voiceOrder.length ||
      Object.keys(cast.voices??{}).length!==voiceOrder.length ||
      (identified && Object.keys(state.requestIds??{}).length!==voiceOrder.length) ||
      Object.keys(packetSha256??{}).length!==voiceOrder.length)
    throw Error("cast: invalid saved voice set");
  for (const id of voiceOrder) {
    if (typeof id!=="string" || !id.trim() || !Object.hasOwn(cast.voices,id) ||
        !Object.hasOwn(packetSha256,id) || typeof packetSha256[id]!=="string" ||
        !/^[0-9a-f]{64}$/.test(packetSha256[id])) throw Error("cast: invalid saved voice");
    if (identified && (!Object.hasOwn(state.requestIds,id) ||
        typeof state.requestIds[id]!=="string" || !state.requestIds[id]))
      throw Error("cast: invalid saved render identity");
  }
  if (preview) previewPlan(state);
  if (reviewed) reviewedPlan(state);
  return state;
}

// Snapshot of the local greeting, not a promise that rendering will succeed.
export function inspectCastState(bytes,pin,score,hello) {
  return inspectLocal(readCastState(bytes,pin),score,hello);
}

function inspectLocal(state,score,hello) {
  const {cast,voiceOrder}=state;
  if (!Buffer.isBuffer(score) || !score.length || score.length>1048576 ||
      cast.sourceSha256!==sha256(score)) throw Error("cast: wrong saved score");
  if (hello?.protocol!=="offline-cast-worker/1" || !hello.routes ||
      typeof hello.routes!=="object" || Array.isArray(hello.routes))
    throw Error("cast: invalid worker or ticket");
  checkProfile(state,hello);
  if (isReviewed(state) && (hello.preflight!=="offline-cast-preflight/1" ||
      (state.languagePolicies && hello.languagePolicies!=="ipa-by-language/1")))
    throw Error("cast: worker lacks saved preflight capability");
  if ((state.format===previewFormat || (isReviewed(state) && state.boundaryMoves!==null)) &&
      hello.eventPlan!==eventsFormat)
    throw Error("cast: worker lacks preview event plan");
  if (state.format===pitchFormat) {
    if (state.pitchEdit.version===2 ? hello.pitchBatch!=="clip-point-cents/2" :
        hello.pitchEdit!=="clip-point-cents/1") throw Error("cast: worker lacks saved pitch capability");
    checkPitchPoint({...state,eventPlan:reviewedPlan(state)},state.pitchReceipt,JSON.parse(score.toString("utf8")));
  }
  const voices=voiceOrder.map(voiceId=>{
    const {route,binding}=cast.voices[voiceId];
    const row={voiceId,route};
    if (Object.hasOwn(hello.missingBankPins??{},route)) {
      const digest=hello.missingBankPins[route];
      if (Object.hasOwn(hello.routes,route) || typeof digest!=="string" ||
          !/^[0-9a-f]{64}$/.test(digest) || binding.voicebank?.sha256!==digest)
        return {...row,status:"binding-mismatch",fields:["voicebank.sha256"]};
      return {...row,status:"missing-bank"};
    }
    if (!Object.hasOwn(hello.routes,route)) return {...row,status:"unregistered"};
    const actual=hello.routes[route];
    if (isDeepStrictEqual(binding,actual)) return {...row,status:"available"};
    const fields=[];
    for (const key of ["singer","model","voicebank"]) {
      if (isDeepStrictEqual(binding[key],actual?.[key])) continue;
      if (!binding[key] || !actual?.[key]) fields.push(key);
      else for (const field of ["id","version","sha256"])
        if (binding[key][field]!==actual[key][field]) fields.push(key+"."+field);
    }
    return {...row,status:"binding-mismatch",fields:fields.length ? fields : ["binding"]};
  });
  const local=voices.every(v=>v.status==="available");
  const canCheckArchive=["offline-cast-state/2",previewFormat,reviewedFormat,pitchFormat].includes(state.format) && !local &&
    voices.every(v=>v.status==="available" || v.status==="missing-bank");
  return {voices,local,canCheckArchive};
}

function requireLocalCast(report) {
  if (report.local) return;
  const issue=report.voices.find(v=>v.status!=="available");
  throw Object.assign(Error("cast: missing or changed route for "+issue.voiceId),{report});
}

// Temporary recast. Reviewed states require a new pronunciation review
// bound to the new singer and the exact saved pitch and timing edits.
export function prepareArchiveRecast(bytes,pin,source,change) {
  const state=readCastState(bytes,pin);
  const {cast,voiceOrder,start,frames,renderProfile}=state;
  const {voiceId,current,selection}=change??{};
  const reviewed=isReviewed(state);
  if ((!reviewed && state.format!=="offline-cast-state/2") || !change ||
      Object.keys(change).length!==(reviewed?4:3) ||
      !voiceOrder.includes(voiceId) || !isDeepStrictEqual(current,cast.voices[voiceId]) ||
      !selection || Object.keys(selection).length!==2 || !selection.binding ||
      typeof selection.route!=="string" || !selection.route.trim() ||
      isDeepStrictEqual(current,selection))
    throw Error("cast: invalid or stale archive recast");
  cast.voices[voiceId]=structuredClone(selection);
  if (reviewed) {
    if (state.languagePolicies===null) {
      // A previously unbound review cannot supply inventories for the
      // unchanged singers. Require the host to bind the entire new cast.
      if (!change.languagePolicies) throw Error("cast: missing complete recast language policies");
      state.languagePolicies=structuredClone(change.languagePolicies);
    } else {
      if (!change.policy) throw Error("cast: missing recast language policy");
      state.languagePolicies[voiceId]=structuredClone(change.policy);
    }
    checkInventories(state,()=>{throw Error("cast: invalid recast language policy");});
  }
  const score=Buffer.from(source);
  return (hello,ticket)=>{
    if (!Number.isSafeInteger(ticket) || ticket<1) throw Error("cast: invalid recast ticket");
    requireLocalCast(inspectLocal(state,score,hello));
    const base={protocol:hello.protocol,ticket,score:score.toString("base64"),cast,renderProfile};
    function guard(plan) {
      return {request:plan.request,accept(reply) {
        const packets=plan.accept(reply);
        const hashes=knownStates(packets);
        for (const id of voiceOrder) {
          if (id!==voiceId && (hashes[id]!==state.packetSha256[id] ||
              reply.voices[id].requestId!==state.requestIds[id]))
            throw Error("cast: recast changed unrelated voice "+id);
        }
        return packets;
      }};
    }
    if (reviewed) {
      const eventPlan=reviewedPlan(state);
      const job={...base,preflight:hello.preflight,languagePolicies:state.languagePolicies,
        ...(eventPlan ? {eventPlan} : {})};
      const references=hello.stateReuse==="ostfpcm1-sha256/1";
      return {request:structuredClone(job),prepare(report,renderTicket,held=undefined) {
        if (!report?.supported) {
          // Resource failures precede pronunciation analysis. Never treat a
          // stale, mixed or partial envelope as a validated review.
          if (report?.protocol===job.protocol && report.ticket===job.ticket &&
              typeof report.error==="string" && report.error &&
              Object.keys(report).every(k=>["protocol","ticket","error","diagnostics"].includes(k)) &&
              Array.isArray(report.diagnostics) && report.diagnostics.length &&
              report.diagnostics.every(d=>d && Object.keys(d).length===2 &&
                typeof d.voiceId==="string" && ["missing-bank","bank-digest-mismatch"].includes(d.code)))
            throw Object.assign(Error(report.error),{diagnostics:structuredClone(report.diagnostics)});
          const checks=receiveCastPreflight(job,report);
          throw Object.assign(Error("cast: unsupported singer selection"),{checks});
        }
        if (held!==undefined && !(held instanceof Map)) throw Error("cast: expected held packet map");
        const plan=reviewedRender(job,report,voiceOrder,renderTicket,start,frames,
          references && held ? {held,state,voiceId} : undefined);
        checkSingerTiming(report,state);
        return guard(plan);
      }};
    }
    const snapshot={...base,start,frames};
    return guard({request:structuredClone(snapshot),accept:reply=>receiveCast(snapshot,reply,voiceOrder)});
  };
}

export function restoreCastState(bytes,pin,score,hello,ticket,approvedPreview=undefined) {
  const state=readCastState(bytes,pin);
  const {cast,voiceOrder,start,frames,renderProfile,packetSha256}=state;
  if (!Number.isSafeInteger(ticket) || ticket<1) throw Error("cast: invalid worker or ticket");
  const report=inspectLocal(state,score,hello);
  const preview=[previewFormat,reviewedFormat,pitchFormat].includes(state.format);
  const capability=hello.hybridPreview;
  let bankRoutes;
  if (preview && approvedPreview!==undefined && capability!==undefined) {
    if (capability?.format!=="registered-bank-recall/1" ||
        capability.projectSha256!==approvedPreview || !Array.isArray(capability.bankRoutes) ||
        new Set(capability.bankRoutes).size!==capability.bankRoutes.length ||
        capability.bankRoutes.some(route=>{
          if (typeof route!=="string" || !route.trim()) return true;
          const local=Object.hasOwn(hello.routes,route);
          if (local===Object.hasOwn(hello.missingBankPins??{},route)) return true;
          const pin=local ? hello.routes[route]?.voicebank?.sha256 : hello.missingBankPins[route];
          return typeof pin!=="string" || !/^[0-9a-f]{64}$/.test(pin);
        }) || report.voices.some(v=>v.status==="missing-bank" && !capability.bankRoutes.includes(v.route)))
      throw Error("cast: wrong hybrid preview registration");
    bankRoutes=new Set(capability.bankRoutes);
  }
  const canLoseBank=report.local && report.voices.some(v=>bankRoutes?.has(v.route));
  const hybrid=approvedPreview!==undefined && preview && (report.canCheckArchive || canLoseBank);
  if (hybrid && (typeof approvedPreview!=="string" || !/^[0-9a-f]{64}$/.test(approvedPreview)))
    throw Error("cast: invalid preview archive approval");
  if (!hybrid) requireLocalCast(report);
  const snapshot={protocol:hello.protocol,ticket,score:score.toString("base64"),cast,
    renderProfile,start,frames};
  if (state.format===previewFormat) snapshot.eventPlan=previewPlan(state);
  if (isReviewed(state)) {
    snapshot.castReview=state.castReview;
    if (state.languagePolicies) snapshot.languagePolicies=state.languagePolicies;
    if (state.boundaryMoves!==null) snapshot.eventPlan=reviewedPlan(state);
  }
  if (hybrid) {
    snapshot.previewSha256=pin;
    snapshot.castBytes=Buffer.from(JSON.stringify(cast)).toString("base64");
  }
  return prepareRecall(snapshot,state,hybrid ? approvedPreview : undefined,packetSha256,bankRoutes);
}

// Local reviewed takes only. A different window has no previous packet
// digests. Keep the original review and all full-score timing receipts.
export function prepareReviewedSeek(bytes,pin,score,hello,ticket,start,frames) {
  sourceWindow(48000,start,frames);
  const state=readCastState(bytes,pin);
  if (!isReviewed(state)) throw Error("cast: seek requires a reviewed take");
  if (state.voiceOrder.length*frames>11520000) throw Error("cast: seek exceeds worker limits");
  const recall=restoreCastState(bytes,pin,score,hello,ticket);
  if (state.start===start && state.frames===frames) return recall;
  const snapshot={...recall.request,start,frames};
  return {request:structuredClone(snapshot),accept(reply) {
    const packets=receiveCast(snapshot,reply,state.voiceOrder);
    checkSavedTiming(snapshot,state,reply);
    return packets;
  }};
}

// One control-thread controller per reviewed take. Selection invalidates
// outstanding audio immediately. The DAW decides when to dispatch (e.g.
// once per UI update) and owns the worker's increasing ticket sequence.
export function createReviewedSeekController(bytes,pin,score,hello) {
  const saved=Buffer.from(bytes), source=Buffer.from(score), greeting=structuredClone(hello);
  const state=readCastState(saved,pin);
  if (!isReviewed(state)) throw Error("cast: seek requires a reviewed take");
  return seekController(state.voiceOrder.length,(ticket,start,frames)=>
    prepareReviewedSeek(saved,pin,source,greeting,ticket,start,frames));
}

function seekController(voices,prepare) {
  let selected=null, active=null, last=0, closed=false;
  function open() {
    if (closed) throw Error("cast: closed seek controller");
  }
  function cancel() {
    selected=null;
    active=null;
  }
  return {
    select(start,frames) {
      open();
      cancel();
      sourceWindow(48000,start,frames);
      if (voices*frames>11520000) throw Error("cast: seek exceeds worker limits");
      selected={start,frames};
    },
    dispatch(ticket) {
      open();
      if (!selected) return null;
      if (!Number.isSafeInteger(ticket) || ticket<=last) throw Error("cast: stale seek ticket");
      const {start,frames}=selected;
      const take=prepare(ticket,start,frames);
      active=take.accept;
      last=ticket;
      selected=null;
      return take.request;
    },
    accept(reply) {
      const ticket=reply?.ticket;
      if (!Number.isSafeInteger(ticket) || ticket<1 || ticket>last)
        throw Error("cast: unexpected seek ticket");
      if (!active || ticket!==last) return null;
      // A rejected current response also consumes the ticket. Never fall
      // back to an older window or expose a partially verified voice set.
      const receive=active;
      active=null;
      return receive(reply);
    },
    cancel,
    close() {
      cancel();
      closed=true;
    }
  };
}

// Internal projection shared by the control-thread player and CLI. Only call
// after accepting the complete reply. This function performs no validation.
export function describeAcceptedCast(packets,reply,pin) {
  return packetReceipt(packets,pin,reply.sourceSha256,reply.storedProjectSha256??null,
    reply.ticket,id=>{
      const {selection,reuse,requestId}=reply.voices[id];
      return {selection,mode:reuse.mode,requestId};
    });
}

// Only for packets returned by the verified archive reader. There was no
// render ticket. Keep the identity of the archived render for each stem.
export function describeStoredCast(packets,state,pin,approved) {
  return packetReceipt(packets,pin,state.cast.sourceSha256,approved,null,id=>({
    selection:state.cast.voices[id],mode:"stored",requestId:state.requestIds[id]
  }));
}

function packetReceipt(packets,stateSha256,sourceSha256,storedProjectSha256,ticket,describe) {
  const voices=[];
  for (const [voiceId,packet] of packets) {
    const {selection,mode,requestId}=describe(voiceId);
    voices.push({voiceId,route:selection.route,binding:structuredClone(selection.binding),
      mode,requestId,packetSha256:sha256(packet)});
  }
  const header=packets.values().next().value;
  return {ticket,sourceSha256,stateSha256,storedProjectSha256,
    rateHz:header.readUInt32LE(8),startFrame:Number(header.readBigUInt64LE(16)),
    frameCount:header.readUInt32LE(12),voices};
}

// Keep the caller's exact transport clock even when several different
// selections use the same interpolation samples.
export function withTransportInterval(receipt,rateHz,startFrame,frameCount) {
  const {start,frames}=sourceWindow(rateHz,startFrame,frameCount);
  if (receipt.rateHz!==48000 || receipt.startFrame!==start || receipt.frameCount!==frames)
    throw Error("cast: transport differs from accepted PCM interval");
  return {...receipt,transport:{rateHz,startFrame,frameCount}};
}

// Async bridge for one DAW playback destination. Each worker owns a ticket
// sequence. Never route a completion by ticket alone across connections.
export function createReviewedSeekPlayer() {
  let binding=null, current=null, closed=false, pendingTransport=null;
  function retire() {
    pendingTransport=null;
    current?.cancel();
    current=null;
  }
  function disconnect() {
    retire();
    binding?.controller.close();
    binding=null;
  }
  function connected() {
    if (!binding) throw Error("cast: no active seek worker");
    return binding;
  }
  async function dispatch(ticket,timeoutMs,candidate,withReceipt) {
    // Pair metadata with this accepted packet group only. No mutable
    // "last result" that another transport request could overwrite.
    function result(packets,reply) {
      if (!withReceipt) return packets;
      const receipt=describeAcceptedCast(packets,reply,binding.pin);
      return {packets,receipt:transport ? withTransportInterval(receipt,...transport) : receipt};
    }
    let {controller,exchange,recover,attach,inspect,reference}=connected();
    if (candidate!==undefined) {
      if (typeof candidate?.exchange!=="function") throw Error("cast: invalid handoff candidate");
      if (candidate.archive===undefined && !reference)
        throw Error("cast: local handoff requires archive recovery and a candidate");
      if (candidate.archive!==undefined && reference)
        throw Error("cast: already using archive recovery");
    }
    if (timeoutMs!==undefined && (!Number.isSafeInteger(timeoutMs) || timeoutMs<1 || timeoutMs>2147483647))
      throw Error("cast: invalid seek timeout");
    const request=controller.dispatch(ticket);
    if (!request) return null;
    const transport=pendingTransport;
    pendingTransport=null;
    const operation={};
    const retired=new Promise(resolve=>{operation.cancel=()=>resolve(null);});
    let timer;
    current=operation;
    try {
      const guards=[retired];
      if (timeoutMs!==undefined) guards.push(new Promise((_,reject)=>{
        timer=setTimeout(()=>reject(Error("cast: seek response timeout")),timeoutMs);
      }));
      const waitFor=result=>Promise.race([...guards,result]);
      const {start,frames}=request;
      if (candidate!==undefined) {
        // Switch in either direction only after the whole group matches
        // the archive. Never reinterpret a worker diagnostic as bank loss.
        const {hello,exchange:send,archive}=candidate;
        const match=archive===undefined ? undefined :
          (await waitFor(import("./play_stored_cast.mjs")))?.matchesStoredCast;
        if (current!==operation) return null;
        const next=attach(hello,send,archive,match);
        next.controller.select(start,frames);
        const job=next.controller.dispatch(ticket);
        const answer=await waitFor(next.exchange(job));
        if (current!==operation) return null;
        if (answer?.ticket!==ticket) throw Error("cast: wrong handoff ticket");
        const packets=next.controller.accept(answer);
        // The archive controller already checks the approved cut on entry.
        if (reference && !isDeepStrictEqual(packets,reference.read(48000,start,frames).packets))
          throw Error("cast: local handoff differs from approved audio");
        controller.close();
        binding=next;
        return result(packets,answer);
      }
      let reply;
      try {
        reply=await waitFor(exchange(request));
      } catch (error) {
        // Only the host transport can report process exit. Never replay a
        // diagnostic, malformed response, timeout or second failed attempt.
        if (current!==operation || !recover || error?.code!=="OSTF_WORKER_EXIT") throw error;
        const next=await waitFor(recover({ticket,start,frames},inspect));
        if (current!==operation) return null;
        if (typeof next?.exchange!=="function" ||
            !Number.isSafeInteger(next.ticket) || next.ticket<=ticket)
          throw Error("cast: invalid replacement worker or ticket");
        const {hello,exchange:send,ticket:retryTicket,archive}=next;
        // Archive decoding and approval happen on the host before recovery.
        const match=archive===undefined ? undefined :
          (await waitFor(import("./play_stored_cast.mjs")))?.matchesStoredCast;
        if (current!==operation) return null;
        const replacement=attach(hello,send,archive,match);
        replacement.controller.select(start,frames);
        const retry=replacement.controller.dispatch(retryTicket);
        controller.close();
        binding=replacement;
        controller=replacement.controller;
        ticket=retryTicket;
        reply=await waitFor(replacement.exchange(retry));
      }
      if (current!==operation) return null;
      if (reply?.ticket!==ticket) throw Error("cast: wrong seek response ticket");
      return result(controller.accept(reply),reply);
    } catch (error) {
      if (current!==operation) return null;
      controller.cancel();
      throw error;
    } finally {
      clearTimeout(timer);
      if (current===operation) current=null;
    }
  }
  return {
    connect(bytes,pin,score,hello,exchange,recover=undefined) {
      disconnect();
      if (closed || typeof exchange!=="function" ||
          (recover!==undefined && typeof recover!=="function"))
        throw Error("cast: invalid seek connection");
      const saved=Buffer.from(bytes), source=Buffer.from(score);
      // The host can inspect several greetings before spending its one
      // retry. Never trust an earlier report in place of the final check.
      const inspect=greeting=>inspectCastState(saved,pin,source,greeting);
      function attach(greeting,send,archive,match) {
        const report=inspect(greeting);
        let controller,reference;
        if (archive===undefined) {
          requireLocalCast(report);
          controller=createReviewedSeekController(saved,pin,source,greeting);
        } else {
          const {handle,approved}=archive??{};
          // A live registration can lose its bank after the greeting.
          if ((!report.canCheckArchive && !report.local) || !match(handle,pin,approved) ||
              greeting.hybridPreview?.projectSha256!==approved)
            throw Error("cast: unverified recovery archive");
          reference=handle;
          const snapshot=structuredClone(greeting);
          controller=seekController(report.voices.length,(ticket,start,frames)=>{
            const plan=handle.prepareSeek(source,snapshot,ticket,48000,start,frames);
            if (plan.request.previewSha256!==pin)
              throw Error("cast: no registered bank for archive recovery");
            return plan;
          });
        }
        return {controller,exchange:send,recover,attach,inspect,reference,pin};
      }
      binding=attach(hello,exchange);
    },
    select(start,frames) {
      retire();
      connected().controller.select(start,frames);
    },
    selectTransport(rateHz,first,count) {
      retire();
      const {controller}=connected();
      controller.cancel();
      const {start,frames}=sourceWindow(rateHz,first,count);
      controller.select(start,frames);
      pendingTransport=[rateHz,first,count];
    },
    dispatch:(ticket,timeoutMs,candidate)=>dispatch(ticket,timeoutMs,candidate,false),
    dispatchWithReceipt:(ticket,timeoutMs,candidate)=>dispatch(ticket,timeoutMs,candidate,true),
    cancel() {
      retire();
      binding?.controller.cancel();
    },
    close() {
      disconnect();
      closed=true;
    }
  };
}

function checkSavedTiming(snapshot,state,reply) {
  if (state.format===pitchFormat && !isDeepStrictEqual(state.pitchReceipt,reply.eventPlan?.pitchEdit))
    throw Error("cast: regenerated pitch timing differs");
  if (snapshot.eventPlan && !isDeepStrictEqual(state.boundaryMoves,reply.eventPlan.moves))
    throw Error("cast: regenerated boundary timing differs");
}

// Internal to the reference receiver and its verified archive reader.
export function prepareRecall(snapshot,state,approval,packetSha256,bankRoutes) {
  const {voiceOrder}=state;
  return {request:structuredClone(snapshot),accept(reply) {
    const packets=receiveCast(snapshot,reply,voiceOrder,approval);
    if (approval && bankRoutes && reply.missingBanks?.some(id=>!bankRoutes.has(state.cast.voices[id].route)))
      throw Error("cast: unregistered bank substitution");
    if (approval && reply.storedProjectSha256 && voiceOrder.some(id=>
        (reply.voices[id].reuse.mode==="stored")!==reply.missingBanks.includes(id)))
      throw Error("cast: wrong preview source");
    checkSavedTiming(snapshot,state,reply);
    if ((state.requestIds && voiceOrder.some(id=>state.requestIds[id]!==reply.voices[id].requestId)) ||
        !isDeepStrictEqual(knownStates(packets),packetSha256))
      throw Error("cast: regenerated audio differs from saved render");
    return packets;
  }};
}

// Start a clean render after a trusted local save. Never forward the old
// preview overlay, held PCM references, patch bases or archive approvals.
export function reopenCast(take,voiceOrder,receipt,saved,hello,ticket) {
  if (take.request.languagePolicies || take.request.eventPlan?.pitchEdit)
    throw Error("cast: saved edit requires a fresh preflight");
  return savedRequest(take,voiceOrder,receipt,saved,hello,ticket);
}

export function reopenScorePreflight(take,voiceOrder,receipt,saved,hello,ticket) {
  const job=savedRequest(take,voiceOrder,receipt,saved,hello,ticket);
  const policies=take.request.languagePolicies;
  if (!job.renderProfile || hello.preflight!=="offline-cast-preflight/1" ||
      (policies && hello.languagePolicies!=="ipa-by-language/1"))
    throw Error("cast: worker lacks saved preflight capability");
  delete job.start;
  delete job.frames;
  job.preflight=hello.preflight;
  if (policies) job.languagePolicies=structuredClone(policies);
  return job;
}

function savedRequest({request,reply,held},voiceOrder,receipt,saved,hello,ticket) {
  const edit=scoreEditRequest(request,reply,voiceOrder,held);
  if (!isDeepStrictEqual(receipt?.pitchEdit,edit.pitchEdit)) throw Error("cast: stale pitch save");
  if (!Buffer.isBuffer(saved) || !saved.length || saved.length>1048576 ||
      receipt?.sourceSha256!==edit.sourceSha256 || receipt.rateHz!==edit.rateHz ||
      receipt.resultSha256===edit.sourceSha256 ||
      receipt.resultSha256!==createHash("sha256").update(saved).digest("hex") ||
      !isDeepStrictEqual(receipt.moves,reply.eventPlan.moves))
    throw Error("cast: stale boundary save");
  if (hello?.protocol!==request.protocol || !Number.isSafeInteger(ticket) || ticket<1)
    throw Error("cast: invalid worker or ticket");
  checkProfile(request,hello);
  const voices=structuredClone(request.cast.voices);
  for (const id of voiceOrder) {
    const {route,binding}=voices[id];
    if (!hello.routes || !Object.hasOwn(hello.routes,route) ||
        !isDeepStrictEqual(hello.routes[route],binding))
      throw Error("cast: missing or changed route for "+id);
  }
  return {protocol:request.protocol,ticket,start:request.start,frames:request.frames,
    ...(request.renderProfile ? {renderProfile:structuredClone(request.renderProfile)} : {}),
    score:saved.toString("base64"),cast:{format:"offline-cast/1",sourceSha256:receipt.resultSha256,voices}};
}

function validReview(value) {
  return value && Object.keys(value).length===2 &&
    [value.reviewSha256,value.bindingSha256].every(x=>typeof x==="string" && /^[0-9a-f]{64}$/.test(x));
}

// Re-audition one singer against the entire edited score. Only the new
// preflight may authorize a render. No previous packet or review is forwarded.
export function prepareSingerPreflight(take,voiceOrder,hello,ticket,change) {
  return singerCandidate(take,voiceOrder,hello,ticket,change).job;
}

function singerCandidate({request,reply,held},voiceOrder,hello,ticket,change) {
  const job=singerPreflightJob(request,voiceOrder,hello,ticket,[change]);
  const saved=saveReviewedCastState(request,reply,voiceOrder,held);
  return {job,voiceId:change.voiceId,saved};
}

// An unrenderable candidate has no reviewed PCM to save. Retain the
// host's active take until the new review and render have both succeeded.
export function retryCastSinger(candidate,report,hello,ticket,change) {
  return retryCastSingers(candidate,report,hello,ticket,[change]);
}

// All changes refer to the same rejected revision. Build only one job,
// checking the final routes together so no intermediate cast is exposed.
export function retryCastSingers(candidate,report,hello,ticket,changes) {
  const checks=receiveCastPreflight(candidate,report);
  const order=Object.keys(candidate.cast.voices);
  if (!Array.isArray(changes) || !changes.length || changes.length>order.length)
    throw Error("cast: invalid singer retry list");
  const seen=new Set();
  for (const change of changes) {
    const {voiceId,sourceSha256,selection,current}=change??{};
    if (!candidate.renderProfile || sourceSha256!==candidate.cast.sourceSha256 ||
        !Object.hasOwn(checks,voiceId) || !checks[voiceId].diagnostics.some(d=>
          ["unsupported-phoneme","unsupported-language","unsupported-language-phoneme"].includes(d.code)))
      throw Error("cast: no matching singer refusal");
    if (seen.has(voiceId)) throw Error("cast: duplicate singer retry");
    seen.add(voiceId);
    if (isDeepStrictEqual(current,selection)) throw Error("cast: unchanged singer selection");
  }
  const job=singerPreflightJob(candidate,order,hello,ticket,changes);
  if (candidate.castBytes!==undefined)
    job.castBytes=Buffer.from(JSON.stringify(job.cast)).toString("base64");
  return job;
}

function singerPreflightJob(request,voiceOrder,hello,ticket,changes) {
  if (!Number.isSafeInteger(ticket) || ticket<=request.ticket)
    throw Error("cast: stale singer ticket");
  if (!request.languagePolicies || hello?.protocol!==request.protocol ||
      hello.preflight!=="offline-cast-preflight/1" || hello.languagePolicies!=="ipa-by-language/1" ||
      (request.eventPlan && request.eventPlan.format!==hello.eventPlan))
    throw Error("cast: missing singer preflight capability");
  checkProfile(request,hello);
  const pitch=request.eventPlan?.pitchEdit;
  if (pitch && (pitch.version===2 ? hello.pitchBatch!=="clip-point-cents/2" :
      hello.pitchEdit!=="clip-point-cents/1")) throw Error("cast: missing singer pitch capability");
  const {protocol,score,renderProfile,cast,languagePolicies,eventPlan}=request;
  const job=structuredClone({protocol,ticket,preflight:hello.preflight,score,renderProfile,
    cast,languagePolicies,...(eventPlan ? {eventPlan} : {})});
  for (const change of changes) {
    const {voiceId,current,selection,policy}=change??{};
    if (typeof voiceId!=="string" || !Object.hasOwn(request.cast.voices,voiceId) ||
        !isDeepStrictEqual(current,request.cast.voices[voiceId]) ||
        !selection || Object.keys(selection).length!==2 || !selection.binding ||
        typeof selection.route!=="string" || !selection.route.trim())
      throw Error("cast: invalid or stale singer selection");
    job.cast.voices[voiceId]=structuredClone(selection);
    job.languagePolicies[voiceId]=structuredClone(policy);
  }
  for (const id of voiceOrder) {
    const {route,binding}=job.cast.voices[id];
    if (!hello.routes || !Object.hasOwn(hello.routes,route) ||
        !isDeepStrictEqual(hello.routes[route],binding))
      throw Error("cast: missing or changed route for "+id);
  }
  checkInventories({...job,voiceOrder},()=>{throw Error("cast: invalid singer language policy");});
  return job;
}

// Compare the same window, including every unaffected stem. The host keeps
// the prior take until accept succeeds. Public request copies are disposable.
class EvictedSingerPacket extends Error {}

function checkSingerTiming(report,state) {
  if (!isDeepStrictEqual(report.moves,state.boundaryMoves??[]) ||
      !isDeepStrictEqual(report.pitchEdit,state.pitchReceipt))
    throw Error("cast: singer changed edit timing");
}

export function prepareSingerAudition(take,voiceOrder,hello,ticket,change) {
  const {job,voiceId,saved}=singerCandidate(take,voiceOrder,hello,ticket,change);
  const state=JSON.parse(saved.bytes);
  const reuse=hello.stateReuse==="ostfpcm1-sha256/1";
  function prepare(report,renderTicket,held=undefined) {
    if (held!==undefined && !(held instanceof Map)) throw Error("cast: expected held packet map");
    const trial=reviewedRender(job,report,state.voiceOrder,renderTicket,state.start,state.frames,
      reuse && held ? {held,state,voiceId} : undefined);
    checkSingerTiming(report,state);
    return {request:trial.request,accept(reply) {
      const packets=trial.accept(reply);
      const hashes=knownStates(packets);
      for (const id of state.voiceOrder)
        if (id!==voiceId && hashes[id]!==state.packetSha256[id])
          throw Error("cast: singer changed unrelated PCM for "+id);
      return packets;
    }};
  }
  async function render(report,nextTicket,exchange,held=undefined) {
    if (typeof nextTicket!=="function" || typeof exchange!=="function")
      throw Error("cast: expected ticket and exchange callbacks");
    const review=structuredClone(report);
    let plan=prepare(review,nextTicket(),held);
    for (let attempt=0;;attempt++) {
      const reply=structuredClone(await exchange(structuredClone(plan.request)));
      try {
        const packets=plan.accept(reply);
        // References now resolve against this accepted window. The host may
        // retire the older map without breaking a subsequent save or switch.
        return {request:plan.request,reply,held:packets,packets,retried:attempt===1};
      } catch (error) {
        if (attempt || !(error instanceof EvictedSingerPacket)) throw error;
        const fresh=nextTicket();
        if (!Number.isSafeInteger(fresh) || fresh<=plan.request.ticket)
          throw Error("cast: stale singer retry ticket");
        plan=prepare(review,fresh);
      }
    }
  }
  return {request:structuredClone(job),prepare,render};
}

// One session per independent host editor. A new valid selection supersedes
// preflight, render and any full retry together, even on a slow transport.
export function createSingerAuditionSession() {
  let active,lastTicket=0;
  function cancel() {
    const previous=active;
    active=undefined;
    previous?.abort();
  }
  async function run(take,voiceOrder,hello,change,nextTicket,exchange,held=undefined) {
    if (typeof nextTicket!=="function" || typeof exchange!=="function" ||
        (held!==undefined && !(held instanceof Map))) throw Error("cast: invalid singer session arguments");
    const ticket=nextTicket();
    const trial=prepareSingerAudition(take,voiceOrder,hello,ticket,change);
    if (ticket<=lastTicket) throw Error("cast: stale singer session ticket");
    lastTicket=ticket;
    const previous=active,controller=new AbortController();
    const {signal}=controller;
    active=controller;
    previous?.abort();
    // Abort listeners may synchronously install a newer selection.
    signal.throwIfAborted();
    function allocate() {
      signal.throwIfAborted();
      const fresh=nextTicket();
      signal.throwIfAborted();
      if (!Number.isSafeInteger(fresh) || fresh<=lastTicket)
        throw Error("cast: stale singer session ticket");
      lastTicket=fresh;
      return fresh;
    }
    async function send(request) {
      signal.throwIfAborted();
      let stop;
      const aborted=new Promise((_,reject)=>{
        stop=()=>reject(signal.reason);
        signal.addEventListener("abort",stop,{once:true});
      });
      try {
        const operation=Promise.resolve().then(()=>{
          signal.throwIfAborted();
          return exchange(request,signal);
        });
        const reply=await Promise.race([operation,aborted]);
        signal.throwIfAborted();
        return reply;
      } finally {
        signal.removeEventListener("abort",stop);
      }
    }
    const report=await send(structuredClone(trial.request));
    signal.throwIfAborted();
    const checks=receiveCastPreflight(trial.request,report);
    if (!report.supported) throw Object.assign(Error("cast: unsupported singer selection"),{checks});
    const result=await trial.render(report,allocate,send,held);
    signal.throwIfAborted();
    return {...result,isCurrent:()=>active===controller};
  }
  return {run,cancel};
}

// Only bound startup. Never install a late greeting, even if the launcher
// ignores cancellation. After timeout, cleanup is observed separately so an
// unresponsive launcher cannot hold the editor or hub open indefinitely.
async function openBankWorker(open,args,controller,timeoutMs) {
  let timer;
  const opening=Promise.resolve(open(args,controller.signal));
  const deadline=new Promise((_,reject)=>{
    timer=setTimeout(()=>{
      const cleanup=opening.then(async worker=>{
        try {
          await worker.close();
          return {status:"closed"};
        } catch (error) { return {status:"close-failed",error}; }
      },error=>({status:"rejected",error}));
      const timeout=Object.assign(Error("cast: bank startup timed out"),{
        name:"TimeoutError",code:"OSTF_BANK_STARTUP_TIMEOUT",timeoutMs,cleanup
      });
      reject(timeout);
      controller.abort(timeout);
    },timeoutMs);
  });
  try { return await Promise.race([opening,deadline]); }
  finally { clearTimeout(timer); }
}

// Control-thread conversion from verified 48 kHz OSTFPCM1 to per-voice
// transport buffers. Anchor the phase to the absolute host frame so adjacent
// blocks and random seeks use identical interpolation samples.
function storedTransport(handle,isCurrent,voiceCount) {
  function readTransport(rateHz,first,count) {
    if (!isCurrent()) throw Error("cast: stale stored transport");
    const {start,frames,packets}=handle.read(rateHz,first,count);
    const phase=Number(BigInt(first)*48000n-BigInt(start)*BigInt(rateHz));
    const pcmF32LE=new Map();
    for (const [id,packet] of packets) {
      const output=Buffer.alloc(count*4);
      for (let j=0,tick=phase;j<count;j++,tick+=48000) {
        const offset=24+2*Math.floor(tick/rateHz),r=tick%rateHz;
        const a=packet.readInt16LE(offset),b=r ? packet.readInt16LE(offset+2) : a;
        output.writeFloatLE((a*(rateHz-r)+b*r)/(32768*rateHz),4*j);
      }
      pcmF32LE.set(id,output);
    }
    return {rateHz,first,count,source:{rateHz:48000,start,frames,packets},pcmF32LE,isCurrent};
  }
  function checkLoop(rateHz,first,count,loopStart,loopEnd) {
    if (!isCurrent()) throw Error("cast: stale stored transport");
    if (![first,count,loopStart,loopEnd].every(Number.isSafeInteger) ||
        loopStart<0 || first<loopStart || first>=loopEnd || count<1 || count>2880000)
      throw Error("cast: invalid transport loop");
    // Validate even the unvisited edges, including the final sample's
    // interpolation neighbor. A short read need not decode the entire loop.
    const head=sourceWindow(rateHz,loopStart,1),last=sourceWindow(rateHz,loopEnd-1,1);
    if (head.start<handle.firstFrame || last.start+last.frames>handle.endFrame)
      throw Error("cast: outside stored loop");
  }
  function readLoop(rateHz,first,count,loopStart,loopEnd) {
    checkLoop(rateHz,first,count,loopStart,loopEnd);
    const length=loopEnd-loopStart,initial=Math.min(count,loopEnd-first);
    const prefix=readTransport(rateHz,first,initial).pcmF32LE;
    if (count*prefix.size>11520000) throw Error("cast: loop packet limit");
    const pcmF32LE=new Map();
    // At most two reads, even for a one-frame loop. Each return to the
    // loop start uses its original absolute interpolation phase.
    const repeat=count>initial ? readTransport(rateHz,loopStart,Math.min(count-initial,length)).pcmF32LE : null;
    for (const [id,part] of prefix) {
      if (!repeat) pcmF32LE.set(id,part);
      else {
        const output=Buffer.alloc(count*4);
        part.copy(output);
        output.fill(repeat.get(id),part.length);
        pcmF32LE.set(id,output);
      }
    }
    const position=first-loopStart+count;
    return {rateHz,first,count,loopStart,loopEnd,wraps:Math.floor(position/length),
      nextFrame:loopStart+position%length,pcmF32LE,isCurrent};
  }
  // Each transport owns its read-ahead. A seek retires even blocks handed
  // to the host earlier, including a seek back to the very same coordinates.
  function createQueue() {
    let position,closed=false,samples=0;
    const pending=[];
    function check() {
      if (closed) throw Error("cast: closed transport queue");
      if (!isCurrent()) {
        pending.length=0;
        throw Error("cast: stale stored transport");
      }
    }
    function seek(rateHz,first,loopStart,loopEnd) {
      check();
      const looping=loopStart!==undefined || loopEnd!==undefined;
      if (looping) checkLoop(rateHz,first,1,loopStart,loopEnd);
      else {
        const {start,frames}=sourceWindow(rateHz,first,1);
        if (start<handle.firstFrame || start+frames>handle.endFrame)
          throw Error("cast: outside stored window");
      }
      // Only a valid replacement may discard already prepared audio.
      position={rateHz,next:first,looping,loopStart,loopEnd};
      pending.length=0;
      samples=0;
    }
    function enqueue(count) {
      check();
      if (!position) throw Error("cast: seek before enqueue");
      if (!Number.isSafeInteger(count) || count<1 || pending.length>=64 ||
          count*voiceCount>11520000-samples) throw Error("cast: transport queue limit");
      const {rateHz,next:first,looping,loopStart,loopEnd}=position;
      const block=looping ? readLoop(rateHz,first,count,loopStart,loopEnd)
        : readTransport(rateHz,first,count);
      const nextFrame=looping ? block.nextFrame : first+count;
      pending.push({rateHz,first,count,nextFrame,wraps:block.wraps??0,pcmF32LE:block.pcmF32LE});
      samples+=count*voiceCount;
      position.next=nextFrame;
      return nextFrame;
    }
    function peek(rateHz,first,count) {
      check();
      const block=pending[0];
      if (!block) throw Error("cast: empty transport queue");
      if (block.rateHz!==rateHz || block.first!==first || block.count!==count)
        throw Error("cast: unexpected transport interval");
      if (position.busy) throw Error("cast: handoff in progress");
      return block;
    }
    // Only the host commits playback. A receiver prepares a private copy
    // and acknowledges the complete packet, including its one-use ID.
    async function deliver(rateHz,first,count,prepare) {
      const block=peek(rateHz,first,count);
      const selected=position;
      const {nextFrame,wraps,pcmF32LE}=block;
      const header={format:"queued-voices/1",id:randomUUID(),rateHz,first,count,
        nextFrame,wraps,voices:[...pcmF32LE.keys()]};
      const packet=Buffer.concat([Buffer.from(JSON.stringify(header)+"\n"),...pcmF32LE.values()]);
      const expected={id:header.id,sha256:createHash("sha256").update(packet).digest("hex")};
      selected.busy=true;
      try {
        const receipt=await prepare(packet);
        if (!isDeepStrictEqual(receipt,expected)) throw Error("cast: invalid queue receipt");
      } finally {
        selected.busy=false;
      }
      if (selected!==position || !isCurrent()) throw Error("cast: stale queue receipt");
      return {...take(rateHz,first,count),receipt:expected};
    }
    function take(rateHz,first,count) {
      const block=peek(rateHz,first,count);
      const selected=position;
      pending.shift();
      samples-=count*voiceCount;
      return {...block,isCurrent:()=>!closed && selected===position && isCurrent()};
    }
    // A retry must still belong to the original seek, even at identical coordinates.
    function deliverGuarded(rateHz,first,count,prepare) {
      const selected=position;
      return deliver(rateHz,first,count,packet=>
        prepare(packet,()=>!closed && position===selected && isCurrent()));
    }
    return {seek,enqueue,take,deliver,deliverGuarded,close() {
      closed=true;
      position=undefined;
      pending.length=0;
      samples=0;
    }};
  }
  return {isCurrent,firstFrame:handle.firstFrame,endFrame:handle.endFrame,readTransport,readLoop,createQueue};
}

// A single serial JSONL stream is shared by independent editor sessions.
// Cancelled writes must still consume their reply before the next write.
export function createSharedSingerWorker(hello,exchange,lastTicket=0,limits=undefined) {
  if (limits!==undefined && (!limits || typeof limits!=="object" || Array.isArray(limits) ||
      Object.keys(limits).some(key=>key!=="preflightMs" && key!=="renderMs") ||
      ![limits.preflightMs,limits.renderMs].every(ms=>Number.isSafeInteger(ms) && ms>=1 && ms<=2147483647)))
    throw Error("cast: invalid shared singer deadlines");
  const deadlines=limits && {preflight:limits.preflightMs,render:limits.renderMs};
  if (hello?.protocol!=="offline-cast-worker/1" || typeof exchange!=="function" ||
      !Number.isSafeInteger(lastTicket) || lastTicket<0)
    throw Error("cast: invalid shared singer worker");
  const greeting=structuredClone(hello),editors=new Set(),running=new Set(),launches=new Set();
  let closing;
  function drain(records) {
    return Promise.all(records.map(record=>record.done)).then(results=>{
      const errors=results.filter(result=>result.failed).map(result=>result.error);
      if (errors.length) throw new AggregateError(errors,"cast: bank worker cleanup failed");
    });
  }
  let tail=Promise.resolve(),failure,closed=false,lastSent=lastTicket,connection={};
  function available() {
    if (failure) throw failure;
    if (closed) throw Error("cast: shared singer worker closed");
  }
  function allocate() {
    available();
    if (lastTicket===Number.MAX_SAFE_INTEGER) throw Error("cast: singer tickets exhausted");
    return ++lastTicket;
  }
  async function exchangeTimed(job) {
    const phase=Object.hasOwn(job,"preflight")?"preflight":"render";
    const timeoutMs=deadlines[phase],ticket=job.ticket;
    // A per-write deadline is independent of the editor signal. A cancelled
    // editor must still drain the serial reply or retire the entire stream.
    const controller=new AbortController();
    let timer;
    const deadline=new Promise((_,reject)=>{
      timer=setTimeout(()=>{
        const error=Object.assign(Error("cast: shared singer "+phase+" timed out"),{
          name:"TimeoutError",code:"OSTF_SINGER_TIMEOUT",phase,ticket,timeoutMs
        });
        connection.timeout={error,phase,ticket,timeoutMs};
        failure=error;
        reject(error);
        controller.abort(error);
      },timeoutMs);
    });
    try { return await Promise.race([exchange(job,controller.signal),deadline]); }
    finally { clearTimeout(timer); }
  }
  function send(job,signal) {
    const operation=tail.then(async()=>{
      signal.throwIfAborted();
      available();
      const ticket=job.ticket;
      if (ticket<=lastSent) throw Error("cast: out-of-order singer ticket");
      lastSent=ticket;
      try {
        const reply=await (deadlines ? exchangeTimed(job) : exchange(job));
        if (reply?.protocol!==greeting.protocol || reply.ticket!==ticket)
          throw Error("cast: shared singer reply mismatch");
        return reply;
      } catch (error) {
        // The stream may now be misaligned. Reopen it before further use.
        failure=error instanceof Error ? error : Error("cast: shared singer transport lost");
        throw failure;
      }
    });
    tail=operation.then(()=>{},()=>{});
    return operation;
  }
  function editor() {
    available();
    const session=createSingerAuditionSession();
    editors.add(session);
    async function runSelection(take,order,change,held,dispatch) {
      available();
      if (!editors.has(session)) throw Error("cast: singer editor closed");
      const prior=take?.request?.ticket;
      if (!Number.isSafeInteger(prior) || prior<1) throw Error("cast: invalid prior ticket");
      lastTicket=Math.max(lastTicket,prior);
      const attempt=session.run(take,order,greeting,change,allocate,dispatch,held);
      running.add(attempt);
      try { return await attempt; }
      finally { running.delete(attempt); }
    }
    async function runWithFallback(take,order,change,archive,held) {
      const {handle,approved}=archive??{};
      const saved=saveReviewedCastState(take.request,take.reply,order,take.held);
      const origin=connection;
      let renderTicket,selection;
      try {
        const result=await runSelection(take,order,change,held,(job,signal)=>{
          selection=signal;
          if (!Object.hasOwn(job,"preflight")) renderTicket=job.ticket;
          return send(job,signal);
        });
        return {...result,mode:"live"};
      } catch (error) {
        // A queued editor can receive the same failure. Only the editor
        // whose render actually timed out may recover this reviewed window.
        const event=origin.timeout;
        if (!event || event.error!==error || event.phase!=="render" || event.ticket!==renderTicket)
          throw error;
        const isCurrent=()=>!closed && connection===origin && failure===error && !selection.aborted;
        const {matchesStoredCast}=await import("./play_stored_cast.mjs");
        if (!isCurrent()) throw Error("cast: stale timeout playback",{cause:error});
        if (!matchesStoredCast(handle,saved.sha256,approved))
          throw Error("cast: unverified timeout archive",{cause:error});
        const state=JSON.parse(saved.bytes);
        return {mode:"stored",...storedTransport(handle,isCurrent,state.voiceOrder.length),packets:handle.saved(),rateHz:48000,
          start:state.start,frames:state.frames,cast:state.cast,stateSha256:saved.sha256,
          storedProjectSha256:approved,timeout:{phase:event.phase,ticket:event.ticket,timeoutMs:event.timeoutMs}};
      }
    }
    return {
      run:(take,order,change,held)=>runSelection(take,order,change,held,send),
      runWithFallback,
      cancel:session.cancel,
      close() { editors.delete(session); session.cancel(); }
    };
  }
  // Only replace a failed stream. A different capability set needs a new
  // host review. Never replay queued edits against the new process.
  async function reconnect(nextHello,nextExchange) {
    return reconnectIfCurrent(nextHello,nextExchange,()=>true);
  }
  async function reconnectIfCurrent(nextHello,nextExchange,current,winner) {
    if (closed || !failure) throw Error("cast: expected a failed open singer worker");
    if (typeof nextExchange!=="function" || nextExchange===exchange ||
        !isDeepStrictEqual(greeting,nextHello))
      throw Error("cast: incompatible replacement singer worker");
    const failedConnection=connection;
    await Promise.allSettled([...running,tail]);
    if (closed || !failure || connection!==failedConnection || !current())
      throw Error("cast: superseded singer reconnect");
    connection={};
    exchange=nextExchange;
    failure=undefined;
    // Once transferred, the host owns the worker and its startup signal.
    if (winner) launches.delete(winner);
    for (const record of [...launches]) record.controller.abort();
  }
  // Playback is explicitly scoped to the reviewed take. It neither accepts
  // the degraded worker nor turns a pending singer change into a saved edit.
  function inspectMissing(nextHello,bytes,pin,score) {
    if (closed || !failure) throw Error("cast: expected a failed open singer worker");
    const failedConnection=connection;
    const state=readCastState(bytes,pin);
    requireLocalCast(inspectLocal(state,score,greeting));
    const report=inspectLocal(state,score,nextHello);
    if (!report.canCheckArchive) throw Object.assign(Error("cast: expected missing saved bank"),{report});
    const expected=structuredClone(greeting);
    const missing=report.voices.filter(row=>row.status==="missing-bank").map(({voiceId,route})=>{
      const {singer,voicebank}=state.cast.voices[voiceId].binding;
      delete expected.routes[route];
      expected.missingBankPins={...expected.missingBankPins,[route]:voicebank.sha256};
      return {voiceId,route,singer,voicebank};
    });
    if (!isDeepStrictEqual(expected,nextHello))
      throw Error("cast: incompatible fallback worker");
    return {failedConnection,state,missing};
  }
  function bankRecovery(nextHello,bytes,pin,score) {
    const {failedConnection,missing}=inspectMissing(nextHello,bytes,pin,score);
    const groups=new Map();
    for (const {voiceId,route,singer,voicebank} of missing) {
      const digest=voicebank.sha256;
      if (!groups.has(digest)) groups.set(digest,{voicebank,uses:[]});
      const group=groups.get(digest);
      if (!isDeepStrictEqual(group.voicebank,voicebank))
        throw Error("cast: conflicting voicebank identity");
      group.uses.push({voiceId,route,singer});
    }
    const isCurrent=()=>!closed && !!failure && connection===failedConnection;
    const savedBytes=Buffer.from(bytes),savedScore=Buffer.from(score);
    let accepted=new Map(),launchArgs,latest;
    const owner={};
    function cancel() {
      latest=undefined;
      const pending=[...launches].filter(record=>record.owner===owner);
      const result=drain(pending);
      for (const record of pending) record.controller.abort();
      return result;
    }
    function verifiedArgs(locations) {
      const args=[],seen=new Set();
      for (const [digest,group] of groups) {
        if (!locations.has(digest)) continue;
        const path=locations.get(digest);
        if (typeof path!=="string" || !isAbsolute(path)) throw Error("cast: expected absolute bank path");
        const fd=openSync(path,"r");
        try {
          const stat=fstatSync(fd);
          if (!stat.isFile() || stat.size>16384) throw Error("cast: invalid formant bank size");
          const data=Buffer.alloc(stat.size+1);
          if (readSync(fd,data)!==stat.size || sha256(data.subarray(0,stat.size))!==digest)
            throw Error("cast: relocated bank digest mismatch");
        } finally { closeSync(fd); }
        for (const {route} of group.uses) {
          if (seen.has(route)) continue;
          seen.add(route);
          args.push("--bank",route,path,digest);
        }
      }
      return args;
    }
    function registrations(locations) {
      if (!isCurrent()) throw Error("cast: stale bank recovery");
      if (!(locations instanceof Map) || locations.size!==groups.size ||
          [...locations.keys()].some(key=>!groups.has(key)))
        throw Error("cast: expected one location per missing bank");
      return verifiedArgs(locations);
    }
    function stage(locations) {
      if (!isCurrent()) throw Error("cast: stale bank recovery");
      if (!(locations instanceof Map) || !locations.size) throw Error("cast: expected bank locations");
      const pending=new Map(accepted);
      for (const [digest,path] of locations) {
        if (!groups.has(digest)) throw Error("cast: unknown bank selection");
        pending.set(digest,path);
      }
      // Recheck even earlier files before issuing a new launch plan. Commit
      // only after every selected file has passed, including replacements.
      const args=verifiedArgs(pending);
      const remaining=[...groups].filter(([key])=>!pending.has(key)).map(([,row])=>row);
      accepted=pending;
      launchArgs=remaining.length ? undefined : args.slice();
      const previous=latest;
      latest=undefined;
      previous?.controller.abort();
      return {args,remaining:structuredClone(remaining),ready:remaining.length===0};
    }
    async function launch(open,timeoutMs=180000) {
      if (!isCurrent()) throw Error("cast: stale bank recovery");
      if (!launchArgs || typeof open!=="function") throw Error("cast: incomplete bank launch");
      if (!Number.isSafeInteger(timeoutMs) || timeoutMs<1 || timeoutMs>2147483647)
        throw Error("cast: invalid bank startup timeout");
      let finish;
      const previous=latest;
      const token={owner,controller:new AbortController(),done:new Promise(resolve=>{finish=resolve;})};
      latest=token;
      launches.add(token);
      try {
        previous?.controller.abort();
        token.controller.signal.throwIfAborted();
        return await start(open,token,timeoutMs);
      } finally {
        if (latest===token) latest=undefined;
        launches.delete(token);
        finish({failed:token.failed,error:token.error});
      }
    }
    async function start(open,token,timeoutMs) {
      const current=()=>isCurrent() && latest===token;
      const worker=await openBankWorker(open,launchArgs.slice(),token.controller,timeoutMs);
      let connected=false,lost;
      try {
        if (!current()) throw Error("cast: stale bank launch");
        if (typeof worker?.close!=="function" || typeof worker.exchange!=="function")
          throw Error("cast: invalid replacement worker");
        if (isDeepStrictEqual(worker.hello,greeting)) {
          await reconnectIfCurrent(worker.hello,(...args)=>worker.exchange(...args),current,token);
          connected=true;
          return {mode:"connected",worker};
        }
        // Check the actual worker greeting, including every previously
        // available binding. A different digest cannot qualify as missing.
        lost=inspectMissing(worker.hello,savedBytes,pin,savedScore).missing;
      } finally {
        if (!connected) {
          try { await worker?.close?.(); }
          catch (error) { token.failed=true;token.error=error;throw error; }
        }
      }
      if (!current()) throw Error("cast: stale bank launch");
      const missing=new Set(lost.map(row=>row.voicebank.sha256));
      if (lost.some(row=>!groups.get(row.voicebank.sha256)?.uses.some(use=>
          use.voiceId===row.voiceId && use.route===row.route)))
        throw Error("cast: unexpected missing bank");
      for (const digest of missing) accepted.delete(digest);
      launchArgs=undefined;
      return {mode:"missing",remaining:structuredClone([...missing].map(key=>groups.get(key)))};
    }
    return {banks:structuredClone([...groups.values()]),isCurrent,registrations,stage,launch,cancel};
  }
  async function fallback(nextHello,bytes,pin,score,archive) {
    const {failedConnection,state,missing}=inspectMissing(nextHello,bytes,pin,score);
    if (archive===undefined) return {mode:"missing",missing};
    const {handle,approved}=archive??{};
    const {matchesStoredCast}=await import("./play_stored_cast.mjs");
    if (closed || !failure || connection!==failedConnection) throw Error("cast: stale singer fallback");
    if (!matchesStoredCast(handle,pin,approved)) throw Error("cast: unverified singer archive");
    return {mode:"stored",missing,packets:handle.saved(),start:state.start,frames:state.frames,
      rateHz:48000,...storedTransport(handle,()=>!closed && !!failure && connection===failedConnection,state.voiceOrder.length)};
  }
  return {editor,reconnect,fallback,bankRecovery,close() {
    if (closing) return closing;
    closed=true;
    const pending=[...launches];
    closing=Promise.allSettled([tail,drain(pending)]).then(([,cleanup])=>{
      if (cleanup.status==="rejected") throw cleanup.reason;
    });
    for (const session of editors) session.cancel();
    editors.clear();
    for (const record of pending) record.controller.abort();
    return closing;
  }};
}

// Retain the reviewed candidate on the control thread. The next ticket and
// region are independent of the score-wide negotiation.
export function prepareReviewedCast(candidate,report,voiceOrder,ticket,start,frames) {
  return reviewedRender(candidate,report,voiceOrder,ticket,start,frames);
}

function reviewedRender(candidate,report,voiceOrder,ticket,start,frames,reuse) {
  receiveCastPreflight(candidate,report);
  if (!report.supported || !candidate.renderProfile || !validReview(report.castReview))
    throw Error("cast: no approved pronunciation review");
  if (!Number.isSafeInteger(ticket) || ticket<=candidate.ticket) throw Error("cast: stale ticket");
  sourceWindow(48000,start,frames);
  const order=[...voiceOrder];
  if (!order.length || new Set(order).size!==order.length ||
      order.length!==Object.keys(candidate.cast.voices).length ||
      order.some(id=>!Object.hasOwn(candidate.cast.voices,id)) || order.length*frames>11520000)
    throw Error("cast: wrong voice set");
  const snapshot=structuredClone({...candidate,ticket,start,frames,castReview:report.castReview});
  delete snapshot.preflight;
  if (reuse) {
    // A held packet only authorizes a transport reference, never a new review.
    // Retain the host map so receiveCast can also detect eviction or mutation.
    const entries=[];
    for (const id of order) {
      if (id===reuse.voiceId || !reuse.held.has(id)) continue;
      const bytes=reuse.held.get(id);
      const pin=reuse.state.packetSha256[id];
      if (!Buffer.isBuffer(bytes) || bytes.length!==24+2*frames || sha256(bytes)!==pin)
        throw Error("cast: stale held packet for "+id);
      entries.push([id,pin]);
    }
    if (entries.length) snapshot.knownStates=Object.fromEntries(entries);
  }
  const pitch=structuredClone(report.pitchEdit);
  const moves=structuredClone(report.moves);
  return {request:structuredClone(snapshot),accept(reply) {
    const packets=receiveCast(snapshot,reply,order,undefined,reuse?.held);
    if (!isDeepStrictEqual(pitch,reply.eventPlan?.pitchEdit))
      throw Error("cast: pitch point differs from preflight");
    if (!isDeepStrictEqual(moves,reply.eventPlan?.moves??[]))
      throw Error("cast: boundary timing differs from preflight");
    return packets;
  }};
}

// Local timed-xsampa/1 subset from phoneme-window/candidates.py. This
// worker takes explicit events only, with no approximation or choice rules.
const xsampaPhones=new Map([
  ["s", "s"],["a", "a"],["i", "i"],["M", "ɯ"],["A", "ɑ"],["t", "t"],
  ["m", "m"],["n", "n"],["e", "e"],["o", "o"],["u", "u"],["y", "y"],
  ["E", "ɛ"],["h", "h"],["z", "z"],["k", "k"],["p", "p"],["s\\", "ɕ"],
  ["p\\", "ɸ"],["C", "ç"],["4", "ɾ"],["r", "r"],["r\\", "ɹ"],["S", "ʃ"],
  ["Z", "ʒ"],["T", "θ"],["D", "ð"],["I", "ɪ"],["U", "ʊ"],["{", "æ"],
  ["@", "ə"],["V", "ʌ"],["N", "ŋ"],["J", "ɲ"],["b", "b"],["d", "d"],
  ["f", "f"],["v", "v"],["l", "l"],["w", "w"],["j", "j"],["x", "x"],
  ["G", "ɣ"],["B", "β"],["g", "ɡ"],
]);
function projectedPhone(e) {
  if ("namespace" in e) return undefined;
  return e.alphabet==="ipa"?e.symbol:e.alphabet==="xsampa"?xsampaPhones.get(e.symbol):undefined;
}

// Unlike a PCM reply, this covers the complete candidate score and cast.
export function receiveCastPreflight(request,reply) {
  const fail=()=>{throw Error("cast: invalid pronunciation preflight");};
  if (request.protocol!=="offline-cast-worker/1" || reply.protocol!==request.protocol ||
      request.preflight!=="offline-cast-preflight/1" || reply.preflight!==request.preflight ||
      !Number.isSafeInteger(request.ticket) || request.ticket<1 || request.ticket!==reply.ticket ||
      "error" in reply || "voices" in reply || reply.rateHz!==48000 ||
      request.cast.sourceSha256!==reply.sourceSha256 ||
      sha256(Buffer.from(request.score,"base64"))!==reply.sourceSha256) fail();
  checkProfile(request,reply);
  const moves=request.eventPlan?.moves??[];
  if (!isDeepStrictEqual(request.languagePolicies,reply.languagePolicies)) fail();
  const ids=Object.keys(request.cast.voices);
  if (!ids.length || Object.keys(reply.checks??{}).length!==ids.length) fail();
  const score=JSON.parse(Buffer.from(request.score,"base64"));
  const events=new Map(ids.map(id=>[id,new Map()]));
  const notation=new Map(ids.map(id=>[id,new Map()]));
  // Decide whether projection stopped from the pinned input, not a
  // worker's error code. Timing and language checks depend on this.
  for (const track of score.tracks) for (const clip of track.clips??[])
    for (const perf of clip.vocalPerformances??[]) for (const e of perf.phonemeEvents??[]) {
      const voice=events.get(perf.voiceId);
      if (!voice) continue;
      if (voice.has(e.id)) fail();
      voice.set(e.id,e);
      if (projectedPhone(e)===undefined)
        notation.get(perf.voiceId).set(e.id,{trackId:track.id,clipId:clip.id,performanceId:perf.id,
          code:e.alphabet==="xsampa" && !("namespace" in e)?"unmapped-token":"unsupported-notation"});
    }
  const unmapped=ids.some(id=>notation.get(id).size);
  if (!unmapped || reply.pitchEdit!==undefined) checkPitchPoint(request,reply.pitchEdit,score);
  // Projection stops before timing resolution on invalid notation.
  if (!Array.isArray(reply.moves) || reply.moves.length!==(unmapped?0:moves.length)) fail();
  for (const [i,m] of (unmapped?[]:moves).entries()) {
    const r=reply.moves[i];
    if (!r || r.actualFrame!==m.toFrame || r.errorFrames!==0 ||
        !Number.isSafeInteger(r.fromTick) || !Number.isSafeInteger(r.toTick) ||
        Object.keys(m).some(k=>r[k]!==m[k])) fail();
  }
  // Mirror _map_phones: only a single IPA language and a matching
  // symbol resolve the event. Never guess from the display text.
  const readings=new Map();
  for (const unit of score.lyrics?.units??[]) {
    const ipa=(unit.phonetics??[]).filter(v=>v.alphabet==="ipa");
    const languages=new Set(ipa.map(v=>v.language??null));
    if (languages.size===1)
      readings.set(unit.id,{language:ipa[0].language??null,symbols:new Set(ipa.flatMap(v=>v.symbols))});
  }
  let blocked=false, unchecked=false;
  for (const id of ids) {
    const row=reply.checks[id];
    if (!row || !isDeepStrictEqual(row.selection,request.cast.voices[id]) ||
        !Array.isArray(row.diagnostics) || !["supported","unchecked","blocked"].includes(row.status) ||
        (row.status==="blocked")!==Boolean(row.diagnostics.length)) fail();
    if (row.status==="supported" && (!row.engineId || row.eventCount!==events.get(id).size)) fail();
    const expected=new Map();
    if (request.languagePolicies) {
      const inventory=request.languagePolicies[id];
      if (!unmapped) for (const e of events.get(id).values()) {
        const requested=projectedPhone(e);
        if (!requested) fail();
        const reading=readings.get(e.unitId);
        const language=reading?.symbols.has(requested)?reading.language:null;
        const tokens=inventory.ipaByLanguage;
        const code=!language?"unresolved-language":
          !Object.hasOwn(tokens,language)?"unsupported-language":
          !tokens[language].includes(requested)?"unsupported-language-phoneme":null;
        if (code) expected.set(e.id,{language,requested,code});
      }
      if (!isDeepStrictEqual(inventory?.singerBinding,row.selection.binding)) fail();
      const langFailed=row.diagnostics.some(d=>["unsupported-language","unsupported-language-phoneme",
        "unresolved-language"].includes(d.code));
      const phoneFailed=row.diagnostics.some(d=>d.code==="unsupported-phoneme");
      if (row.languageStatus!==(unmapped?"unchecked":langFailed?"blocked":"supported") ||
          row.phonemeStatus!==(unmapped?"unchecked":phoneFailed?"blocked":"supported")) fail();
    } else if ("languageStatus" in row && row.languageStatus!=="not-declared") fail();
    if (row.status==="unchecked") unchecked=true;
    const pending=notation.get(id);
    if (unmapped && (row.status!==(pending.size?"blocked":"unchecked") ||
        row.phonemeStatus!=="unchecked" || "engineId" in row || "eventCount" in row)) fail();
    const phones=new Set();
    for (const issue of row.diagnostics) {
      const e=events.get(id).get(issue.eventId);
      if (!e || issue.voiceId!==id || !issue.code || issue.unitId!==e.unitId ||
          (issue.inputSymbol??issue.symbol)!==e.symbol ||
          (issue.inputAlphabet??issue.alphabet)!==e.alphabet) fail();
      if (unmapped) {
        const origin=pending.get(e.id);
        if (!origin || Object.keys(origin).some(k=>issue[k]!==origin[k]) ||
            issue.symbol!==e.symbol || issue.alphabet!==e.alphabet ||
            ["startFrame","endFrame","resolvedNoteId","requested","ipa"].some(k=>k in issue)) fail();
        pending.delete(e.id);
      } else if (issue.code==="unsupported-phoneme") {
        if (phones.has(e.id)) fail();
        phones.add(e.id);
      } else if (["unsupported-language","unsupported-language-phoneme","unresolved-language"].includes(issue.code)) {
        const policy=request.languagePolicies?.[id];
        if (!policy || !isDeepStrictEqual(issue.singerBinding,policy.singerBinding) ||
            !Number.isSafeInteger(issue.startFrame) || !Number.isSafeInteger(issue.endFrame) ||
            issue.startFrame>=issue.endFrame || !issue.resolvedNoteId ||
            (e.noteId!=null && e.noteId!==issue.resolvedNoteId)) fail();
        const match=expected.get(e.id);
        if (!match || issue.language!==match.language || issue.requested!==match.requested ||
            issue.code!==match.code || issue.source!==match.requested) fail();
        expected.delete(e.id);
      } else fail();
      if (issue.code==="unsupported-phoneme" &&
          (issue.engineId!==row.engineId || !issue.ipa || issue.ipa!==projectedPhone(e) || !issue.resolvedNoteId ||
           (e.noteId!=null && e.noteId!==issue.resolvedNoteId) ||
           !Number.isSafeInteger(issue.startFrame) || !Number.isSafeInteger(issue.endFrame) ||
           issue.startFrame>=issue.endFrame)) fail();
      blocked=true;
    }
    if (expected.size || pending.size) fail();
  }
  if (reply.supported!==!blocked || (unchecked && !blocked)) fail();
  if ("castReview" in reply && (!reply.supported || !request.renderProfile || !validReview(reply.castReview))) fail();
  return structuredClone(reply.checks);
}

// Control-thread example for an explicit user correction. The host retains
// the original bytes. The returned score is a new, unapproved JSON revision.
export function retryCastNotation(candidate,report,ticket,edit) {
  const checks=receiveCastPreflight(candidate,report);
  if (!Number.isSafeInteger(ticket) || ticket<=candidate.ticket)
    throw Error("cast: stale ticket");
  const {sourceSha256,voiceId,eventId,ipa}=edit??{};
  if (sourceSha256!==candidate.cast.sourceSha256 || !Object.hasOwn(checks,voiceId) ||
      !checks[voiceId].diagnostics.some(d=>d.eventId===eventId &&
        ["unmapped-token","unsupported-notation"].includes(d.code)))
    throw Error("cast: stale or unrelated notation correction");
  if (typeof ipa!=="string" || !ipa || !ipa.isWellFormed() || /[\s\p{Cc}]/u.test(ipa))
    throw Error("cast: expected one explicit IPA token");

  // Keep even unknown numeric extension values lossless when reserializing.
  // The original preflight worker rejects duplicate JSON keys.
  const score=JSON.parse(Buffer.from(candidate.score,"base64").toString("utf8"),
    (_,value,context)=>typeof value==="number"?JSON.rawJSON(context.source):value);
  for (const track of score.tracks) for (const clip of track.clips??[])
    for (const perf of clip.vocalPerformances??[]) if (perf.voiceId===voiceId)
      for (const e of perf.phonemeEvents??[]) if (e.id===eventId) {
        e.alphabet="ipa";
        e.symbol=ipa;
        delete e.namespace;
      }
  const bytes=Buffer.from(JSON.stringify(score));
  if (bytes.length>1048576) throw Error("cast: revised score exceeds worker limit");
  const {protocol,preflight,renderProfile,cast,eventPlan,languagePolicies}=candidate;
  const revised={...cast,sourceSha256:sha256(bytes)};
  return structuredClone({protocol,preflight,ticket,score:bytes.toString("base64"),cast:revised,
    ...(candidate.castBytes!==undefined?{castBytes:Buffer.from(JSON.stringify(revised)).toString("base64")}:{}),
    ...(renderProfile?{renderProfile}:{}),...(eventPlan?{eventPlan}:{}),
    ...(languagePolicies?{languagePolicies}:{})});
}

export function receiveCast(request, reply, voiceOrder, approved = undefined, held = undefined) {
  const fail = reason => { throw Error("cast: "+reason); };
  if (request.protocol !== "offline-cast-worker/1" || reply.protocol !== request.protocol ||
      !Number.isSafeInteger(request.ticket) || request.ticket < 1 || reply.ticket !== request.ticket)
    fail("stale ticket");
  if (Object.hasOwn(reply,"error")) throw Object.assign(Error(reply.error),{diagnostics:reply.diagnostics});
  checkProfile(request,reply);
  if (!isDeepStrictEqual(request.languagePolicies,reply.languagePolicies) ||
      (request.languagePolicies && !request.castReview)) fail("wrong language policy");
  if (("castReview" in request || "castReview" in reply) &&
      (!validReview(request.castReview) || !isDeepStrictEqual(request.castReview,reply.castReview) ||
       ("storedProjectSha256" in reply && (!request.renderProfile ||
         typeof request.previewSha256!=="string" || !/^[0-9a-f]{64}$/.test(request.previewSha256) ||
         reply.previewSha256!==request.previewSha256)))) fail("wrong cast review");
  const digest = createHash("sha256").update(Buffer.from(request.score,"base64")).digest("hex");
  if (request.cast.format !== "offline-cast/1" || request.cast.sourceSha256 !== digest ||
      reply.sourceSha256 !== digest) fail("wrong score");
  const {frames,start} = request;
  if (!Number.isSafeInteger(frames) || frames<1 || frames>2880000 ||
      !Number.isSafeInteger(start) || start<0 || start+frames>2147483647*48000)
    fail("invalid interval");
  const ids = new Set(voiceOrder);
  if (!ids.size || ids.size !== voiceOrder.length || ids.size*frames>11520000 ||
      Object.keys(request.cast.voices).length !== ids.size ||
      Object.keys(reply.voices).length !== ids.size) fail("wrong voice set");
  if (Object.hasOwn(request,"eventPlan") || Object.hasOwn(reply,"eventPlan"))
    checkEvents(request,reply,ids);
  const recall = Object.hasOwn(reply,"storedProjectSha256");
  const missing = new Set();
  if (recall) {
    if (typeof approved !== "string" || !/^[0-9a-f]{64}$/.test(approved) ||
        reply.storedProjectSha256 !== approved) fail("unapproved archive");
    for (const list of [reply.unregistered,reply.missingBanks]) {
      if (!Array.isArray(list)) fail("invalid missing voices");
      for (const id of list) {
        if (!ids.has(id) || missing.has(id)) fail("invalid missing voices");
        missing.add(id);
      }
    }
    if (!missing.size) fail("no missing voices");
    if (request.renderProfile && reply.unregistered.length) fail("unregistered profiled fallback");
  } else if ("unregistered" in reply || "missingBanks" in reply) fail("missing archive");
  const packets = new Map();
  let evicted=false;
  for (const id of voiceOrder) {
    if (!Object.hasOwn(request.cast.voices,id) || !Object.hasOwn(reply.voices,id))
      fail("wrong voice set");
    const v = reply.voices[id];
    if (!isDeepStrictEqual(v.selection,request.cast.voices[id]) ||
        typeof v.requestId !== "string" || !v.requestId) fail("wrong selection");
    const mode = v.reuse.mode;
    if (recall ? !(mode==="stored" || (["full","reused"].includes(mode) && !missing.has(id)))
               : !["full","partial","reused"].includes(mode)) fail("wrong source mode");
    const size = 24+2*frames;
    let bytes;
    if (Object.hasOwn(v,"statePatch")) {
      const patch = v.statePatch;
      if (recall || Object.hasOwn(v,"state") || Object.hasOwn(v,"stateSha256") ||
          !Object.hasOwn(request.patchBases ?? {},id) || !Object.hasOwn(request.knownStates ?? {},id) ||
          !(held instanceof Map) || !patch || typeof patch.pcm!=="string" ||
          patch.pcm.length>4*Math.ceil(2*frames/3) || !patch.header ||
          patch.header.frames!==frames || patch.header.startFrame===patch.header.endFrame)
        fail("unexpected stem patch");
      const prior = held.get(id);
      if (!Buffer.isBuffer(prior) || prior.length!==size) fail("missing patch base");
      bytes = Buffer.from(prior);
      if (createHash("sha256").update(bytes).digest("hex")!==request.knownStates[id])
        fail("stale patch base");
      let span = Buffer.from(patch.pcm,"base64");
      if (span.toString("base64")!==patch.pcm) fail("invalid patch encoding");
      if (Object.hasOwn(patch,"ranges")) span=expandRanges(bytes,patch,span,request);
      const restored = applyStemPatch(bytes.subarray(24),patch.header,span,{
        voiceId:id, origin:start, beforeId:request.patchBases[id], afterId:v.requestId,
        afterSha256:patch.header.afterSha256
      });
      restored.copy(bytes,24);
      if (createHash("sha256").update(bytes).digest("hex")!==patch.packetSha256)
        fail("wrong restored packet");
    } else if (Object.hasOwn(v,"stateSha256")) {
      if (recall || Object.hasOwn(v,"state") || !Object.hasOwn(request.knownStates ?? {},id) ||
          request.knownStates[id]!==v.stateSha256 || !(held instanceof Map))
        fail("unexpected packet reference");
      const prior = held.get(id);
      // Validate subsequent voices too. A malformed reply is not a cache miss.
      if (!held.has(id)) {
        evicted=true;
        continue;
      }
      if (!Buffer.isBuffer(prior) || prior.length!==size) fail("missing held packet");
      bytes = Buffer.from(prior);
      if (createHash("sha256").update(bytes).digest("hex")!==v.stateSha256)
        fail("stale held packet");
    } else {
      if (typeof v.state !== "string" || v.state.length !== 4*Math.ceil(size/3)) fail("wrong size");
      bytes = Buffer.from(v.state,"base64");
      if (bytes.toString("base64") !== v.state) fail("wrong packet");
    }
    if (bytes.length !== size ||
        !bytes.subarray(0,8).equals(Buffer.from("OSTFPCM1")) ||
        bytes.readUInt32LE(8)!==48000 || bytes.readUInt32LE(12)!==frames ||
        bytes.readBigUInt64LE(16)!==BigInt(start)) fail("wrong packet");
    packets.set(id,bytes);
  }
  if (evicted) throw new EvictedSingerPacket("cast: missing held packet");
  return packets;
}

// Assemble a single host snapshot before interpolation. Each request is a
// retained host copy, in dispatch order, from the same serial worker session.
export function joinCast(windows, voiceOrder, start, frames, approved = undefined) {
  return assemble(windows,voiceOrder,start,frames,approved,false);
}

// Adjacent DAW ranges can share an interpolation sample in source time.
// Only the exact host-to-source mapping may authorize that overlap.
export function joinTransportCast(windows,voiceOrder,rateHz,first,count,approved=undefined) {
  const {start,frames}=transportExtent(windows,rateHz,first,count);
  return assemble(windows,voiceOrder,start,frames,approved,false,true);
}

// Keep the interpolation tail when replacing a hybrid render after bank recovery.
export async function prepareTransportCast(windows,voiceOrder,rateHz,first,count,approved,host) {
  const {start,frames}=transportExtent(windows,rateHz,first,count);
  return prepareGroup(windows,voiceOrder,start,frames,approved,host,true);
}

function transportExtent(windows,rateHz,first,count) {
  const {start,frames}=sourceWindow(rateHz,first,count);
  if (!Array.isArray(windows) || !windows.length) throw Error("cast: expected transport windows");
  let cursor=first;
  for (const part of windows) {
    if (part.first!==cursor) throw Error("cast: discontinuous transport");
    const expected=sourceWindow(rateHz,part.first,part.count);
    if (part.request.start!==expected.start || part.request.frames!==expected.frames ||
        part.count>first+count-cursor) throw Error("cast: wrong transport extent");
    cursor+=part.count;
  }
  if (cursor!==first+count) throw Error("cast: incomplete transport");
  return {start,frames};
}

// Offline assembly of already accepted player or trusted CLI results.
// Receipt hashes detect mismatches, not forged input. The caller pins the
// reviewed state and, for stored voices, the independently approved OSTFP.
export function joinTransportReceipts(windows,bytes,pin,rateHz,first,count,approved=undefined) {
  const state=readCastState(bytes,pin);
  const {start,frames}=sourceWindow(rateHz,first,count);
  const order=state.voiceOrder;
  if (!state.requestIds || !Array.isArray(windows) || !windows.length ||
      frames*order.length>11520000) throw Error("cast: invalid receipt group");
  const result=new Map();
  let cursor=first, written=0, sources;
  for (const {receipt:r,packets} of windows) {
    const t=r?.transport;
    if (!t || t.rateHz!==rateHz || t.startFrame!==cursor ||
        t.frameCount>first+count-cursor) throw Error("cast: discontinuous transport receipt");
    withTransportInterval(r,t.rateHz,t.startFrame,t.frameCount);
    if ((r.format!==undefined && r.format!=="offline-cast-receipt/1") ||
        r.stateSha256!==pin || r.sourceSha256!==state.cast.sourceSha256 ||
        !Array.isArray(r.voices) || r.voices.length!==order.length ||
        !(packets instanceof Map) || !isDeepStrictEqual([...packets.keys()],order))
      throw Error("cast: wrong receipt snapshot or voice order");
    const stored=r.voices.map(v=>v.mode==="stored");
    if (stored.some(Boolean) ? (typeof approved!=="string" || !/^[0-9a-f]{64}$/.test(approved) ||
        r.storedProjectSha256!==approved) : r.storedProjectSha256!==null)
      throw Error("cast: unapproved receipt archive");
    if (r.ticket===null ? !stored.every(Boolean) : !Number.isSafeInteger(r.ticket) || r.ticket<1)
      throw Error("cast: invalid receipt ticket");
    if (sources && !isDeepStrictEqual(sources,stored)) throw Error("cast: changed audio source");
    sources=stored;
    const overlap=start+written-r.startFrame;
    if (overlap!==0 && !(overlap===1 && written)) throw Error("cast: discontinuous PCM receipt");
    for (const [index,id] of order.entries()) {
      const row=r.voices[index], packet=packets.get(id);
      if (row.voiceId!==id || row.requestId!==state.requestIds[id] ||
          !["full","partial","reused","stored"].includes(row.mode) ||
          !isDeepStrictEqual({route:row.route,binding:row.binding},state.cast.voices[id]))
        throw Error("cast: changed receipt voice");
      if (!Buffer.isBuffer(packet) || packet.length!==24+2*r.frameCount ||
          !packet.subarray(0,8).equals(Buffer.from("OSTFPCM1")) ||
          packet.readUInt32LE(8)!==48000 || packet.readUInt32LE(12)!==r.frameCount ||
          packet.readBigUInt64LE(16)!==BigInt(r.startFrame) || sha256(packet)!==row.packetSha256)
        throw Error("cast: wrong receipt packet");
      appendPacket(result,id,packet,frames,written,overlap);
    }
    written+=r.frameCount-overlap;
    cursor+=t.frameCount;
  }
  if (cursor!==first+count || written!==frames) throw Error("cast: incomplete transport receipt");
  if (start===state.start && frames===state.frames &&
      !isDeepStrictEqual(knownStates(result),state.packetSha256))
    throw Error("cast: joined audio differs from saved render");
  return result;
}

function appendPacket(result,id,packet,frames,written,overlap) {
  if (!result.has(id)) {
    const output = Buffer.alloc(24+2*frames);
    packet.copy(output,0,0,24);
    output.writeUInt32LE(frames,12);
    result.set(id,output);
  }
  const output=result.get(id);
  const offset=24+2*written;
  if (overlap && output.readInt16LE(offset-2)!==packet.readInt16LE(24))
    throw Error("cast: conflicting interpolation sample for "+id);
  packet.copy(output,offset,24+2*overlap);
}

function audioSource(reply,voiceOrder) {
  return {
    archive:reply.storedProjectSha256,
    unregistered:new Set(reply.unregistered),
    missingBanks:new Set(reply.missingBanks),
    stored:voiceOrder.filter(id=>reply.voices[id].reuse.mode==="stored")
  };
}

function assemble(windows, voiceOrder, start, frames, approved, allowRecovery, transport=false,
                  retryOnBankLoss=false) {
  if (!Array.isArray(windows) || !windows.length || !Array.isArray(voiceOrder) ||
      !voiceOrder.length || !Number.isSafeInteger(start) || start<0 ||
      !Number.isSafeInteger(frames) || frames<1 || frames>2880000 ||
      start+frames>2147483647*48000 || frames*voiceOrder.length>11520000)
    throw Error("cast: invalid joined extent");
  const result = new Map();
  const first = windows[0];
  let cursor = start, last = 0;
  let provenance, recovered = false;
  for (const {request,reply,held} of windows) {
    const packets = receiveCast(request,reply,voiceOrder,approved,held);
    // A locally rendered stem and its stored counterpart may have the
    // same requestId. Never splice across recovery, even if PCM matches.
    const sources = audioSource(reply,voiceOrder);
    provenance ??= sources;
    if (!isDeepStrictEqual(sources,provenance)) {
      const restored=provenance.archive && sources.archive===undefined;
      const lost=retryOnBankLoss && provenance.archive===undefined && sources.archive &&
        sources.missingBanks.size>0 && sources.unregistered.size===0;
      // One registered bank may recover while another remains absent. A
      // simultaneous loss also requires explicit permission for bank loss.
      const isolated=s=>!s.unregistered.size && s.stored.length===s.missingBanks.size &&
        s.stored.every(id=>s.missingBanks.has(id));
      const changedBanks=!!request.previewSha256 && sources.archive &&
        sources.archive===provenance.archive && isolated(provenance) && isolated(sources) &&
        !isDeepStrictEqual(provenance.missingBanks,sources.missingBanks) &&
        (retryOnBankLoss || sources.stored.every(id=>provenance.missingBanks.has(id)));
      if (!allowRecovery || recovered || !(restored || lost || changedBanks))
        throw Error("cast: changed audio source");
      recovered = true;
      provenance = sources;
      result.clear();
    }
    const overlap=cursor-request.start;
    if (request.ticket<=last || (overlap!==0 && !(transport && overlap===1 && cursor>start)) ||
        request.start+request.frames>start+frames)
      throw Error("cast: stale or discontinuous window");
    if (request.score!==first.request.score || request.castBytes!==first.request.castBytes ||
        !isDeepStrictEqual(request.renderProfile,first.request.renderProfile) ||
        request.previewSha256!==first.request.previewSha256 ||
        !isDeepStrictEqual(request.castReview,first.request.castReview) ||
        !isDeepStrictEqual(request.languagePolicies,first.request.languagePolicies) ||
        !isDeepStrictEqual(request.eventPlan,first.request.eventPlan) ||
        !isDeepStrictEqual(request.cast,first.request.cast))
      throw Error("cast: expected one synthesis snapshot");
    for (const [id,packet] of packets) {
      if (reply.voices[id].requestId!==first.reply.voices[id].requestId)
        throw Error("cast: changed render identity");
      if (recovered) continue;
      appendPacket(result,id,packet,frames,cursor-start,overlap);
    }
    cursor += request.frames-overlap;
    last = request.ticket;
  }
  if (cursor!==start+frames) throw Error("cast: incomplete window sequence");
  return recovered ? null : result;
}

// Host control thread only. Reissue exactly once after a verified transition
// to a live cast or, by explicit opt-in, to approved recall on bank loss.
export async function prepareCast(windows, voiceOrder, start, frames, approved, host) {
  return prepareGroup(windows,voiceOrder,start,frames,approved,host,false);
}

async function prepareGroup(windows,voiceOrder,start,frames,approved,host,transport) {
  const checkCurrent = () => {
    if (host.isCurrent()!==true) throw Error("cast: superseded snapshot");
  };
  checkCurrent();
  const packets = assemble(windows,voiceOrder,start,frames,approved,true,transport,host.retryOnBankLoss===true);
  if (packets) return packets;
  const order = [...voiceOrder];
  const last = windows.at(-1);
  const ids = order.map(id=>last.reply.voices[id].requestId);
  const expectedSource=audioSource(last.reply,order);
  const request = structuredClone(last.request);
  const ticket = host.nextTicket();
  if (!Number.isSafeInteger(ticket) || ticket<=request.ticket) throw Error("cast: stale retry ticket");
  delete request.patchRanges;
  delete request.patchBases;
  delete request.knownStates; // retry requests the entire group, not the last slice
  Object.assign(request,{ticket,start,frames});
  checkCurrent();
  const reply = await host.exchange(structuredClone(request));
  checkCurrent();
  const fresh = receiveCast(request,reply,order,approved);
  if (!isDeepStrictEqual(audioSource(reply,order),expectedSource) ||
      order.some((id,i)=>reply.voices[id].requestId!==ids[i]))
    throw Error("cast: unstable recovery");
  return fresh;
}
