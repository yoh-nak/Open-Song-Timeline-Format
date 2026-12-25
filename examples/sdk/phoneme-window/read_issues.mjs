// Independent, bounded reader for the mixed-notation duet. No SDK imports.
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readFileSync } from "node:fs";
import { reconstruct } from "./reconstruct_pitch.mjs";

function one(items, key, value) {
  const hits = items.filter(x => x[key] === value);
  assert.equal(hits.length, 1, key);
  return hits[0];
}

function match(actual, expected) {
  for (const [key, value] of Object.entries(expected))
    assert.deepEqual(actual[key], value, key);
}

function clock(score) {
  const changes = score.timeline.tempoChanges;
  assert.equal(changes[0].at, 0);
  assert(Number.isSafeInteger(score.ppq) && score.ppq > 0);
  const segments = changes.map(({at, bpm}, i) => {
    assert(Number.isSafeInteger(at) && (!i || at > changes[i-1].at));
    assert(Number.isSafeInteger(bpm) && bpm > 0);
    const step = 48000 * 60 / (score.ppq * bpm);
    assert(Number.isSafeInteger(step) && step > 0, "requires integral frames per tick");
    return {at, step};
  });
  return tick => {
    assert(Number.isSafeInteger(tick) && tick >= 0);
    const frame = segments.reduce((sum, {at, step}, i) =>
      sum + Math.max(0, Math.min(tick, segments[i+1]?.at ?? tick) - at) * step, 0);
    assert(Number.isSafeInteger(frame));
    return frame;
  };
}

function readIssues(bytes, {audit, report, bindings, startFrame, moves, pitchEdit}, pitch) {
  const score = JSON.parse(bytes.toString("utf8"));
  match(audit, {format:"timed-xsampa/1", singerBindings:bindings,
    sourceSha256:createHash("sha256").update(bytes).digest("hex")});
  if (pitch) {
    assert.equal(audit.diagnostics.length,0);
    if (pitchEdit) {
      match(audit.pitchEdit,pitchEdit);
      assert.equal(pitchEdit.sourceSha256,audit.sourceSha256);
    } else assert.equal(audit.pitchEdit,undefined);
  } else {
    match(report, {format:"offline-preflight/1", code:"unsupported-phoneme",
      sourceSha256:audit.renderSourceSha256});
    assert.match(report.sourceSha256, /^[a-f0-9]{64}$/);
  }
  assert(Number.isSafeInteger(startFrame) && startFrame >= 0);
  const frame = clock(score), rows = [];
  const performances = score.tracks.flatMap(track => track.clips.flatMap(clip =>
    (clip.vocalPerformances ?? []).map(perf => ({track, clip, perf, voiceId:perf.voiceId}))));
  assert.equal(performances.length, report.voices.length);
  if (pitch && pitchEdit) one(performances,"voiceId",pitchEdit.voiceId);
  assert.equal(moves.length, (audit.boundaryMoves ?? []).length);
  let applied = 0;
  for (const {voiceId, track, clip, perf} of performances) {
    const voice = one(report.voices, "voiceId", voiceId);
    const {capabilities:caps, outputPcm:pcm} = voice;
    assert(bindings[voiceId]);
    match(voice, {singerBinding:bindings[voiceId]});
    if (!pitch) {
      match(voice, {clipId:clip.id, trackId:track.id, ppq:score.ppq});
      match(caps, {singerBinding:bindings[voiceId]});
    }
    match(pcm, {rateHz:48000, startFrame, channels:1, format:"s16le"});
    const events = perf.phonemeEvents.map(e => ({...e, begin:clip.start+e.start,
      end:clip.start+e.start+e.duration}));
    const links = audit.eventLinks[voiceId];
    assert.equal(links.length, events.length);
    for (const move of moves.filter(m => m.voiceId === voiceId)) {
      const left = one(events,"id",move.left), right = one(events,"id",move.right);
      assert.equal(left.end, move.fromTick);
      assert.equal(right.begin, move.fromTick);
      assert(left.begin < move.toTick && move.toTick < right.end);
      match(one(audit.boundaryMoves.filter(m => m.voiceId === voiceId),"eventId",right.id),
        {fromTick:move.fromTick, toTick:move.toTick, fromFrame:frame(move.fromTick), toFrame:frame(move.toTick)});
      left.end = right.begin = move.toTick;
      applied++;
    }
    const edit = pitchEdit?.voiceId === voiceId ? pitchEdit : null;
    const target = pitch && reconstruct({score,clip,perf,plan:voice.pitchPlan,edit,frame,one,match});
    const phones = [];
    let missing = 0;
    for (const e of events) {
      const {alphabet,symbol,unitId,id:eventId} = e;
      const ipa = alphabet === "ipa" ? symbol : alphabet === "xsampa" ?
        new Map([["M","ɯ"],["A","ɑ"],["E","ɛ"]]).get(symbol) : undefined;
      assert(ipa && e.begin < e.end);
      const link = one(links,"eventId",eventId);
      const begin = frame(e.begin), end = frame(e.end);
      match(link, {unitId, alphabet, symbol, requestedIPA:ipa, startFrame:begin, endFrame:end,
        sourceNoteId:e.noteId ?? null});
      const noteId = e.noteId ?? one(events.filter(x => x.noteId),"unitId",unitId).noteId;
      const note = one(clip.notes,"id",noteId);
      match(link, {resolvedNoteId:noteId, noteOffsetFrames:begin-frame(clip.start+note.start)});
      if (pitch) {
        assert(voice.supportedIPA.includes(ipa));
        phones.push(target.phone(link));
        continue;
      }
      if (caps.supportedIPA.includes(ipa)) continue;
      missing++;
      const unit = one(score.lyrics.units,"id",unitId);
      const {text,pronunciation} = unit;
      const language = one(unit.phonetics,"alphabet","ipa").language;
      match(one(audit.diagnostics.filter(d => d.voiceId === voiceId),"eventId",eventId),
        {code:"unsupported-phoneme", engineId:caps.engineId, alphabet, symbol, ipa});
      match(one(voice.unsupported,"eventId",eventId), {alphabet:"ipa",symbol:ipa});
      const issue = one(voice.phonemeIssues,"unitId",unitId);
      match(issue,{text,pronunciation,language});
      match(one(issue.events,"eventId",eventId), {sourceEventId:eventId, noteId,
        alphabet:"ipa", symbol:ipa, startTick:e.begin, endTick:e.end, startFrame:begin, endFrame:end});
      rows.push({voiceId,eventId,unitId,noteId,text,pronunciation,language,alphabet,symbol,ipa,
        sourceFrame:frame(clip.start+e.start), startFrame:begin, endFrame:end, offsetFrames:begin-startFrame});
    }
    if (pitch) {
      if (edit) {
        const songTick = clip.start+edit.at;
        const assigned = phones.filter(p => p.noteId === edit.noteId);
        match(audit.pitchEdit,{songTick,pointFrame:frame(songTick),
          interpolation:one(perf.pitchCurves,"id",edit.curveId).interpolation,
          firstPhoneFrame:assigned.length ? Math.min(...assigned.map(p => p.startFrame)) : null});
      }
      rows.push({voiceId,notes:target.notes,phones});
      continue;
    }
    assert.equal(voice.unsupported.length, missing);
    assert.equal((voice.phonemeIssues ?? []).flatMap(x => x.events).length, missing);
  }
  assert.equal(applied,moves.length);
  if (pitch) return rows;
  assert.equal(audit.diagnostics.length,rows.length);
  assert(rows.length > 0);
  match(report, {unsupportedEventCount:rows.length, blockedVoiceCount:new Set(rows.map(x=>x.voiceId)).size});
  return rows;
}

try {
  const pitch = process.argv[3] === "--pitch";
  assert.equal(process.argv.length,pitch ? 4 : 3);
  const rows = readIssues(readFileSync(process.argv[2]), JSON.parse(readFileSync(0,"utf8")),pitch);
  console.log(JSON.stringify(rows));
} catch (error) {
  console.error("Invalid diagnostic:", error.message);
  process.exitCode = 2;
}
