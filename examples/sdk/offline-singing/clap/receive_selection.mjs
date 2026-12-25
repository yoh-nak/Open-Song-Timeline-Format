// Offline host example. Keep trusted review data and result pins outside the patch channel.
import { sourceWindow } from "../cast_receiver.mjs";
import { applyStemPatch } from "../../phoneme-window/receive_stem_patch.mjs";

const digest = value => typeof value === "string" && /^[0-9a-f]{64}$/.test(value);
function check(ok, reason) {
  if (!ok) throw Error("selection: " + reason);
}

// Returns fresh 48 kHz mono s16le stems. The caller owns the final revision check and swap.
export function receiveSelection(expected, held, packet) {
  const {revision, sourceSha256, selectionSha256, selectionImpact, afterSha256} = expected;
  check(Number.isSafeInteger(revision) && revision >= 0 && revision === packet.revision &&
        digest(sourceSha256) && sourceSha256 === packet.sourceSha256 &&
        (selectionSha256 === null || digest(selectionSha256)) &&
        selectionSha256 === packet.selectionSha256, "stale review");
  const voices = Object.keys(selectionImpact);
  check(held instanceof Map && voices.length >= 1 && voices.length <= 8 &&
        held.size === voices.length && Object.keys(packet.stems).length === voices.length &&
        Object.keys(afterSha256).length === voices.length, "wrong cast");
  const next = new Map();
  for (const voiceId of voices) {
    check(held.has(voiceId) && Object.hasOwn(packet.stems, voiceId) &&
          Object.hasOwn(afterSha256, voiceId) && digest(afterSha256[voiceId]), "missing voice");
    const row = selectionImpact[voiceId];
    const {header, payload} = packet.stems[voiceId];
    const {startFrame: origin, frameCount: frames, rateHz, channels, format} = row.outputPcm;
    check(row.blocked === false && row.priorVerified === true &&
          row.engineRateHz === 48000 && rateHz === 48000 && channels === 1 && format === "s16le" &&
          header.frames === frames && Number.isSafeInteger(origin), "invalid placement");
    if (row.mode === "unchanged") {
      check(row.previousRequestId === row.requestId && header.startFrame === header.endFrame,
            "unexpected edit");
    } else {
      const r = row.replace;
      check(["window","resume","full"].includes(row.mode) && r &&
            Number.isSafeInteger(r.startFrame) && Number.isSafeInteger(r.frameCount) &&
            r.frameCount > 0 && r.startFrame >= origin && r.startFrame + r.frameCount <= origin + frames &&
            (header.startFrame === header.endFrame ||
             (header.startFrame >= r.startFrame && header.endFrame <= r.startFrame + r.frameCount)),
            "outside replacement");
    }
    next.set(voiceId, applyStemPatch(held.get(voiceId), header, payload, {
      voiceId, origin, beforeId: row.previousRequestId, afterId: row.requestId,
      afterSha256: afterSha256[voiceId]
    }));
  }
  return next;
}

// Protect score events, not inferred acoustic isolation. A pre-note consonant
// has its own interval even when it belongs to an already audible note.
function loopFence(impact,rule) {
  const {rateHz,loopStart,loopEnd} = rule ?? {};
  check(Number.isSafeInteger(loopEnd) && loopStart < loopEnd, "invalid protected loop");
  sourceWindow(rateHz,loopStart,1);
  sourceWindow(rateHz,loopEnd-1,1);
  let earliest = 0, latest = 2147483647*rateHz;
  const edges = [];
  for (const [voiceId,row] of Object.entries(impact)) {
    check(row.hostRateHz === rateHz && Array.isArray(row.loopEvents), "missing loop event clock");
    const notes = new Set(), phones = new Set();
    for (const e of row.loopEvents) {
      const ids = e.kind === "note" ? notes : phones;
      check((e.kind === "note" || e.kind === "phoneme") &&
            typeof e.id === "string" && e.id && !ids.has(e.id) &&
            Number.isSafeInteger(e.startFrame) && Number.isSafeInteger(e.endFrame) &&
            e.startFrame >= 0 && e.startFrame < e.endFrame && e.endFrame <= 2147483647*rateHz,
            "invalid protected event");
      ids.add(e.id);
      if (e.endFrame <= loopStart) {
        earliest = Math.max(earliest,e.endFrame);
        edges.push({...e,voiceId,side:"left"});
      } else if (e.startFrame >= loopEnd) {
        latest = Math.min(latest,e.startFrame);
        edges.push({...e,voiceId,side:"right"});
      }
    }
    check(notes.size && phones.size && row.loopEvents.every(e => e.kind === "note" ||
          (notes.has(e.noteId) && typeof e.unitId === "string" && e.unitId)), "invalid loop ownership");
  }
  return {rateHz,loopStart,loopEnd,earliest,latest,
          edges:edges.filter(e=>e.side==="left" ? e.endFrame===earliest : e.startFrame===latest)};
}

// One control-thread session per cast. Keep the active bytes private through
// preparation. Each newer reservation invalidates even an already decoded reply.
export function createSelectionSession(revision, initial) {
  check(Number.isSafeInteger(revision) && revision >= 0 && initial instanceof Map &&
        initial.size > 0 && initial.size <= 8, "invalid initial cast");
  const active = new Map();
  for (const [id, {origin, requestId, pcm}] of initial) {
    check(typeof id === "string" && id && typeof requestId === "string" && requestId &&
          Buffer.isBuffer(pcm) && pcm.length > 0 && pcm.length <= 2*32*48000 && pcm.length%2 === 0 &&
          Number.isSafeInteger(origin) && origin >= 0 && origin + pcm.length/2 <= 2147483647*48000,
          "invalid initial stem");
    active.set(id, {origin, requestId, pcm:Buffer.from(pcm)});
  }
  let latest = revision, pending;
  function reserve(expected) {
    const spec = structuredClone(expected);
    check(Number.isSafeInteger(spec.revision) && spec.revision > latest, "obsolete revision");
    latest = spec.revision;
    pending = undefined;
    const held = new Map();
    for (const [id, stem] of active) {
      const row = spec.selectionImpact[id];
      check(row?.previousRequestId === stem.requestId && row.outputPcm.startFrame === stem.origin &&
            row.outputPcm.frameCount*2 === stem.pcm.length, "wrong active base");
      held.set(id,stem.pcm);
    }
    const token = pending = {};
    function cancel() {
      if (pending !== token) return false;
      pending = undefined;
      return true;
    }
    function prepare(packet) {
      if (pending !== token) return null;
      const next = receiveSelection(spec,held,packet);
      return () => adopt(next);
    }
    function adopt(next) {
      if (!cancel()) return false;
      for (const [id, pcm] of next) {
        const row = spec.selectionImpact[id];
        active.set(id,{pcm,origin:row.outputPcm.startFrame,requestId:row.requestId});
      }
      revision = spec.revision;
      return true;
    }
    // Explicit offline advancement. Plain reads never consume a pending edit.
    function prepareLoop(packet,options) {
      if (pending !== token) return null;
      const limit = options === undefined ? null : options?.maxIncrease;
      const protect = options != null && Object.hasOwn(options,"protectLoop");
      check(options === undefined || (options && Object.keys(options).length === (protect ? 2 : 1) &&
            Object.hasOwn(options,"maxIncrease") && Number.isFinite(limit) && limit >= 0),
            "invalid seam threshold");
      const next = receiveSelection(spec,held,packet);
      const fence = protect ? loopFence(spec.selectionImpact,options.protectLoop) : null;
      let cursor;
      function seamReport(rateHz,loopStart,loopEnd) {
        if (pending !== token) return null;
        check(Number.isSafeInteger(loopEnd), "invalid voice loop");
        // Use the same host-rate float32 conversion as playback. Include the
        // following new-to-new wrap even when the first block stops at the cut.
        const before = composeLoop(rateHz,loopEnd-1,2,loopStart,loopEnd);
        const after = composeLoop(rateHz,loopEnd-1,2,loopStart,loopEnd,next,next);
        const seams = [];
        for (const [voiceId,old] of before.pcmF32LE) {
          const edited = after.pcmF32LE.get(voiceId);
          const baseStep = Math.abs(old.readFloatLE(0)-old.readFloatLE(4));
          const switchStep = Math.abs(old.readFloatLE(0)-edited.readFloatLE(4));
          const editedStep = Math.abs(edited.readFloatLE(0)-edited.readFloatLE(4));
          const increase = Math.max(switchStep,editedStep)-baseStep;
          const warning = limit !== null && increase > limit ? "step-increase" : null;
          seams.push({voiceId,baseStep,switchStep,editedStep,increase,warning});
        }
        return {previousRevision:revision,revision:spec.revision,rateHz,loopStart,loopEnd,
                maxIncrease:limit,seams,blocked:seams.some(row=>row.warning !== null)};
      }
      // Offline, before the first advance only. Extend within host-approved
      // bounds so no part of the requested phrase is removed.
      function suggestLoop(rateHz,loopStart,loopEnd,earliestStart,latestEnd) {
        if (pending !== token) return null;
        check(!cursor && limit !== null, "expected unstarted guarded loop");
        const original = seamReport(rateHz,loopStart,loopEnd);
        check(Number.isSafeInteger(earliestStart) && Number.isSafeInteger(latestEnd) &&
              earliestStart >= 0 && earliestStart <= loopStart && latestEnd >= loopEnd &&
              (loopStart-earliestStart+1)*(latestEnd-loopEnd+1) <= 4096,
              "invalid loop search bounds");
        sourceWindow(rateHz,latestEnd-1,1);
        if (fence) {
          check(rateHz === fence.rateHz && loopStart === fence.loopStart && loopEnd === fence.loopEnd,
                "wrong protected loop");
          earliestStart = Math.max(earliestStart,fence.earliest);
          latestEnd = Math.min(latestEnd,fence.latest);
        }
        let candidate = null, examined = 0;
        if (original.blocked) {
          for (let left=loopStart;left>=earliestStart;left--) {
            for (let right=loopEnd;right<=latestEnd;right++) {
              if (left === loopStart && right === loopEnd) continue;
              examined++;
              const report = seamReport(rateHz,left,right);
              if (report.blocked) continue;
              // Never pass by making the old loop worse or moving the step
              // to a different voice or to the following turn.
              const safe = report.seams.every((row,i) => {
                const base = original.seams[i];
                const peak = Math.max(row.switchStep,row.editedStep);
                return row.baseStep <= base.baseStep && row.switchStep <= base.switchStep &&
                       row.editedStep <= base.editedStep &&
                       (!base.warning || peak < Math.max(base.switchStep,base.editedStep));
              });
              if (!safe) continue;
              const peak = Math.max(...report.seams.map(s=>Math.max(s.switchStep,s.editedStep)));
              const addedFrames = loopStart-left+right-loopEnd;
              // Prefer keeping the entrance fixed on exact ties (iteration order).
              if (!candidate || peak < candidate.peak ||
                  (peak === candidate.peak && addedFrames < candidate.addedFrames))
                candidate = {...report,peak,addedFrames};
            }
          }
        }
        return {original,examined,candidate,isCurrent:()=>pending === token && !cursor,
                ...(fence ? {protection:structuredClone(fence)} : {})};
      }
      function advance(rateHz,first,count,loopStart,loopEnd) {
        if (pending !== token) return null;
        check(!cursor || (cursor.rateHz === rateHz && cursor.first === first &&
              cursor.start === loopStart && cursor.end === loopEnd), "discontinuous loop handoff");
        check(!fence || (rateHz === fence.rateHz && loopStart >= fence.earliest &&
              loopStart <= fence.loopStart && loopEnd >= fence.loopEnd && loopEnd <= fence.latest),
              "outside protected loop");
        const previousRevision = revision;
        const report = limit === null ? null : seamReport(rateHz,loopStart,loopEnd);
        const block = composeLoop(rateHz,first,count,loopStart,loopEnd,report?.blocked ? undefined : next);
        if (!block.wraps) {
          cursor = {rateHz,first:block.nextFrame,start:loopStart,end:loopEnd};
          return {...block,previousRevision,switchOffset:null};
        }
        if (report?.blocked) {
          cancel();
          return {...block,previousRevision,switchOffset:null,seamReport:report};
        }
        // All voices and all output samples have been validated and prepared.
        // An offset of count means the next block starts on the new revision.
        if (!adopt(next)) return null;
        const snapshot = revision;
        return {...block,previousRevision,revision:snapshot,switchOffset:loopEnd-first,
                ...(report ? {seamReport:report} : {}),isCurrent:() => snapshot === revision};
      }
      advance.seamReport = seamReport;
      advance.suggestLoop = suggestLoop;
      return advance;
    }
    return {prepare,prepareLoop,cancel};
  }
  function copyPacket(pcm,offset,start,frames) {
    const bytes = Buffer.alloc(24+2*frames);
    bytes.write("OSTFPCM1");
    bytes.writeUInt32LE(48000,8);
    bytes.writeUInt32LE(frames,12);
    bytes.writeBigUInt64LE(BigInt(start),16);
    if (offset < pcm.length) pcm.copy(bytes,24,offset,Math.min(offset+2*frames,pcm.length));
    return bytes;
  }
  function collect(rateHz, first, count, throughTail) {
    const {start,frames} = sourceWindow(rateHz,first,count);
    if (throughTail) {
      const stems = [...active.values()];
      const origin = stems[0].origin;
      const end = origin + Math.max(...stems.map(s => s.pcm.length/2));
      // The last requested host sample must be inside the longest stem.
      // Its right interpolation neighbor can be the first sample of silence.
      check(stems.every(s => s.origin === origin) && start >= origin &&
            BigInt(first+count-1)*48000n < BigInt(end)*BigInt(rateHz),
            "outside aligned stem range");
    }
    const packets = new Map();
    for (const [id, {origin,pcm}] of active) {
      const offset = 2*(start-origin);
      if (!throughTail) check(offset >= 0 && offset+2*frames <= pcm.length, "outside common stem range");
      packets.set(id,copyPacket(pcm,offset,start,frames));
    }
    return {revision,rateHz,first,count,start,frames,packets};
  }
  // Split on the host clock. Padding the source before its first sample
  // would let interpolation leak that sample into the preceding host frame.
  function clip(rateHz,first,count,origin,end) {
    const boundary = frame => Number((BigInt(frame)*BigInt(rateHz)+47999n)/48000n);
    const begin = Math.min(first+count,Math.max(first,boundary(origin)));
    const stop = Math.max(begin,Math.min(first+count,boundary(end)));
    return {begin,stop};
  }
  // Independently placed stems can begin with a consonant before the note.
  // Clip each on the same absolute host clock, never relative to another voice.
  function readVoiceBlocks(rateHz,first,count) {
    sourceWindow(rateHz,first,count);
    const voices = new Map();
    for (const [id,{origin,pcm}] of active) {
      const {begin,stop} = clip(rateHz,first,count,origin,origin+pcm.length/2);
      let body = null;
      if (stop > begin) {
        const {start,frames} = sourceWindow(rateHz,begin,stop-begin);
        body = {first:begin,count:stop-begin,start,frames,
                packet:copyPacket(pcm,2*(start-origin),start,frames)};
      }
      voices.set(id,{leadingSilence:begin-first,body,trailingSilence:first+count-stop});
    }
    return {revision,rateHz,first,count,voices};
  }
  // Offline float32 blocks. Evaluate at most the initial fragment and one
  // full turn per voice, preserving the absolute phase even for late seeks.
  function readVoiceLoop(rateHz,first,count,loopStart,loopEnd) {
    return composeLoop(rateHz,first,count,loopStart,loopEnd);
  }
  function composeLoop(rateHz,first,count,loopStart,loopEnd,next,prior) {
    check([first,count,loopStart,loopEnd].every(Number.isSafeInteger) &&
          loopStart >= 0 && loopStart <= first && first < loopEnd &&
          count > 0 && count <= 2880000 && count*active.size <= 11520000,
          "invalid voice loop");
    sourceWindow(rateHz,loopStart,1);
    sourceWindow(rateHz,loopEnd-1,1);
    const length = loopEnd-loopStart;
    const prefix = Math.min(count,loopEnd-first);
    const cycle = Math.min(count-prefix,length);
    const pcmF32LE = new Map();
    for (const [id,{origin,pcm}] of active) {
      const output = Buffer.alloc(count*4);
      function write(at,n,offset,source) {
        const {begin,stop} = clip(rateHz,at,n,origin,origin+pcm.length/2);
        if (begin === stop) return;
        // Subtract before converting to Number. Only local stem ticks remain.
        let tick = Number(BigInt(begin)*48000n-BigInt(origin)*BigInt(rateHz));
        for (let frame=begin;frame<stop;frame++,tick+=48000) {
          const pos = 2*Math.floor(tick/rateHz), rem = tick%rateHz;
          const a = source.readInt16LE(pos);
          const b = pos+2 < source.length ? source.readInt16LE(pos+2) : 0;
          output.writeFloatLE((a*(rateHz-rem)+b*rem)/(32768*rateHz),4*(offset+frame-at));
        }
      }
      write(first,prefix,0,prior ? prior.get(id) : pcm);
      if (cycle) write(loopStart,cycle,prefix,next ? next.get(id) : pcm);
      // Copy only completed, disjoint ranges. No per-wrap packet allocation.
      for (let done=prefix+cycle;done<count;) {
        const n = Math.min(done-prefix,count-done);
        output.copy(output,4*done,4*prefix,4*(prefix+n));
        done += n;
      }
      pcmF32LE.set(id,output);
    }
    const position = first-loopStart+count;
    const snapshot = revision;
    return {revision:snapshot,rateHz,first,count,loopStart,loopEnd,pcmF32LE,
            wraps:Math.floor(position/length),nextFrame:loopStart+position%length,
            isCurrent:() => snapshot === revision};
  }
  function readBlock(rateHz, first, count) {
    sourceWindow(rateHz,first,count);
    const stems = [...active.values()];
    const origin = stems[0].origin;
    check(stems.every(s => s.origin === origin), "unaligned stem origins");
    const end = origin + Math.max(...stems.map(s => s.pcm.length/2));
    const {begin,stop} = clip(rateHz,first,count,origin,end);
    const body = stop > begin ? collect(rateHz,begin,stop-begin,true) : null;
    return {revision,rateHz,first,count,leadingSilence:begin-first,body,
            trailingSilence:first+count-stop};
  }
  return {
    reserve,
    readVoiceLoop,
    readVoiceBlocks,
    readBlock,
    read: (rate,first,count) => collect(rate,first,count,false),
    readThroughTail: (rate,first,count) => collect(rate,first,count,true)
  };
}
