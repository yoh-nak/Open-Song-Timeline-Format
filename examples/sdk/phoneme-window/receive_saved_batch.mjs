// Independent replay check for the mixed-language saved-batch fixture.
import assert from "node:assert/strict";
import {readFileSync} from "node:fs";
import {join} from "node:path";
import {createHash} from "node:crypto";

const read = name => readFileSync(join(process.argv[2],name));
const json = name => JSON.parse(read(name));
const before = json("before.ostf"), score = json("candidate.ostf"), journal=json("journal.json");
assert.deepEqual(before.tracks,score.tracks);
function lyrics(s) {
  return s.lyrics.units.map(({id,text,pronunciation})=>({id,text,pronunciation}));
}
assert.deepEqual(lyrics(before),lyrics(score));
const hash = createHash("sha256").update(read("candidate.ostf")).digest("hex");
const ipa = s => s==="M" ? "ɯ" : s;
for(const name of ["lead","duet"]) {
  const report=json(name+"/notation.json");
  assert.equal(report.sourceSha256,hash);
  const {entries,journalSha256}=report.savedPronunciations;
  assert.equal(journalSha256,journal.sha256);
  assert.deepEqual(entries.map(e=>e.index), name==="lead" ? [2,0,1] : [2,0,1,3]);
  const replacements=new Map();
  for(const e of entries) {
    const edit=journal.data.edits[e.index];
    assert.equal(e.unitId,edit.unitId);
    assert.equal(e.language,edit.language);
    assert.equal(e.origin,edit.manual ? "manual" : "fixture-dictionary/1");
    assert.equal(e.voiceId,e.index===3 ? "voice.lower" : "voice.lead");
    if(!edit.manual) {
      assert.equal(e.language,"es");
      assert.equal(score.lyrics.units.find(u=>u.id===e.unitId).pronunciation,"mi");
    }
    const tokens=edit.manual?.symbols ?? ["m","i"];
    assert.deepEqual(e.symbols,tokens);
    assert.deepEqual(e.ipa,tokens.map(ipa));
    assert.equal(e.eventIds.length,tokens.length);
    e.eventIds.forEach((id,i)=>{
      const key=e.voiceId+"/"+id;
      assert(!replacements.has(key));
      replacements.set(key,{unit:e.unitId,token:ipa(tokens[i])});
    });
  }
  for(const [index,track] of score.tracks.entries()) {
    const {voiceId,phonemeEvents}=track.clips[0].vocalPerformances[0];
    const base=json("base/"+index+".request.json");
    const actual=json(name+"/"+index+".request.json");
    const oldAudio=read("base/"+index+".wav"), newAudio=read(name+"/"+index+".wav");
    assert.equal(newAudio.length,44+249600*2);
    assert.equal(actual.phonemes.length,41);
    assert.deepEqual(base.units,actual.units);
    assert.deepEqual(base.notes,actual.notes);
    assert.deepEqual(base.pitchCurves,actual.pitchCurves);
    for(const [i,phone] of base.phonemes.entries()) {
      const key=voiceId+"/"+phone.id;
      const replacement=replacements.get(key);
      const original=phonemeEvents.find(e=>e.id===phone.id);
      assert.equal(ipa(original.symbol),phone.symbol);
      if(replacement) {
        assert.equal(original.unitId,replacement.unit);
        replacements.delete(key);
      }
      const symbol=replacement?.token ?? phone.symbol;
      assert.deepEqual(actual.phonemes[i],{...phone,symbol});
      if(symbol!==phone.symbol) {
        const offset=f=>44+2*(f-23040);
        const segment=b=>b.subarray(offset(phone.startFrame),offset(phone.endFrame));
        assert(!segment(oldAudio).equals(segment(newAudio)));
      }
    }
  }
  assert.equal(replacements.size,0);
  console.log(name,entries.length,"choices and 82 timed events PASS");
}
