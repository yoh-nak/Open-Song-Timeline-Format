// The host supplies the trusted archive pin and the desired voice for EVERY part.
// No font path, executable or route is taken from the project.
import assert from "node:assert/strict";
import {createHash} from "node:crypto";
import {readFileSync} from "node:fs";
import {isDeepStrictEqual} from "node:util";
import {readTransfer} from "./receive_transfer.mjs";
import {ipaFontRoutes} from "./bind_voice.mjs";

const hash=b=>createHash("sha256").update(b).digest("hex");
export function localFontRoute(python,assignment,directory) {
  let call;
  try { call=ipaFontRoutes(python,[assignment],directory).get(assignment.voiceId); }
  catch (error) {
    if (error.message.startsWith("missing-voice-font:")) return {blocker:"missing-voice-font"};
    throw error;
  }
  const digest=name=>hash(readFileSync(new URL(name,import.meta.url)));
  return {call,engine:{id:"ipa-formants",version:"1",
    adapterSha256:digest("./ipa_font.py"),coreSha256:digest("./continuous.py")}};
}

export async function openVoiceArchive(bytes,pin,assignments) {
  const selected=new Map(assignments.map(a=>[a.voiceId,structuredClone(a.selection)]));
  assert.ok(selected.size===2 && assignments.length===2,"expected two distinct assignments");
  const {transfer,stem}=await readTransfer(Buffer.from(bytes),pin,"ipa-voice-transfer/1");
  const ids=new Set();
  const voices=transfer.voices.map((v,i)=>{
    const j=v.request, caps=v.capabilities, voiceId=j.voice.id;
    assert.ok(!ids.has(voiceId) && selected.has(voiceId),"wrong voice binding");
    ids.add(voiceId);
    const choice=selected.get(voiceId);
    assert.ok(choice && isDeepStrictEqual(choice,caps.voiceSelection),"no confirmed render for selected voice");
    assert.equal(caps.engineId,"ipa-formants/1/"+choice.fontSha256);
    assert.equal(caps.protocol,"offline-singing/0.2");
    assert.deepEqual(caps.timing,{latencyFrames:0,lookaheadFrames:1440,tailFrames:480});
    assert.ok(j.phonemes.every(p=>p.alphabet==="ipa" && caps.supportedIPA.includes(p.symbol)));
    const {raw}=stem(j,v,"stem."+i,480);
    const job={...j,protocol:caps.protocol,operation:"render",capabilities:caps,
      unsupported:[],requestId:v.renderId};
    assert.match(v.renderId,/^[a-f0-9]{64}$/);
    return {voiceId,voiceSelection:choice,engineId:caps.engineId,requestId:v.renderId,job,raw};
  });
  const origin=voices[0].job.pcm.startFrame, end=origin+voices[0].raw.length/2;
  function inspect(routes=[]) {
    const local=new Map(routes);
    return {packageSha256:pin,sourceSha256:transfer.scoreSha256,engine:structuredClone(transfer.engine),
      storedReady:true,voices:voices.map(({voiceId,voiceSelection,engineId,requestId})=>{
        const route=local.get(voiceId);
        const blocker=route?.blocker==="missing-voice-font" ? "missing-voice-font" :
          typeof route?.call!=="function" ? "missing-route" :
          !isDeepStrictEqual(route.engine,transfer.engine) ? "engine-mismatch" : null;
        return {voiceId,voiceSelection:structuredClone(voiceSelection),engineId,requestId,blocker};
      })};
  }
  async function render(routes=[],{range=[origin,end],requireFresh=false}={}) {
    assert.ok(Array.isArray(range) && range.length===2 && range.every(Number.isSafeInteger) &&
      origin<=range[0] && range[0]<range[1] && range[1]<=end,"invalid range");
    assert.equal(typeof requireFresh,"boolean");
    const [a,b]=range;
    const local=new Map(routes);
    const report=inspect(local);
    const tasks=report.voices.map(v=>({...v,call:local.get(v.voiceId)?.call}));
    const blocked=tasks.find(t=>t.blocker);
    if (requireFresh && blocked) throw Error(blocked.blocker);
    for (const [i,t] of tasks.entries()) {
      if (t.blocker) continue;
      try {
        const caps=await t.call({protocol:"offline-singing/0.2",operation:"capabilities"});
        if (!isDeepStrictEqual(caps,voices[i].job.capabilities)) t.blocker="capability-mismatch";
      } catch { t.blocker="preflight-failed"; }
      if (requireFresh && t.blocker) throw Error(t.blocker);
    }
    const stems=[];
    for (const [i,t] of tasks.entries()) {
      const {job,raw}=voices[i];
      const {call,blocker,...meta}=t;
      let reason=blocker, audio=raw;
      if (!reason) {
        try {
          const r=await call(structuredClone(job));
          for (const k of ["protocol","requestId","pcm"]) assert.deepEqual(r[k],job[k]);
          for (const k of ["engineId","timing","supportedIPA"]) assert.deepEqual(r[k],job.capabilities[k]);
          assert.equal(r.voiceId,t.voiceId);
          assert.deepEqual(r.diagnostics,[]);
          const data=Buffer.from(r.audio,"base64");
          if (data.toString("base64")!==r.audio || !data.equals(raw)) reason="pcm-mismatch";
          else audio=data;
        } catch { reason="render-failed"; }
      }
      if (requireFresh && reason) throw Error(reason);
      stems.push({...meta,reason,route:reason ? "stored":"resynthesized",
        audio:Buffer.from(audio.subarray(2*(a-origin),2*(b-origin)))});
    }
    return {pcm:{...voices[0].job.pcm,startFrame:a,frameCount:b-a},stems};
  }
  return {inspect,render};
}
