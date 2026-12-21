// Optional singing-transfer/2 adapter. No Python or engine is needed for playback.
import assert from "node:assert/strict";
import { isDeepStrictEqual } from "node:util";
import { openVariants, selectCast, context, checkedPcm } from "./receive_variants.mjs";
import { mixPcm } from "./place_variants.mjs";


// One deadline per call. Cooperative engines also receive cancellation.
async function invoke(call,message,timeoutMs) {
  const control = new AbortController();
  let timer;
  try {
    return await Promise.race([
      new Promise((_,reject)=>{
        timer=setTimeout(()=>{
          reject(timeout);
          control.abort();
        },timeoutMs);
      }),
      Promise.resolve().then(()=>call(message,control.signal))
    ]);
  } finally { clearTimeout(timer); }
}
const timeout = Symbol("engine-timeout");

export async function openSingingProject(bytes, pin, cast, policy="exact") {
  assert.ok(policy==="exact" || policy==="allow-approximation", "invalid IPA policy");
  assert.ok(Array.isArray(cast) && cast.every(x=>typeof x==="string"), "expected singer list");
  const names = [...cast];
  const bundle = await openVariants(Buffer.from(bytes),pin);
  const selected = selectCast(bundle,names,policy==="allow-approximation");
  const {engine,model,voicebank,scoreSha256} = bundle.transfer;
  const dependencies = {engine,model,voicebank};
  const origin = selected[0].job.pcm.startFrame;
  const limit = origin + selected[0].raw.length/2;
  const pcm = (start,end) => ({...selected[0].job.pcm,startFrame:start,frameCount:end-start});
  const describe = v => ({voiceId:v.job.voice.id, singer:v.singer,
    engineId:v.job.capabilities.engineId, approximations:structuredClone(v.changes)});

  function reason(route) {
    if (!route || typeof route.call!=="function") return "missing-engine";
    if (!isDeepStrictEqual(route.engine,engine)) return "engine-mismatch";
    // This profile has no resolver for a non-null model or voicebank.
    if (model!==null || route.model!==null) return "model-unavailable";
    if (voicebank!==null || route.voicebank!==null) return "voicebank-unavailable";
    return null;
  }

  function inspect(routes=[]) {
    const local = new Map(routes);
    return {sourceSha256:scoreSha256, packageSha256:pin, pcm:pcm(origin,limit),
      dependencies:structuredClone(dependencies), storedReady:true,
      voices:selected.map(v=>({...describe(v),job:structuredClone(v.job),
        blocker:reason(local.get(v.job.voice.id))}))};
  }

  async function render(routes=[], {range,requireFresh=false,timeoutMs=30000}={}) {
    assert.ok(Number.isSafeInteger(timeoutMs) && timeoutMs>0 && timeoutMs<=120000,"invalid timeout");
    assert.equal(typeof requireFresh,"boolean");
    assert.ok(range===undefined || (Array.isArray(range) && range.length===2),"invalid range");
    const [start,end] = range ?? [origin,limit];
    assert.ok(Number.isSafeInteger(start) && Number.isSafeInteger(end) &&
      origin<=start && start<end && end<=limit, "invalid range");
    const local = new Map(routes);
    const tasks = selected.map(v=>{
      const route = local.get(v.job.voice.id);
      return {v,call:route?.call,blocker:reason(route)};
    });
    if (requireFresh && tasks.some(t=>t.blocker)) throw Error(tasks.find(t=>t.blocker).blocker);
    // Complete capability and checkpoint checks for all voices before any strict render.
    for (const task of tasks) {
      if (task.blocker) continue;
      const {v,call} = task;
      try {
        const caps = await invoke(call,{protocol:v.job.protocol,operation:"capabilities"},timeoutMs);
        if (!isDeepStrictEqual(caps,v.job.capabilities)) task.blocker="capability-mismatch";
        else task.job = range ? context(v,start,end,engine.sha256) : v.job;
      } catch (err) { task.blocker=err===timeout ? "engine-timeout" : "preflight-failed"; }
      if (requireFresh && task.blocker) throw Error(task.blocker);
    }
    const stems = [];
    for (const {v,job,call,blocker} of tasks) {
      const saved = v.raw.subarray(2*(start-origin),2*(end-origin));
      let failure = blocker, audio;
      if (!failure) {
        try {
          const result = await invoke(call,structuredClone(job),timeoutMs);
          const offset = 2*(start-job.pcm.startFrame);
          const raw = checkedPcm(job,result).subarray(offset,offset+saved.length);
          if (!raw.equals(saved)) failure="pcm-mismatch";
          else audio=Buffer.from(raw);
        } catch (err) { failure=err===timeout ? "engine-timeout" : "render-failed"; }
      }
      if (failure && requireFresh) throw Error(failure);
      stems.push({...describe(v),pcm:pcm(start,end),audio:audio ?? Buffer.from(saved),
        route:failure ? "stored" : "resynthesized",reason:failure,
        resumedAt:failure ? null : job.resume?.frame ?? null});
    }
    return {sourceSha256:scoreSha256,packageSha256:pin,pcm:pcm(start,end),stems,
      audio:mixPcm(stems[0].audio,stems[1].audio)};
  }
  return {inspect,render};
}
