// Run with npm package root, Python executable and Python package directory.
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { createHash } from "node:crypto";
import { resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const [npm, python, site] = process.argv.slice(2);
const {stagePianoScore, stageNotationGraceNotes, stageNotationSplits, stageNotationTransposition, stageNotationSpelling, stageNotationBeams, stageNotationRests, packageScore, openProject} =
  await import(pathToFileURL(resolve(npm,"dist/core-entry.js")).href);
const script = fileURLToPath(new URL("../examples/sdk/notation-melody/move_staff.py",import.meta.url));
const hash = data => createHash("sha256").update(data).digest("hex");
function run(input, args, error) {
  const cmd = "import sys,runpy;sys.path.insert(0,sys.argv.pop(1));sys.argv.pop(0);runpy.run_path(sys.argv[0],run_name='__main__')";
  const out = spawnSync(python,["-ISB","-c",cmd,resolve(site),script,...args],{input});
  assert.equal(out.status,error ? 2 : 0,out.stderr.toString());
  if (!error) return out.stdout;
  assert.equal(out.stdout.length,0);
  assert.equal(JSON.parse(out.stderr).error,error);
}
const note = (id,startTick,pitch) => ({id,startTick,endTickExclusive:startTick+120,pitch});
const upper = [0,360,480,600,720,840].map((s,i)=>note("p"+i,s,60+i));
const piano = stagePianoScore(1,upper,[],["p3"],undefined,true).copyBytes();
const beamed = stageNotationBeams(piano,["event:p4:0"]).copyBytes();
const other = [["lower",0,0,480],["lower",0,480,1440],["melody",0,960,480]];
const gap = ["melody",0,120,240];
const source = Buffer.from(stageNotationRests(beamed,[...other,gap]).copyBytes());
const expected = Buffer.from(stageNotationRests(beamed,[...other,["melody",0,120,120],["melody",0,240,120]]).copyBytes());
const inspect = data => JSON.parse(run(data,["inspect"]));
const report = inspect(source);
const rest = report.events.find(e=>e.reason==="REST" && e.sourceTick===120);
const args = ["split-rest","--event-id",rest.eventId,"--at-tick","240","--sha256",report.sourceSha256];
const preview = JSON.parse(run(source,[...args,"--preview"]));
const candidate = run(source,args);
assert.deepEqual(candidate,expected);
assert.equal(hash(source),preview.sourceSha256);
assert.equal(hash(candidate),preview.candidateSha256);
assert.deepEqual([preview.startTick,preview.splitTick,preview.endTickExclusive],[120,240,360]);
const before = JSON.parse(source), after = JSON.parse(candidate);
assert.deepEqual(preview.added,after.notation.events.slice(1,3));
assert.deepEqual(after.tracks,before.tracks);
assert.deepEqual(after.notation.spans,before.notation.spans);
assert.deepEqual(after.notation.events.filter(e=>e.voiceId==="lower-voice"),
  before.notation.events.filter(e=>e.voiceId==="lower-voice"));
for (const map of [report,inspect(candidate)]) {
  const following = map.events.find(e=>e.eventId==="event:p1:0");
  assert.equal(following.action,null);
  assert.equal(following.reason,"OUTSIDE_BEAM_GROUP");
  assert.equal(map.events.find(e=>e.eventId==="event:p4:0").action,"join");
}
run(candidate,args,"STALE_SOURCE");
run(candidate,["join","--event-id","event:p1:0","--sha256",hash(candidate)],"NOT_BEAM_BOUNDARY");
const limits={maxArchiveBytes:200000,maxExpandedBytes:200000,maxMembers:3};
const archive=(await packageScore(candidate,limits,"rest-gap","Rest gap")).original.copyBytes();
assert.deepEqual(Buffer.from((await openProject(archive,limits)).score.original.copyBytes()),candidate);
console.log("PASS rest split: preview, both voices, retained manual cut, no join across silence, stale edit and OSTFP");
// Rejoin the split gap in reverse selection order. The original eighth
// starts off the eighth grid, so it needs an explicit rest group.
const join = ["join-rests", ...preview.added.toReversed().flatMap(e=>["--event-id",e.id]),
  "--sha256",hash(candidate)];
const joinedPlan = JSON.parse(run(candidate,[...join,"--preview"]));
assert.deepEqual(joinedPlan.eventIds,preview.added.map(e=>e.id));
assert.deepEqual(joinedPlan.added,[before.notation.events[1]]);
assert.equal(joinedPlan.candidateSha256,hash(source));
assert.deepEqual(run(candidate,join),source);
run(source,join,"STALE_SOURCE");
run(candidate,[...join,"--at-tick","240"],"INVALID_SELECTION");
const lowerId = after.notation.events.find(e=>e.voiceId==="lower-voice").id;
run(candidate,[...join,"--event-id",lowerId],"DIFFERENT_VOICE");
const restored = await openProject(archive,limits);
assert.deepEqual(run(restored.score.original.copyBytes(),join),source);
console.log("PASS rest join: reversed selection, exact restoration after OSTFP, stale and cross-voice rejection");
// The second beat cannot join with a partial first beat, but all four
// rests together can be written as one full-measure rest.
const compound = stagePianoScore(2,[],[],[],undefined,false,[],[[0,6,8]],480).copyBytes();
const kept = [["melody",0,0,240],["melody",0,240,240]];
const pieces = [...kept, ...[0,240,480].map(offset=>["lower",1,offset,240]),["lower",1,720,720]];
const divided = Buffer.from(stageNotationRests(compound,pieces).copyBytes());
const whole = Buffer.from(stageNotationRests(compound,kept).copyBytes());
const restIds = JSON.parse(divided).notation.events
  .filter(e=>e.measureId==="bar:1" && e.voiceId==="lower-voice").map(e=>e.id);
const scan = id => ["inspect-rest-joins","--event-id",id];
const choices = JSON.parse(run(divided,scan(restIds.at(-1))));
assert.equal(choices.sourceSha256,hash(divided));
assert.equal(choices.before,"MEASURE_EDGE");
assert.deepEqual(choices.excluded, [restIds.slice(2),restIds.slice(1)].map(eventIds=>
  ({eventIds, reason:"UNSUPPORTED_REST_JOIN"})));
assert.equal(choices.candidates.length,1);
const [choice] = choices.candidates;
assert.deepEqual(choice.eventIds,restIds);
assert.equal(choice.startTick,480);
assert.equal(choice.endTickExclusive,1920);
assert.equal(choice.candidateSha256,hash(whole));
assert.equal(choice.added[0].fullMeasureRest,true);
const accept = ["join-rests",...choice.eventIds.flatMap(id=>["--event-id",id]),"--sha256",choices.sourceSha256];
assert.deepEqual(run(divided,accept),whole);
run(whole,accept,"STALE_SOURCE");
const isolated = JSON.parse(run(source,scan(rest.eventId)));
assert.equal(isolated.reason,"NO_ADJACENT_REST");
assert.equal(isolated.before,"NOTE");
assert.equal(isolated.after,"NOTE");
run(source,scan("event:p0:0"),"NOT_REST");
run(divided,scan("missing"),"UNKNOWN_EVENT");
console.log("PASS rest join inspection: isolated gap, skipped pairs, full-measure candidate and stale rejection");
// The second 6/8 bar starts at 480, so its only two-rest cut is 1200.
const splitScan = id => ["inspect-rest-splits","--event-id",id];
const splitChoices = JSON.parse(run(whole,splitScan(choice.added[0].id)));
assert.equal(splitChoices.sourceSha256,hash(whole));
assert.equal(splitChoices.gridTicks,120);
assert.deepEqual(splitChoices.candidates.map(c=>c.splitTick),[1200]);
assert.deepEqual(splitChoices.excluded.map(c=>c.splitTick),[600,720,840,960,1080,1320,1440,1560,1680,1800]);
const [cut] = splitChoices.candidates;
const halves = Buffer.from(stageNotationRests(compound,[...kept,["lower",1,0,720],["lower",1,720,720]]).copyBytes());
assert.equal(cut.candidateSha256,hash(halves));
assert.deepEqual(cut.added.map(e=>[e.value.type,e.value.dots]),[["quarter",1],["quarter",1]]);
const selected = ["split-rest","--event-id",cut.eventId,"--at-tick",String(cut.splitTick),"--sha256",cut.sourceSha256];
assert.deepEqual(JSON.parse(run(whole,[...selected,"--preview"])),cut);
assert.deepEqual(run(whole,selected),halves);
run(halves,selected,"STALE_SOURCE");
assert.deepEqual(JSON.parse(run(source,splitScan(rest.eventId))).candidates,[preview]);
assert.equal(JSON.parse(run(candidate,splitScan(preview.added[0].id))).reason,"NO_INTERIOR_GRID_POINT");
run(source,splitScan("event:p0:0"),"NOT_REST");
run(source,splitScan("missing"),"UNKNOWN_EVENT");
console.log("PASS rest split inspection: 6/8 pickup, exact preview and application, short rest and stale rejection");
// Same time signature, different written grouping, then a change to 6/8.
// The pickup shifts all absolute cuts. Bar 2 inherits bar 1's grouping.
const signatures = [[0,4,4],[1,5,8,[3,2]],[3,5,8,[2,3]],[4,6,8]];
const evolving = Buffer.from(stagePianoScore(5,[],[],[],undefined,false,[],signatures,480).copyBytes());
const overview = inspect(evolving);
assert.deepEqual(overview.measures.map(m=>[m.startTick,m.meter.at,m.meter.printedBeats]),[
  [0,0,[4]],[480,480,[3,2]],[1680,480,[3,2]],[2880,2880,[2,3]],[4080,4080,[6]]
]);
for (const [order,tick,left,right] of [[1,1200,720,480],[2,2400,720,480],[3,3360,480,720],[4,4800,720,720]]) {
  const bar = overview.measures[order];
  const key = overview.events.find(e=>e.measureId===bar.measureId && e.voiceId==="lower-voice").eventId;
  const options = JSON.parse(run(evolving,splitScan(key)));
  assert.deepEqual(options.measure,bar);
  assert.deepEqual(options.candidates.map(c=>c.splitTick),[tick]);
  const written = Buffer.from(stageNotationRests(evolving,[["lower",order,0,left],["lower",order,left,right]]).copyBytes());
  assert.equal(hash(written),options.candidates[0].candidateSha256);
  const joins = JSON.parse(run(written,scan(options.candidates[0].added[0].id)));
  assert.deepEqual(joins.measure,bar);
  assert.equal(joins.candidates[0].candidateSha256,hash(evolving));
}
console.log("PASS meter changes: 4/4 pickup, inherited and changed 5/8 grouping, 6/8, exact join hashes");

// A simultaneous key and meter change, then only the key changes.
const keyed = Buffer.from(stageNotationSpelling(evolving,[[0,0],[1,2],[2,-1]],[]).copyBytes());
const keyedView = inspect(keyed);
assert.deepEqual(keyedView.measures.map(m=>m.keySignature),[
  {fifths:0,at:0},{fifths:2,at:480},{fifths:-1,at:1680},{fifths:-1,at:1680},{fifths:-1,at:1680}
]);
assert.ok(overview.measures.every(m=>m.keySignature===null));
const keyRest = keyedView.events.find(e=>e.measureId==="bar:2" && e.voiceId==="lower-voice").eventId;
const keyScan = JSON.parse(run(keyed,splitScan(keyRest)));
assert.deepEqual(keyScan.measure.meter,overview.measures[2].meter);
assert.deepEqual(keyScan.measure.clefsByStaff,{staff:{sign:"G",line:2},bass:{sign:"F",line:4}});
assert.deepEqual(keyScan.candidates.map(c=>c.splitTick),[2400]);
const keyedCut = Buffer.from(stageNotationRests(keyed,[["lower",2,0,720],["lower",2,720,480]]).copyBytes());
assert.equal(keyScan.candidates[0].candidateSha256,hash(keyedCut));
const keyJoin = JSON.parse(run(keyedCut,scan(keyScan.candidates[0].added[0].id)));
assert.deepEqual(keyJoin.measure,keyScan.measure);
assert.equal(keyJoin.candidates[0].candidateSha256,hash(keyed));
console.log("PASS key change, inherited meter, clefs, split and exact rejoin");

// The same absolute split after a written-to-sounding major second down.
const transposed = Buffer.from(stageNotationTransposition(keyed,-1,-2,0).copyBytes());
const transScan = JSON.parse(run(transposed,splitScan(keyRest)));
assert.deepEqual(transScan.measure.keySignature,{fifths:1,at:1680});
assert.deepEqual(transScan.measure.soundingKeySignature,keyScan.measure.keySignature);
assert.deepEqual(transScan.measure.writtenToSounding,{diatonic:-1,chromaticSemitones:-2,octaveChange:0});
assert.deepEqual(transScan.candidates.map(c=>c.splitTick),[2400]);
const transCut = Buffer.from(stageNotationTransposition(keyedCut,-1,-2,0).copyBytes());
assert.equal(transScan.candidates[0].candidateSha256,hash(transCut));
const transJoin = JSON.parse(run(transCut,scan(transScan.candidates[0].added[0].id)));
assert.deepEqual(transJoin.measure,transScan.measure);
assert.equal(transJoin.candidates[0].candidateSha256,hash(transposed));
console.log("PASS transposition before or after rest split and exact rejoin");

// One transposed note spans three bars on the other staff.
const sustained = stagePianoScore(3,[{id:"held:a",startTick:1440,endTickExclusive:4320,pitch:60}],[],["held:a"]);
const crossedTie = Buffer.from(stageNotationTransposition(sustained.copyBytes(),-1,-2).copyBytes());
const tieView = inspect(crossedTie);
const tieRest = tieView.events.find(e=>e.measureId==="bar:1" && e.voiceId==="lower-voice");
const tieScan = JSON.parse(run(crossedTie,splitScan(tieRest.eventId)));
assert.deepEqual(tieScan.measure.linkedNotes,[{
  eventId:"event:held:a:1",noteId:"held:a",voiceId:"voice",homeStaffId:"staff",staffId:"bass",
  tieFromEventId:"event:held:a:0",tieToEventId:"event:held:a:2"
}]);
const tieChoice = tieScan.candidates.find(c=>c.splitTick===2880);
const tieCut = Buffer.from(stageNotationRests(crossedTie,[["lower",1,0,960],["lower",1,960,960]]).copyBytes());
assert.equal(tieChoice.candidateSha256,hash(tieCut));
const tieJoin = JSON.parse(run(tieCut,scan(tieChoice.added[0].id)));
assert.deepEqual(tieJoin.measure,tieScan.measure);
assert.equal(tieJoin.candidates[0].candidateSha256,hash(crossedTie));
console.log("PASS transposed cross-staff tie, middle segment, split and exact rejoin");

// Selecting one middle segment moves that member's entire tie chain only.
const chordNotes = ["a","b","c"].map((suffix,i)=>({
  id:"held:"+suffix,startTick:1440,endTickExclusive:4320,pitch:60+4*i
}));
const chordScore = crossed => Buffer.from(stageNotationTransposition(
  stagePianoScore(3,chordNotes,[],crossed).copyBytes(),-1,-2).copyBytes());
const spread = chordScore(["held:a","held:b"]);
const spreadScan = JSON.parse(run(spread,splitScan(tieRest.eventId)));
const [group] = spreadScan.measure.chordGroups;
assert.equal(group.sourceTick,1920);
assert.equal(group.mixedStaves,true);
assert.deepEqual(group.members.map(m=>[m.noteId,m.staffId]),[
  ["held:a","bass"],["held:b","bass"],["held:c","staff"]
]);
const homeArgs = ["home","--event-id",group.members[1].eventId,"--sha256",hash(spread)];
const moved = run(spread,homeArgs);
assert.deepEqual(moved,chordScore(["held:a"]));
run(moved,homeArgs,"STALE_SOURCE");
const spreadCut = Buffer.from(stageNotationRests(spread,[["lower",1,0,960],["lower",1,960,960]]).copyBytes());
const spreadChoice = spreadScan.candidates.find(c=>c.splitTick===2880);
assert.equal(spreadChoice.candidateSha256,hash(spreadCut));
const spreadJoin = JSON.parse(run(spreadCut,scan(spreadChoice.added[0].id)));
assert.deepEqual(spreadJoin.measure.chordGroups,[group]);
assert.equal(spreadJoin.candidates[0].candidateSha256,hash(spread));
console.log("PASS mixed-staff chord, single tied member selection, stale edit and rest round-trip");

const tieEditArgs = (score,action,id) => [action,id,"--at-tick","2400","--sha256",hash(score)];
const firstArgs = tieEditArgs(spread,"split-note","held:a");
const firstCut = run(spread,firstArgs);
assert.deepEqual(firstCut,Buffer.from(stageNotationSplits(spread,[["held:a",960]]).copyBytes()));
run(firstCut,firstArgs,"STALE_SOURCE");
run(firstCut,tieEditArgs(firstCut,"join-note","held:b"),"NO_MANUAL_SPLIT");
const sharedCut = run(firstCut,tieEditArgs(firstCut,"split-note","held:b"));
assert.deepEqual(inspect(sharedCut).manualSplits,["held:a","held:b"].map(noteId=>({noteId,sourceTick:2400})));
const releaseArgs = tieEditArgs(sharedCut,"join-note","held:a");
const releasePreview = JSON.parse(run(sharedCut,[...releaseArgs,"--preview"]));
assert.equal(releasePreview.tieAfter,true);
const remainingCut = run(sharedCut,releaseArgs);
assert.equal(hash(remainingCut),releasePreview.candidateSha256);
assert.deepEqual(remainingCut,Buffer.from(stageNotationSplits(spread,[["held:b",960]]).copyBytes()));
assert.deepEqual(run(remainingCut,tieEditArgs(remainingCut,"join-note","held:b")),spread);
console.log("PASS shared manual chord split, individual release, preview and exact restoration");

const inspectTieArgs = ["inspect-ties","--event-id","event:held:a:1"];
const beforeTie = JSON.parse(run(spread,inspectTieArgs));
assert.equal(beforeTie.noteId,"held:a");
assert.equal(beforeTie.excluded.find(c=>c.sourceTick===1920).reason,"BARLINE");
assert.equal(beforeTie.candidates.find(c=>c.sourceTick===2400).candidateSha256,hash(firstCut));
const sharedView = JSON.parse(run(sharedCut,inspectTieArgs));
const sharedAction = sharedView.candidates.find(c=>c.sourceTick===2400);
assert.deepEqual(sharedAction.manualNoteIds,["held:a","held:b"]);
assert.equal(sharedAction.action,"join-note");
assert.equal(sharedAction.tieAfter,true);
assert.equal(sharedAction.candidateSha256,hash(remainingCut));
run(spread,["inspect-ties","--event-id",tieRest.eventId],"NOT_PRINCIPAL_NOTE");
console.log("PASS tie inspection, barline exclusion, shared ownership and candidate hashes");

const gracePiano = stagePianoScore(1,[
  {id:"held:a",startTick:0,endTickExclusive:360,pitch:60},note("tail",360,62)
],[],["held:a"],undefined,true).copyBytes();
const ornate = stageNotationGraceNotes(gracePiano,[
  ["pre","held:a","before",59,"16th",true],["post","held:a","after",61,"eighth",false]
]).copyBytes();
const breakAtEnd = ["event:tail:0"];
const decorated = Buffer.from(stageNotationBeams(ornate,breakAtEnd).copyBytes());
const ornateArgs = ["split-note","held:a","--at-tick","120","--sha256",hash(decorated)];
const ornateCut = run(decorated,ornateArgs);
const expectedOrnate = stageNotationBeams(stageNotationSplits(decorated,[["held:a",120]]).copyBytes(),breakAtEnd);
assert.deepEqual(ornateCut,Buffer.from(expectedOrnate.copyBytes()));
const graceAnchors = JSON.parse(ornateCut).notation.events.filter(e=>e.grace).map(e=>e.grace.anchorEventId);
assert.deepEqual(graceAnchors,["event:held:a:0","event:held:a:2"]);
const undoOrnate = data => ["join-note","held:a","--at-tick","120","--sha256",hash(data)];
assert.deepEqual(run(ornateCut,undoOrnate(ornateCut)),decorated);
const protectedCut = Buffer.from(stageNotationBeams(ornateCut,["event:held:a:1",...breakAtEnd]).copyBytes());
run(protectedCut,undoOrnate(protectedCut),"BEAM_BREAK_CONFLICT");
console.log("PASS manual beam position, before/after grace anchors, exact rejoin and conflict");

// Compare the direct SDK result with the reference repair on the same input.
// Published 1.1.27 needs the repair. Development builds must preserve the breaks directly.
const directCut = Buffer.from(stageNotationSplits(decorated,[["held:a",120]]).copyBytes());
const directPython = spawnSync(python,["-ISB","-c",
  "import sys;sys.path.insert(0,sys.argv[1]);from ostf_sdk.core import stage_notation_splits as split;"+
  "sys.stdout.buffer.write(split(sys.stdin.buffer.read(),[('held:a',120)]).copy_bytes())",resolve(site)],
  {input:decorated});
assert.equal(directPython.status,0,directPython.stderr.toString());
assert.deepEqual(directCut,directPython.stdout);
const directBreaks = inspect(directCut).events.filter(e=>e.action==="join").map(e=>e.sourceTick);
if (process.argv.includes("--expect-legacy-beams")) {
  assert.deepEqual(directBreaks,[120,240,360]);
} else {
  assert.deepEqual(directBreaks,[360]);
  assert.deepEqual(directCut,ornateCut);
}
console.log("PASS direct SDK split, identical bytes, primary break ticks",directBreaks);
