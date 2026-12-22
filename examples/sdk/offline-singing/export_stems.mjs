// Reference handoff after singingHost.render. No engine lookup in the receiver.
import {isDeepStrictEqual} from "node:util";
import {createHash} from "node:crypto";
import {mkdirSync,writeFileSync} from "node:fs";
import {join} from "node:path";

export function exportStems(plan, output, directory) {
  const {sourceSha256,planId} = plan;
  const packets=validatedStems(plan,output,(stem,i,metadata)=>
    packet(sourceSha256,planId,i,stem.pcm,stem.audio,metadata));
  return publish(directory,packets,{sourceSha256,planId});
}

function validatedStems(plan,output,encode) {
  const {sourceSha256,planId} = plan;
  const digest = x => typeof x==="string" && /^[a-f0-9]{64}$/.test(x);
  if (!plan.ready || !digest(sourceSha256) || !digest(planId) ||
      output.sourceSha256!==sourceSha256 || output.planId!==planId ||
      !plan.voices.length || output.stems.length!==plan.voices.length)
    throw Error("stale render");
  const ids = new Set();
  return plan.voices.map(({job},i)=>{
    const voiceId = job.voice.id;
    const stem = output.stems.find(s=>s.voiceId===voiceId);
    if (!stem || ids.has(voiceId) || job.sourceSha256!==sourceSha256 ||
        !job.requestId || stem.requestId!==job.requestId) throw Error("wrong voice binding");
    ids.add(voiceId);
    const {pcm,audio,requestId,engineId} = stem;
    if (pcm.rateHz!==48000 || pcm.channels!==1 || pcm.format!=="s16le" ||
        !Buffer.isBuffer(audio) || audio.length!==2*pcm.frameCount ||
        engineId!==job.capabilities.engineId || pcm.startFrame!==job.pcm.startFrame ||
        pcm.frameCount!==job.pcm.frameCount+job.capabilities.timing.tailFrames)
      throw Error("unsupported PCM");
    const voiceSelection=stem.voiceSelection;
    if (!isDeepStrictEqual(voiceSelection,job.capabilities.voiceSelection))
      throw Error("voice-selection-mismatch");
    return encode(stem,i,{voiceId,engineId,requestId,diagnostics:stem.diagnostics,
      ...(voiceSelection ? {voiceSelection:structuredClone(voiceSelection)} : {}),...(stem.update ? {update:stem.update} : {})});
  });
}

function packet(sourceSha256,planId,i,pcm,audio,metadata) {
    const {rateHz,startFrame,frameCount,channels,format} = pcm;
    if (rateHz!==48000 || channels!==1 || format!=="s16le" ||
        !Number.isSafeInteger(startFrame) || !Number.isSafeInteger(frameCount) ||
        !Number.isSafeInteger(startFrame+frameCount) || frameCount<0 ||
        !Buffer.isBuffer(audio) || audio.length!==frameCount*2 || audio.length>64*1024*1024)
      throw Error("unsupported PCM");
    const header = Buffer.alloc(88);
    header.write("OSTFPCM1");
    header.writeInt32LE(rateHz,8);
    header.writeBigInt64LE(BigInt(startFrame),12);
    header.writeInt32LE(frameCount,20);
    header.write(sourceSha256,24,32,"hex");
    header.write(planId,56,32,"hex");
    const data = Buffer.concat([header,audio]);
    const sha256 = createHash("sha256").update(data).digest("hex");
    return {data,entry:{...metadata,pcm,file:i+".pcm1",sha256}};
}

function publish(directory,packets,bindings) {
  mkdirSync(directory);
  const manifest = {profile:"singing-stems/1",...bindings,stems:packets.map(p=>p.entry)};
  for (const {entry,data} of packets) if (data) writeFileSync(join(directory,entry.file),data,{flag:"wx"});
  writeFileSync(join(directory,"stems.json"),JSON.stringify(manifest,null,2),{flag:"wx"});
  return manifest;
}

// Use only the receiver's verified result. Never accept caller-supplied "stored" PCM.
export async function exportProjectStems(bytes, pin, cast, directory, {
  policy="exact", routes=[], range, requireFresh=false, timeoutMs=30000
}={}) {
  const {openSingingProject} = await import("./singing_project.mjs");
  const project = await openSingingProject(bytes,pin,cast,policy);
  const {dependencies,voices} = project.inspect();
  const result = await project.render(routes,{range,requireFresh,timeoutMs});
  const {sourceSha256,packageSha256,pcm} = result;
  const selection = voices.map(v=>[v.voiceId,v.singer,v.job.requestId]);
  // The packet identifies the selected interval and cast, independent of local availability.
  const planId = createHash("sha256").update(JSON.stringify([
    "singing-transfer/2",packageSha256,sourceSha256,selection,pcm.startFrame,pcm.frameCount
  ])).digest("hex");
  const packets = result.stems.map((stem,i)=>{
    const {voiceId,singer,engineId,route,reason,resumedAt,approximations} = stem;
    const {job} = voices[i];
    if (voiceId!==job.voice.id || engineId!==job.capabilities.engineId ||
        job.sourceSha256!==sourceSha256 || !job.requestId) throw Error("wrong project binding");
    return packet(sourceSha256,planId,i,pcm,stem.audio,{
      voiceId,singer,engineId,requestId:job.requestId,route,reason,resumedAt,approximations
    });
  });
  return publish(directory,packets,{sourceSha256,planId,packageSha256,dependencies,policy});
}

// Offline only. Keep one instance per host timeline. Stage audio off the playback thread.
export function createStemSession(host) {
  let revision=0, committed=0, previous;
  async function stage(score,directory) {
    const current=++revision;
    const source=Buffer.from(score);
    const plan=await host.inspect(source);
    if (current!==revision) throw Error("superseded edit");
    const next=await host.refresh(source,plan,previous);
    if (current!==revision) throw Error("superseded edit");
    const {planId,sourceSha256}=plan;
    const packets=validatedStems(plan,next,(stem,i,metadata)=>{
      const {update,pcm,audio,voiceId}=stem;
      const prior=previous?.stems.find(s=>s.voiceId===voiceId);
      const entry={...metadata,targetPcm:pcm,pcmSha256:createHash("sha256").update(audio).digest("hex")};
      if (update?.mode==="full") return packet(sourceSha256,planId,i,pcm,audio,entry);
      if (!prior || prior.requestId!==update?.previousRequestId ||
          prior.pcm.startFrame!==pcm.startFrame || prior.audio.length!==audio.length ||
          prior.engineId!==stem.engineId) throw Error("wrong edit base");
      if (update.mode==="reused") {
        if (!audio.equals(prior.audio)) throw Error("changed reused audio");
        return {entry};
      }
      if (update.mode!=="partial" || update.replacedFrames?.length!==2)
        throw Error("invalid edit mode");
      const [start,end]=update.replacedFrames;
      const a=2*(start-pcm.startFrame), b=2*(end-pcm.startFrame);
      if (!Number.isSafeInteger(start) || !Number.isSafeInteger(end) ||
          a<0 || b<=a || b>audio.length ||
          !audio.subarray(0,a).equals(prior.audio.subarray(0,a)) ||
          !audio.subarray(b).equals(prior.audio.subarray(b))) throw Error("invalid edit interval");
      return packet(sourceSha256,planId,i,{...pcm,startFrame:start,frameCount:end-start},
                    audio.subarray(a,b),entry);
    });
    const manifest=publish(directory,packets,{profile:"singing-stem-edit/1",
      sourceSha256,planId,revision:current,baseRevision:committed,basePlanId:previous?.planId ?? null});
    // Call synchronously only after every packet has been verified and staged.
    return {manifest:structuredClone(manifest),commit() {
      if (current!==revision || committed===current) throw Error("superseded edit");
      previous=next;
      committed=current;
    }};
  }
  return {stage};
}

export async function exportVoiceArchive(bytes,pin,assignments,directory,{routes=[],...options}={}) {
  const {openVoiceArchive}=await import("./voice_archive.mjs");
  const archive=await openVoiceArchive(bytes,pin,assignments);
  const {sourceSha256,packageSha256,engine}=archive.inspect();
  const {pcm,stems}=await archive.render(routes,options);
  const planId=createHash("sha256").update(JSON.stringify([
    "ipa-voice-transfer/1",packageSha256,stems.map(s=>s.requestId),pcm.startFrame,pcm.frameCount
  ])).digest("hex");
  const packets=stems.map(({audio,...meta},i)=>packet(sourceSha256,planId,i,pcm,audio,meta));
  return publish(directory,packets,{sourceSha256,planId,packageSha256,engine});
}
