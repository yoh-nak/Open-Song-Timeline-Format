// Reference handoff after singingHost.render. No engine lookup in the receiver.
import {createHash} from "node:crypto";
import {mkdirSync,writeFileSync} from "node:fs";
import {join} from "node:path";

export function exportStems(plan, output, directory) {
  const {sourceSha256,planId} = plan;
  const digest = x => typeof x==="string" && /^[a-f0-9]{64}$/.test(x);
  if (!plan.ready || !digest(sourceSha256) || !digest(planId) ||
      output.sourceSha256!==sourceSha256 || output.planId!==planId ||
      !plan.voices.length || output.stems.length!==plan.voices.length)
    throw Error("stale render");
  const ids = new Set();
  const packets = plan.voices.map(({job},i)=>{
    const voiceId = job.voice.id;
    const stem = output.stems.find(s=>s.voiceId===voiceId);
    if (!stem || ids.has(voiceId) || job.sourceSha256!==sourceSha256 ||
        !job.requestId || stem.requestId!==job.requestId) throw Error("wrong voice binding");
    ids.add(voiceId);
    const {pcm,audio,requestId,engineId} = stem;
    if (engineId!==job.capabilities.engineId || pcm.startFrame!==job.pcm.startFrame ||
        pcm.frameCount!==job.pcm.frameCount+job.capabilities.timing.tailFrames)
      throw Error("unsupported PCM");
    return packet(sourceSha256,planId,i,pcm,audio,{voiceId,engineId,requestId,diagnostics:stem.diagnostics,...(stem.update ? {update:stem.update} : {})});
  });
  return publish(directory,packets,{sourceSha256,planId});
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
  for (const {entry,data} of packets) writeFileSync(join(directory,entry.file),data,{flag:"wx"});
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
