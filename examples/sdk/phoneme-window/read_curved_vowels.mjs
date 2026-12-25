// Independent bounded reader for the curved five-vowel fixture.
import assert from "node:assert/strict";
import {readFileSync} from "node:fs";
import {join} from "node:path";
import {reconstruct} from "./reconstruct_pitch.mjs";

function one(items,key,value) {
  const found = items.filter(v => v[key]===value);
  assert.equal(found.length,1,key);
  return found[0];
}

function match(actual,expected) {
  for (const [key,v] of Object.entries(expected)) assert.deepEqual(actual[key],v,key);
}

const root = process.argv[2];
const read = path => JSON.parse(readFileSync(join(root,path)));
for (const name of ["dry","wet","edit","fresh"]) {
  const score = read(["dry","wet"].includes(name) ? "phrase.ostf" : "edit.ostf");
  assert.equal(score.ppq,960);
  assert.deepEqual(score.timeline.tempoChanges,[{at:0,bpm:125},{at:1248,bpm:60}]);
  const frame = t => 24*Math.min(1248,t)+50*Math.max(0,t-1248);
  const audit = read(name+"/notation.json");
  for (const [i,track] of score.tracks.entries()) {
    const [clip] = track.clips;
    const [perf] = clip.vocalPerformances;
    const {voiceId,pitchPlan:plan} = read(name+"/"+i+".report.json");
    assert.equal(voiceId,perf.voiceId);
    const target = reconstruct({score,clip,perf,plan,frame,one,match});
    const links = audit.eventLinks[voiceId];
    assert.equal(links.length,5);
    for (const event of perf.phonemeEvents) {
      const link = one(links,"eventId",event.id);
      const {noteId,unitId,alphabet,symbol,start,duration} = event;
      assert.equal(alphabet,"xsampa");
      assert(["i","e","o","a"].includes(symbol));
      match(link,{unitId,alphabet,symbol,requestedIPA:symbol,resolvedNoteId:noteId,
        startFrame:frame(clip.start+start),endFrame:frame(clip.start+start+duration)});
      const phone = target.phone(link);
      if (i===0 && noteId==="lead.2") {
        assert.equal(phone.segments.length,2);
        match(phone.segments[1],{startFrame:29952,firstCents:0});
      }
    }
  }
}
console.log("40 event windows and tempo interpolation PASS");
