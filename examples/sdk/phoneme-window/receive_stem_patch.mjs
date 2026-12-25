// Independent offline receiver. No SDK, engine, filesystem or playback dependency.
import { createHash } from "node:crypto";

const digest = data => createHash("sha256").update(data).digest("hex");
const validId = id => typeof id === "string" && id.length > 0;
const check = (ok, reason) => { if (!ok) throw new Error(reason); };
const keys = ["format", "voiceId", "origin", "frames", "beforeId", "afterId",
  "beforeSha256", "afterSha256", "startFrame", "endFrame"];

export function applyStemPatch(pcm, header, payload, expected) {
  const h = header;
  check(h && Object.keys(h).length === keys.length && keys.every(k => Object.hasOwn(h, k))
    && h.format === "stem-patch/1" && Buffer.isBuffer(pcm) && Buffer.isBuffer(payload),
    "invalid stem patch");
  check([h.origin, h.frames, h.startFrame, h.endFrame, h.origin + h.frames].every(Number.isSafeInteger)
    && h.frames > 0 && h.frames <= 32*48000 && pcm.length === 2*h.frames
    && h.origin <= h.startFrame && h.startFrame <= h.endFrame && h.endFrame <= h.origin+h.frames
    && (h.startFrame !== h.endFrame || h.startFrame === h.origin)
    && payload.length === 2*(h.endFrame-h.startFrame), "invalid stem interval");
  check([h.voiceId, h.beforeId, h.afterId].every(validId)
    && h.voiceId === expected.voiceId && h.origin === expected.origin
    && h.beforeId === expected.beforeId && h.afterId === expected.afterId
    && h.afterSha256 === expected.afterSha256 && digest(pcm) === h.beforeSha256, "stale stem patch");
  const result = Buffer.from(pcm);
  payload.copy(result, 2*(h.startFrame-h.origin));
  check(digest(result) === expected.afterSha256, "stem patch result mismatch");
  return result;
}

function layout(plan) {
  const {pcm, stems, divisor} = plan;
  check(["offline-mix/1","offline-mix/2"].includes(plan.format) && pcm.format === "s16le"
    && pcm.rateHz === 48000 && pcm.channels === 1 && Number.isSafeInteger(pcm.startFrame)
    && Array.isArray(stems) && stems.length >= 1 && stems.length <= 8 && divisor === stems.length,
    "unsupported mix");
  const byVoice = new Map();
  let end = 0;
  for (const stem of stems) {
    check(validId(stem.voiceId) && validId(stem.requestId) && !byVoice.has(stem.voiceId)
      && Number.isSafeInteger(stem.frameCount) && stem.frameCount > 0 && stem.frameCount <= 32*48000,
      "invalid stem layout");
    byVoice.set(stem.voiceId, stem);
    end = Math.max(end, stem.frameCount);
  }
  check(end === pcm.frameCount && Number.isSafeInteger(pcm.startFrame+end), "invalid mix extent");
  return byVoice;
}

// Host supplies both trusted plans and full PCM digests independently of the patches.
// Only publish the returned buffers after every stem and the final mix have verified.
export function applyMixPatches(args) {
  return updateMix(args, false);
}

export function applyMixWithResizes(args) {
  return updateMix(args, true);
}

function updateMix({before, after, mix, stems, patches, hashes}, resize) {
  const old = layout(before), next = layout(after);
  const origin = before.pcm.startFrame;
  check(before.format === after.format && origin === after.pcm.startFrame
    && (resize || before.pcm.frameCount === after.pcm.frameCount) && Buffer.isBuffer(mix)
    && mix.length === 2*before.pcm.frameCount && digest(mix) === hashes.beforeMix
    && old.size === next.size && stems.size === old.size && patches.size === old.size,
    "incompatible mix");
  const updated = new Map(), spans = [];
  for (const [voiceId, stem] of next) {
    const prior = old.get(voiceId), patch = patches.get(voiceId);
    if (resize && prior && prior.frameCount !== stem.frameCount) {
      const h = patch?.header, pcm = stems.get(voiceId), tail = patch?.payload;
      check(before.format === "offline-mix/2" && h && h.format === "stem-suffix/1"
        && Object.keys(h).length === keys.length && keys.every(k => Object.hasOwn(h,k))
        && h.voiceId === voiceId && h.origin === origin && h.frames === prior.frameCount
        && h.beforeId === prior.requestId && h.afterId === stem.requestId
        && Buffer.isBuffer(pcm) && pcm.length === 2*h.frames && digest(pcm) === h.beforeSha256
        && h.afterSha256 === hashes.afterStems.get(voiceId), "invalid suffix binding");
      check(Number.isSafeInteger(h.startFrame) && h.startFrame >= origin
        && h.startFrame <= origin+Math.min(h.frames,stem.frameCount)
        && h.endFrame === origin+stem.frameCount && Buffer.isBuffer(tail)
        && tail.length === 2*(h.endFrame-h.startFrame), "invalid suffix extent");
      const data = Buffer.concat([pcm.subarray(0,2*(h.startFrame-origin)),tail]);
      check(digest(data) === h.afterSha256, "suffix result mismatch");
      updated.set(voiceId,data);
      // Remove old contributions even after the new end if another voice continues.
      const stop = origin+Math.min(after.pcm.frameCount,Math.max(h.frames,stem.frameCount));
      if (h.startFrame < stop) spans.push([h.startFrame,stop]);
      continue;
    }
    check(prior && prior.frameCount === stem.frameCount && patch
      && patch.header.frames === stem.frameCount, "missing or resized stem");
    const {header, payload} = patch;
    updated.set(voiceId, applyStemPatch(stems.get(voiceId), header, payload, {
      voiceId, origin, beforeId: prior.requestId, afterId: stem.requestId,
      afterSha256: hashes.afterStems.get(voiceId)
    }));
    if (payload.length) spans.push([header.startFrame,header.endFrame]);
  }
  const ranges = [];
  for (const [start,end] of spans.sort((a,b) => a[0]-b[0])) {
    const last = ranges.at(-1);
    if (last && last[1] >= start) last[1] = Math.max(last[1],end);
    else ranges.push([start,end]);
  }
  const output = Buffer.alloc(2*after.pcm.frameCount);
  mix.copy(output);
  for (const [start,end] of ranges) {
    for (let i = 2*(start-origin); i < 2*(end-origin); i += 2) {
      let sum = 0;
      for (const data of updated.values()) if (i < data.length) sum += data.readInt16LE(i);
      // Retain the planned divisor after a short tail. Negative fractions round down.
      output.writeInt16LE(Math.floor(sum/after.divisor),i);
    }
  }
  check(digest(output) === hashes.afterMix, "mix patch result mismatch");
  return {mix: output, stems: updated, ranges};
}
