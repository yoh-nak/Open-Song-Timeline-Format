import assert from "node:assert/strict";
import {createHash} from "node:crypto";
import {existsSync,mkdirSync,readFileSync} from "node:fs";
import {join} from "node:path";
import {fileURLToPath} from "node:url";
import {execFileSync} from "node:child_process";
import {exportProjectStems} from "./export_stems.mjs";
import {openVariants,selectCast} from "./receive_variants.mjs";
import {processEngine} from "./singing_host.mjs";

const [file,pin,exe,root,python] = process.argv.slice(2);
const bytes = readFileSync(file);
const bundle = await openVariants(bytes,pin);
const cast = ["extended","compact"];
const policy = "allow-approximation";
const range = [88400,112800];
const sha = data=>createHash("sha256").update(data).digest("hex");
mkdirSync(root);
const rejected = join(root,"rejected");
const bad = Buffer.from(bytes);
bad[100]^=1;
await assert.rejects(exportProjectStems(bad,pin,cast,rejected,{policy}),/unconfirmed project/);
await assert.rejects(exportProjectStems(bytes,pin,cast,rejected),/IPA approval/);
await assert.rejects(exportProjectStems(bytes,pin,cast,rejected,{policy,requireFresh:true}),/missing-engine/);
await assert.rejects(exportProjectStems(bytes,pin,cast,rejected,{policy,range:[19687,88400]}),/invalid range/);
assert.ok(!existsSync(rejected));

async function check(name,options,expected,selection=cast) {
  const dir = join(root,name);
  const manifest = await exportProjectStems(bytes,pin,selection,dir,{policy,...options});
  assert.deepEqual(JSON.parse(readFileSync(join(dir,"stems.json"))),manifest);
  assert.equal(manifest.packageSha256,pin);
  assert.equal(manifest.sourceSha256,bundle.transfer.scoreSha256);
  assert.deepEqual(manifest.stems.map(s=>s.route),expected);
  assert.deepEqual(manifest.stems.map(s=>s.singer),selection);
  const [start,end] = options.range ?? [19688,168272];
  const reference = selectCast(bundle,selection,true);
  for (const [i,s] of manifest.stems.entries()) {
    const v = reference[i];
    assert.deepEqual(s.approximations,v.changes);
    assert.equal(s.requestId,v.job.requestId);
    assert.equal(s.pcm.startFrame,start);
    assert.equal(s.pcm.frameCount,end-start);
    const path = join(dir,s.file);
    const packet = readFileSync(path);
    assert.equal(sha(packet),s.sha256);
    assert.equal(packet.toString("hex",24,56),manifest.sourceSha256);
    assert.equal(packet.toString("hex",56,88),manifest.planId);
    const block = execFileSync(exe,[path,s.sha256,(start-13)+":"+(end-start+30)],{windowsHide:true});
    assert.equal(block.readInt32LE(0),end-start);
    assert.equal(block.length,4*(end-start+31));
    for (let f=start-13;f<end+17;f++) {
      const sample = f<start || f>=end ? 0 : v.raw.readInt16LE(2*(f-19688))/32768;
      assert.equal(block.readFloatLE(4*(f-start+14)),sample);
    }
  }
  console.log(name,start,end,manifest.stems.map(s=>[s.route,s.reason,s.resumedAt,s.approximations.length]));
  return manifest;
}
const stored = ["stored","stored"];
const full = await check("full",{},stored);
assert.deepEqual(full.stems.map(s=>s.reason),["missing-engine","missing-engine"]);
assert.deepEqual(full.stems.map(s=>s.approximations.length),[0,4]);
const slice = await check("slice",{range},stored);
assert.notEqual(full.planId,slice.planId);
const reverse = await check("reverse",{range},stored,[...cast].reverse());
assert.notEqual(reverse.planId,slice.planId);
if (python) {
  const engine = fileURLToPath(new URL("./continuous.py",import.meta.url));
  const routes = full.stems.map(s=>[s.voiceId,{
    engine:{id:"continuous",version:"1",sha256:sha(readFileSync(engine))},
    model:null,voicebank:null,
    call:processEngine(python,["-B","-X","utf8",engine,"--singer",s.singer])
  }]);
  const both = await check("fresh",{routes,range,requireFresh:true},["resynthesized","resynthesized"]);
  assert.ok(both.stems.every(s=>Number.isSafeInteger(s.resumedAt) && s.resumedAt<=range[0]));
  const mixed = await check("mixed",{routes:routes.slice(0,1),range},["resynthesized","stored"]);
  for (const m of [both,mixed]) {
    assert.equal(m.planId,slice.planId);
    assert.deepEqual(m.stems.map(s=>s.sha256),slice.stems.map(s=>s.sha256));
  }
  const [id,route] = routes[0];
  const stale = [[id,{...route,engine:{...route.engine,version:"2"}}]];
  const fallback = await check("stale",{routes:stale,range},stored);
  assert.equal(fallback.stems[0].reason,"engine-mismatch");
  await assert.rejects(exportProjectStems(bytes,pin,cast,rejected,{policy,routes:stale,requireFresh:true}),/engine-mismatch/);
  assert.ok(!existsSync(rejected));
}
