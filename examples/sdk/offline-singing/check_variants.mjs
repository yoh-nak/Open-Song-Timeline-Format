import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { choose, openVariants } from "./receive_variants.mjs";

const [file, pin, python] = process.argv.slice(2);
const project = await openVariants(readFileSync(file),pin);
const original = JSON.stringify(project.transfer);
const casts = [["extended","compact"],["compact","extended"]];
const baseline = choose(project,["extended","extended"],false);
for (const invalid of [[20999,22000],[24000,24000],[40000,39000],[22000,252481],[23000.5,25000]]) {
  assert.throws(() => choose(project,casts[0],true,undefined,invalid),/invalid frame range/);
}
assert.throws(() => choose(project,casts[0],false),/IPA approval/);
assert.throws(() => choose(project,["unknown","extended"],true),/no confirmed render/);
for (const cast of casts) {
  const stored = choose(project,cast,true);
  const fresh = choose(project,cast,true,python);
  for (const [i,name] of cast.entries()) {
    const {info,wav} = fresh[i];
    assert.equal(info.route,"resynthesized",info.reason);
    assert.equal(info.singer,name);
    assert.equal(stored[i].info.route,"stored");
    assert.ok(wav.equals(stored[i].wav));
    assert.equal(wav.equals(baseline[i].wav),name==="extended");
    assert.equal(info.startFrame,21000);
    assert.equal(info.frameCount,231480);
    const changes = info.approximations.map(d=>[d.language,d.source,d.requested]);
    assert.deepEqual(changes,name==="extended" ? [] :
      [["ja","ɯ","u"],["en","ɑ","a"],["zh","y","i"],["fr","ɛ","e"]]);
    assert.ok(!wav.subarray(44+2*(194000-21000),44+2*(202000-21000)).some(Boolean));
    console.log(info.voice,name,"PCM identical, substitutions",changes.length);
  }
  const windows = [[21000,22500],[33999,41001],[92731,112003],[106900,107900],
                   [193000,203000],[193001,214111],[204000,205000],[252001,252480]];
  for (const [start,end] of windows) {
    const slice = choose(project,cast,true,undefined,[start,end]);
    const resumed = choose(project,cast,true,python,[start,end]);
    for (const [i,{info,wav}] of resumed.entries()) {
      assert.equal(info.route,"resynthesized",info.reason);
      assert.equal(info.startFrame,start);
      assert.equal(info.frameCount,end-start);
      assert.equal(wav.readUInt32LE(4),wav.length-8);
      assert.equal(wav.readUInt32LE(40),2*(end-start));
      assert.ok(wav.equals(slice[i].wav));
      assert.ok(wav.subarray(44).equals(fresh[i].wav.subarray(44+2*(start-21000),44+2*(end-21000))));
      const c = info.contextPcm;
      assert.ok(c.frameCount<231000 && c.startFrame<=start);
      assert.ok(c.startFrame+c.frameCount>=Math.min(252000,end+1440));
      if (start>=24000) assert.equal(info.resumedAt,c.startFrame);
      if (start===33999) assert.deepEqual([c.startFrame,c.frameCount],[24000,36000]);
    }
    console.log(cast.join("/"),start,end,"both windows identical");
  }
}
assert.equal(JSON.stringify(project.transfer),original);
const lacking = {...project,transfer:{...project.transfer,model:{id:"missing"}}};
const result = choose(lacking,casts[0],true,python);
assert.ok(result.every(r=>r.info.route==="stored" && r.info.reason==="missing model or voicebank"));
assert.ok(result[1].wav.equals(project.voices[1][1].wav));
console.log("unapproved IPA and unknown singer blocked, missing model kept assigned cast");

// Only the affected voice falls back. Never pass a sibling singer's state to the engine.
const lead = project.voices[0][0];
const index = lead.resumeIndex;
lead.resumeIndex = project.voices[0][1].resumeIndex;
const range = [193001,214111];
const wrong = choose(project,casts[0],true,python,range);
assert.equal(wrong[0].info.route,"stored");
assert.match(wrong[0].info.reason,/stale resume index/);
assert.ok(wrong[0].wav.equals(choose(project,casts[0],true,null,range)[0].wav));
assert.equal(wrong[1].info.route,"resynthesized");
delete lead.resumeIndex;
const legacy = choose(project,casts[0],true,python,range);
assert.equal(legacy[0].info.route,"resynthesized");
assert.equal(legacy[0].info.contextPcm.frameCount,231000);
assert.ok(legacy[0].wav.equals(wrong[0].wav));
lead.resumeIndex = index;
console.log("swapped checkpoint isolated, old package full-render fallback identical");
