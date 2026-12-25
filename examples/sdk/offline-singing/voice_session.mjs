// Control-thread example for singing-host/1. No DAW or plug-in framework imports.
import { createHash } from "node:crypto";

function packet(stem, start, frames) {
  const p = stem.pcm;
  const valid = (s,n) => Number.isSafeInteger(s) && s >= 0 && Number.isSafeInteger(n)
    && n > 0 && n <= 60*48000 && s+n <= 2147483647*48000;
  if (!valid(start,frames) || !valid(p.startFrame,p.frameCount) ||
      p.rateHz !== 48000 || p.format !== "s16le" || p.channels !== 1 ||
      !Buffer.isBuffer(stem.audio) || stem.audio.length !== 2*p.frameCount ||
      p.startFrame < start || p.startFrame+p.frameCount > start+frames)
    throw Error("invalid stem extent");
  const result = Buffer.alloc(24+2*frames);
  result.write("OSTFPCM1",0,"ascii");
  result.writeUInt32LE(48000,8);
  result.writeUInt32LE(frames,12);
  result.writeBigUInt64LE(BigInt(start),16);
  stem.audio.copy(result,24+2*(p.startFrame-start));
  return result;
}

// One session per ensemble. The host swaps the complete group at a safe boundary.
export function voiceSession() {
  let latest, active;
  const pending = new WeakMap();
  return {
    async prepare(host, score) {
      const source = Buffer.from(score);
      const generation = {};
      latest = generation;
      const digest = createHash("sha256").update(source).digest("hex");
      const plan = await host.inspect(source);
      if (latest !== generation) throw Error("stale render");
      if (plan.sourceSha256 !== digest || !plan.planId) throw Error("wrong score");
      if (plan.ready !== true) throw Object.assign(Error("unsupported pronunciation"), {plan});
      const expected = new Map();
      for (const {job} of plan.voices) {
        const id = job.voice.id;
        if (!id || !job.requestId || expected.has(id)) throw Error("invalid voice plan");
        expected.set(id, {requestId:job.requestId, engineId:job.capabilities.engineId,
          start:job.pcm.startFrame, frames:job.pcm.frameCount+job.capabilities.timing.tailFrames});
      }
      const {startFrame, frameCount} = plan.pcm;
      const planId = plan.planId;
      const output = await host.render(source,plan);
      if (latest !== generation) throw Error("stale render");
      if (output.sourceSha256 !== digest || output.planId !== planId ||
          output.pcm.startFrame !== startFrame || output.pcm.frameCount !== frameCount ||
          !expected.size || output.stems.length !== expected.size)
        throw Error("wrong ensemble");
      const states = new Map();
      for (const stem of output.stems) {
        const job = expected.get(stem.voiceId);
        if (!job || job.requestId !== stem.requestId || job.engineId !== stem.engineId ||
            job.start !== stem.pcm.startFrame || job.frames !== stem.pcm.frameCount)
          throw Error("wrong voice request");
        expected.delete(stem.voiceId);
        states.set(stem.voiceId,packet(stem,startFrame,frameCount));
      }
      const ticket = Object.freeze({sourceSha256:digest, planId, startFrame, frameCount,
        voiceIds:Object.freeze([...states.keys()]),
        voices:Object.freeze(output.stems.map(({voiceId,engineId,requestId,diagnostics}) =>
          Object.freeze({voiceId,engineId,requestId,diagnostics:structuredClone(diagnostics)})))});
      pending.set(ticket,{generation,states});
      return ticket;
    },
    cancel() { latest = undefined; },
    // Copies for staging inactive receivers. The active group stays intact.
    candidate(ticket) {
      const group = pending.get(ticket);
      if (!group || group.generation !== latest) throw Error("stale render");
      return new Map([...group.states].map(([id,bytes])=>[id,Buffer.from(bytes)]));
    },
    commit(ticket) {
      const group = pending.get(ticket);
      pending.delete(ticket);
      if (!group || group.generation !== latest) throw Error("stale render");
      active = group.states;
      latest = undefined;
    },
    state(voiceId) {
      const bytes = active?.get(voiceId);
      if (!bytes) throw Error("no active voice");
      return Buffer.from(bytes);
    }
  };
}
