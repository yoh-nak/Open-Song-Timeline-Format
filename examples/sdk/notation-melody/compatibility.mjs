// Run from the repository root after compiling the TypeScript SDK.
import assert from "node:assert/strict";
import { mkdirSync, writeFileSync } from "node:fs";
import * as sdk from "../../../sdk/typescript/dist/core-entry.js";

const dir = "artifacts/d6113-compat";
mkdirSync(dir, {recursive:true});
const note = (id,startTick,pitch) => ({id,startTick,endTickExclusive:startTick+480,pitch});
const score = sdk.stageNotationMelody(8, [note("a",0,60),note("b",9600,67)],
  undefined,false,[note("c",480,48),note("d",12480,50)],false,[],[[0,4,4],[5,3,4]]);
const base = sdk.stageNotationRepeats(score.copyBytes(),[[0,5,2]]).copyBytes();
const set = (s,r) => sdk.stageNotationMultiMeasureRests(s,r).copyBytes();
const added = set(base,[[1,5]]);
const resized = set(added,[[2,5]]);
const cleared = set(resized,[]);
assert.deepEqual(cleared,base);
const old = JSON.parse(Buffer.from(base));
old.notation.extensions = {"io.github.yoh-nak.ostf.multimeasure-rests":{
  version:"1.0.0",data:{groups:[old.notation.measures.slice(1,5).map(m=>m.id)]}}};
const legacy = new TextEncoder().encode(JSON.stringify(old));
assert.deepEqual(sdk.readNotationMultiMeasureRests(legacy),[[1,5]]);
const marked = sdk.stageNotationMarks(legacy,[["a","staccato"]],[]).copyBytes();
const preserved = sdk.stageNotationMarks(marked,[],[]).copyBytes();
assert.deepEqual(preserved,legacy);
const convert = sdk.exportNotationMultiMeasureRests;
const [result,errors] = convert(preserved,"d6-113");
assert.deepEqual(errors,[]);
const migrated = result.copyBytes();
assert.deepEqual(migrated,added);
const warning = ["OSTF.MULTI_MEASURE_REST_DISPLAY_LOSS"];
for (const input of [legacy,migrated,resized]) {
  assert.deepEqual(convert(input,"ostf-6.0.0"),[null,warning]);
  const [output,diagnostics] = convert(input,"ostf-6.0.0",true);
  assert.deepEqual(diagnostics,warning);
  assert.deepEqual(output.copyBytes(),base);
}
const released = convert(migrated,"ostf-6.0.0",true)[0].copyBytes();
for (const [name,data] of Object.entries({base,legacy,preserved,migrated,added,resized,cleared,released}))
  writeFileSync(dir+"/"+name+".ostf",data);
