import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { choose, openVariants } from "./receive_variants.mjs";

const [file, pin, python] = process.argv.slice(2);
const project = await openVariants(readFileSync(file),pin);
const original = JSON.stringify(project.transfer);
const casts = [["extended","compact"],["compact","extended"]];
const baseline = choose(project,["extended","extended"],false);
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
}
assert.equal(JSON.stringify(project.transfer),original);
const lacking = {...project,transfer:{...project.transfer,model:{id:"missing"}}};
const result = choose(lacking,casts[0],true,python);
assert.ok(result.every(r=>r.info.route==="stored" && r.info.reason==="missing model or voicebank"));
assert.ok(result[1].wav.equals(project.voices[1][1].wav));
console.log("unapproved IPA and unknown singer blocked, missing model kept assigned cast");
