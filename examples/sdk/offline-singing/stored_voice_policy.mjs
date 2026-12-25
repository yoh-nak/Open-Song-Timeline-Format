// Host-only restriction. Never read permissions from project or worker data.
export function storedVoicePolicy(storedVoiceIds,voiceOrder) {
  if (storedVoiceIds!==undefined && (!Array.isArray(storedVoiceIds) ||
      new Set(storedVoiceIds).size!==storedVoiceIds.length ||
      Array.from(storedVoiceIds).some(id=>typeof id!=="string" || !id.trim())))
    throw Error("invalid stored voice list");
  const allowed=storedVoiceIds===undefined?null:new Set(storedVoiceIds);
  if (allowed && voiceOrder)
    for (const id of allowed)
      if (!voiceOrder.includes(id)) throw Error("cast: unknown stored voice "+id);
  function checkStored(voices,usesStored) {
    if (!allowed) return;
    for (const id of allowed)
      if (!voices.some(v=>v.voiceId===id)) throw Error("cast: unknown stored voice "+id);
    const diagnostics=voices.filter(v=>usesStored(v) && !allowed.has(v.voiceId))
      .map(({voiceId,route})=>({code:"stored-voice-denied",voiceId,route}));
    if (diagnostics.length)
      throw Object.assign(Error("cast: stored voice not permitted"),{diagnostics});
  }
  return {
    ids:allowed?[...allowed]:undefined,
    checkStored,
    checkReceipt(receipt) {
      if (allowed) checkStored(receipt.voices,v=>v.mode==="stored");
    }
  };
}
