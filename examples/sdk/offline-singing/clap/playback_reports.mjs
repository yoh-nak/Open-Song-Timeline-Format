// Control-thread example for a reviewed incoming group, not a CLAP extension.
import {randomBytes} from "node:crypto";
import {knownStates,readCastState,sourceWindow} from "../cast_receiver.mjs";

// orderedPackets is the actual incoming group in native player order.
// A run ID correlates trusted child output. It does not authenticate a process.
function checkedGroup(bytes,pin,orderedPackets) {
  const state=readCastState(bytes,pin);
  if (!state.requestIds || !Array.isArray(orderedPackets) ||
      ![2,3].includes(orderedPackets.length)) throw Error("playback: expected identified group");
  const order=orderedPackets.map(([id])=>id);
  if (new Set(order).size!==order.length ||
      order.some(id=>!state.voiceOrder.includes(id))) throw Error("playback: invalid order");
  const hashes=knownStates(orderedPackets);
  if (order.some(id=>hashes[id]!==state.packetSha256[id])) throw Error("playback: packet mismatch");
  return {state,pin,order,hashes};
}

export function bindIncomingReports(bytes,pin,orderedPackets) {
  return bind(checkedGroup(bytes,pin,orderedPackets));
}

// One binding per transition. Never infer which singer failed from a timestamp.
export function bindTransitionReports(before,after) {
  const snapshot=side=>checkedGroup(side.bytes,side.sha256,side.orderedPackets);
  const outgoing=snapshot(before), incoming=snapshot(after);
  const a=outgoing.state,b=incoming.state;
  if (a.cast.sourceSha256!==b.cast.sourceSha256 || a.start!==b.start || a.frames!==b.frames ||
      outgoing.order.length!==incoming.order.length ||
      outgoing.order.some((id,i)=>id!==incoming.order[i]))
    throw Error("playback: incompatible score, window or routing");
  for (const group of [outgoing,incoming]) for (const id of group.order) {
    const singer=group.state.cast.voices[id];
    if (typeof singer?.route!=="string" || !singer.route.trim() || !singer.binding)
      throw Error("playback: missing singer assignment");
  }
  return bind(incoming,outgoing);
}

function bind(incoming,outgoing) {
  const runId=randomBytes(16).toString("hex");
  function resolve(row) {
    const group=row?.source==="incoming" ? incoming : row?.source==="outgoing" ? outgoing : undefined;
    if (!group || row?.format!=="offline-playback-report/1" || row.runId!==runId ||
        row.voiceCount!==group.order.length ||
        !Number.isSafeInteger(row.voice) || row.voice<0 || row.voice>=group.order.length)
      throw Error("playback: wrong run or player");
    const {state,pin,order,hashes}=group;
    const {first,frames,rateHz,issue,sample}=row;
    const window=sourceWindow(rateHz,first,frames);
    if (frames>512 || window.start<state.start || window.start+window.frames>state.start+state.frames ||
        !(issue==="process_failed" && sample===-1 ||
          issue==="invalid_sample" && Number.isSafeInteger(sample) && sample>=first && sample<first+frames))
      throw Error("playback: invalid failure interval or sample");
    const voiceId=order[row.voice];
    const result={runId,stateSha256:pin,voiceId,requestId:state.requestIds[voiceId],
      packetSha256:hashes[voiceId],voice:row.voice,source:row.source,issue,rateHz,first,frames,sample};
    if (outgoing) result.singer=structuredClone(state.cast.voices[voiceId]);
    return result;
  }
  // Return the two checked states, never one singer, for a mixed output.
  function resolveMix(row) {
    const bus=row?.source==="bus";
    if (!outgoing || row?.format!=="offline-playback-report/1" || row.runId!==runId ||
        row.voiceCount!==incoming.order.length || row.issue!=="invalid_sample" ||
        (bus ? row.voice!==-1 : row.source!=="mix" || !Number.isSafeInteger(row.voice) ||
         row.voice<0 || row.voice>=incoming.order.length))
      throw Error("playback: wrong mix run or scope");
    const {first,frames,rateHz,issue,sample,source}=row;
    const window=sourceWindow(rateHz,first,frames);
    if (frames>512 || window.start<incoming.state.start ||
        window.start+window.frames>incoming.state.start+incoming.state.frames ||
        !Number.isSafeInteger(sample) || sample<first || sample>=first+frames)
      throw Error("playback: invalid mix interval or sample");
    const voiceIds=bus ? incoming.order.slice() : [incoming.order[row.voice]];
    return {runId,source,voiceIds,issue,rateHz,first,frames,sample,
      outgoingStateSha256:outgoing.pin,incomingStateSha256:incoming.pin};
  }
  return Object.freeze(outgoing ? {runId,resolve,resolveMix} : {runId,resolve});
}
