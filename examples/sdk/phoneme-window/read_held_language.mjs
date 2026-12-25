// Independent reader for the five-source, three-note IPA selection example.
import assert from "node:assert/strict";
import {createHash} from "node:crypto";
import {readFileSync} from "node:fs";
import {join} from "node:path";
import {reconstruct} from "./reconstruct_pitch.mjs";

function one(items,key,value) {
  const hits = items.filter(x => x[key] === value);
  assert.equal(hits.length,1,key);
  return hits[0];
}

function match(actual,expected) {
  for (const [k,v] of Object.entries(expected)) assert.deepEqual(actual[k],v,k);
}

function read(root,audit) {
  function input(name,key) {
    const bytes = readFileSync(join(root,name));
    assert.equal(createHash("sha256").update(bytes).digest("hex"),audit[key]);
    return JSON.parse(bytes);
  }
  const score = input("source.ostf","sourceSha256");
  const policy = input("choice.json","sharedChoiceSha256");
  const selection = input("selection.json","selectionSha256");
  const report = JSON.parse(readFileSync(join(root,"selected/0.report.json")));
  const voiceId = "voice.lead", unitId = "unit.sa";
  const clip = score.tracks[0].clips[0];
  const perf = one(clip.vocalPerformances,"voiceId",voiceId);
  const unit = one(score.lyrics.units,"id",unitId);
  assert.deepEqual(one(audit.lyricUnits,"id",unitId),unit);
  const row = one(policy.choices,"voiceId",voiceId);
  const chosen = one(selection.selections,"voiceId",voiceId);
  match(row,{unitId,language:"ja"});
  match(chosen,{unitId,symbols:["s","a"]});
  match(report,{voiceId,appliedAlternatives:[chosen]});
  const src = perf.phonemeEvents;
  assert.equal(src.length,5);
  assert(src.every(e => e.unitId === unitId && e.alphabet === "xsampa" && ["s","a"].includes(e.symbol)));
  const sourceTicks = [clip.start+src[0].start,...src.map(e => clip.start+e.start+e.duration)];
  src.forEach((e,i) => assert.equal(clip.start+e.start,sourceTicks[i]));
  const sourceEventIds = src.map(e => e.id), sourceSymbols = src.map(e => e.symbol);
  match(row,{eventIds:sourceEventIds,sourceSymbols});
  const {ticks,eventIds,noteIds,symbolIndices} = row.timing;
  match(row.timing,{sourceTicks,symbolIndices:[0,1,1,1],
    ticks:[sourceTicks[0],...clip.notes.map(n => clip.start+n.start),sourceTicks.at(-1)],
    noteIds:[clip.notes[0].id,...clip.notes.map(n => n.id)]});
  assert.equal(eventIds.length,4);
  assert.equal(new Set(eventIds).size,4);
  const tempos = score.timeline.tempoChanges;
  assert.deepEqual(tempos,[{at:0,bpm:120},{at:1440,bpm:60}]);
  const frame = t => 48000*60/score.ppq*(Math.min(t,1440)/120+Math.max(0,t-1440)/60);
  const frames = ticks.map(frame);
  const changes = audit.timingChanges[voiceId];
  assert.deepEqual(changes,report.timingChanges);
  match(one(changes,"unitId",unitId),{sourceEventIds,sourceSymbols,sourceTicks,
    sourceNoteIds:src.map(e => e.noteId),ticks,frames,eventIds,noteIds,symbolIndices,
    selectedSymbols:chosen.symbols});
  const target = reconstruct({score,clip,perf,plan:report.pitchPlan,frame,one,match,
    projectedCount:eventIds.length});
  const links = audit.eventLinks[voiceId];
  assert.equal(links.length,4);
  return eventIds.map((eventId,i) => {
    const link = one(links,"eventId",eventId);
    const note = one(clip.notes,"id",noteIds[i]);
    match(link,{unitId,sourceEventIds,symbolIndex:symbolIndices[i],sourceNoteId:null,
      alphabet:null,symbol:null,resolvedNoteId:note.id,requestedIPA:chosen.symbols[symbolIndices[i]],
      startFrame:frames[i],endFrame:frames[i+1],noteOffsetFrames:frames[i]-frame(clip.start+note.start)});
    return target.phone(link);
  });
}

try {
  const root = process.argv[2];
  const data = process.argv[3] === "--stdin" ? readFileSync(0) : readFileSync(join(root,"selected/notation.json"));
  console.log(JSON.stringify(read(root,JSON.parse(data))));
} catch (error) {
  console.error(error.message);
  process.exitCode = 2;
}
