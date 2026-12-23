// Exercise the Python consumer, then independently reconstruct every candidate in TypeScript.
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { createHash } from "node:crypto";
import { readFileSync } from "node:fs";
import { resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const [npm, python, site] = process.argv.slice(2);
const { stagePianoScore, stageNotationBeams, stageNotationSpelling, stageNotationGraceNotes, openProject, packageScore } =
  await import(pathToFileURL(resolve(npm, "dist/core-entry.js")).href);
const folder = new URL("../examples/sdk/notation-melody/", import.meta.url);
const script = fileURLToPath(new URL("move_staff.py", folder));
const hash = data => createHash("sha256").update(data).digest("hex");
function run(input, target, ids, error, revision = hash(input)) {
  const cmd = "import sys,runpy;sys.path.insert(0,sys.argv.pop(1));sys.argv.pop(0);runpy.run_path(sys.argv[0],run_name='__main__')";
  const result = spawnSync(python, ["-ISB","-c",cmd,resolve(site),script,target,...ids,"--sha256",revision],
    {input, maxBuffer: 2**21});
  assert.equal(result.status, error ? 2 : 0, result.stderr.toString());
  if (error) {
    assert.equal(result.stdout.length,0);
    assert.equal(JSON.parse(result.stderr).error,error);
  } else return result.stdout;
}
const original = readFileSync(new URL("piano.ostf", folder));
const base = JSON.parse(original);
const hands = base.tracks.map(t => t.clips[0].notes.map(n =>
  ({id:n.id, startTick:n.start, endTickExclusive:n.start+n.duration, pitch:n.pitch})));
function check(bytes, crossed) {
  const score = JSON.parse(bytes);
  assert.deepEqual(score.tracks,base.tracks);
  assert.deepEqual(score.timeline,base.timeline);
  for (const k of ["measures","voices","spans"]) assert.deepEqual(score.notation[k],base.notation[k]);
  for (const [i,hand] of hands.entries()) for (const n of hand) {
    const events = score.notation.events.filter(e=>e.id.slice(0,e.id.lastIndexOf(":"))==="event:"+n.id);
    assert.ok(events.length);
    for (const e of events) {
      assert.equal(e.voiceId,i ? "lower-voice" : "voice");
      assert.equal(e.staffId,Boolean(i)!==crossed.includes(n.id) ? "bass" : "staff");
    }
  }
  assert.deepEqual(Buffer.from(stagePianoScore(2,...hands,crossed,bytes).copyBytes()),bytes);
}
check(original,["inner:c"]);
const moved = run(original,"lower",["r7"]);
check(moved,["inner:c","r7"]);
assert.deepEqual(run(moved,"lower",["r7"]),moved);
const both = run(moved,"upper",["bass-g","r7"]);
check(both,["inner:c","bass-g"]);
const home = run(both,"home",["inner:c","bass-g"]);
check(home,[]);
assert.deepEqual(run(home,"upper",["inner:c"]),original);
const limits = {maxArchiveBytes:200000,maxExpandedBytes:200000,maxMembers:3};
const archive = (await packageScore(moved,limits,"staff-study","Staff study")).original.copyBytes();
assert.deepEqual(Buffer.from((await openProject(archive,limits)).score.original.copyBytes()),moved);
run(moved,"home",["r7"],"STALE_SOURCE",hash(original));
run(original,"upper",["r1","missing"],"UNKNOWN_NOTE");
run(original,"lower",["r7","r7"],"INVALID_SELECTION");
run(Buffer.from(JSON.stringify({...base,extra:true})),"lower",["r7"],"UNSUPPORTED_SOURCE");
run(Buffer.from("{}"),"upper",["r1"],"UNSUPPORTED_SOURCE");
// Moving the first C# leaves the second C# needing its own sharp upstairs.
// The next C natural on the destination staff must cancel the moved sharp.
const note = (id,startTick,pitch) => ({id,startTick,endTickExclusive:startTick+480,pitch});
const upper = [note("first",0,61),note("second",480,61)];
const lower = [note("cancel",480,60)];
const plain = stagePianoScore(1,upper,lower,[]).copyBytes();
const plainMoved = run(plain,"lower",["first"]);
const pitches = data => JSON.parse(Buffer.from(data)).notation.events
  .filter(e=>e.kind==="note").map(e=>[e.id,e.writtenPitch]);
assert.deepEqual(pitches(plainMoved),pitches(plain));
assert.deepEqual(signs(plainMoved),signs(plain));
const initial = Buffer.from(stageNotationSpelling(plain,[[0,0]],[]).copyBytes());
const changed = run(initial,"lower",["first"]);
function signs(bytes) {
  return Object.fromEntries(JSON.parse(Buffer.from(bytes)).notation.events.filter(e=>e.kind==="note")
    .map(e=>[e.id,e.accidental?.code ?? null]));
}
assert.deepEqual(signs(initial),{"event:first:0":"sharp","event:second:0":null,"event:cancel:0":null});
assert.deepEqual(signs(changed),{"event:first:0":"sharp","event:second:0":"sharp","event:cancel:0":"natural"});
assert.deepEqual(JSON.parse(changed).tracks,JSON.parse(initial).tracks);
assert.deepEqual(Buffer.from(stagePianoScore(1,upper,lower,["first"],changed).copyBytes()),changed);
assert.deepEqual(run(changed,"home",["first"]),initial);
// A tied chord member already shown on the opposite staff. Keep the other
// chord member and its own grace in place. Select by either end of the tie.
const graces = [
  ["lead:1","inner:c","before",58,"16th",true],
  ["lead:2","inner:c","before",59,"16th",true],
  ["tail","inner:c","after",61,"32nd",false],
  ["other","bass-g","before",42,"eighth",true]
];
const decorated = Buffer.from(stageNotationGraceNotes(original,graces).copyBytes());
const events = data => JSON.parse(data).notation.events;
const tail = events(decorated).find(e=>e.id==="grace:tail");
assert.notEqual(tail.grace.anchorEventId,"event:inner:c:0");
const restored = run(decorated,"home",["--event-id","grace:tail"]);
check(restored,[]);
const expected = Buffer.from(stageNotationGraceNotes(home,graces).copyBytes());
assert.deepEqual(restored,expected);
assert.deepEqual(run(decorated,"lower",["--event-id",tail.grace.anchorEventId]),expected);
assert.deepEqual(run(decorated,"lower",["inner:c","--event-id","grace:lead:1",
  "--event-id","grace:lead:2"]),expected);
assert.deepEqual(run(restored,"upper",["--event-id","grace:lead:2"]),decorated);
const afterEvents = new Map(events(restored).map(e=>[e.id,e]));
for (const e of events(decorated).filter(e=>e.grace)) {
  const after = afterEvents.get(e.id);
  assert.deepEqual(after.grace,e.grace);
  assert.equal(after.staffId,afterEvents.get(e.grace.anchorEventId).staffId);
  assert.equal(after.voiceId,e.voiceId);
  assert.equal(after.durationQuarter.numerator,0);
  if (e.id==="grace:other") assert.deepEqual(after,e);
}
const rest = events(initial).find(e=>e.kind==="rest");
run(initial,"upper",["cancel","--event-id",rest.id],"NOT_NOTE");
run(decorated,"upper",["--event-id","event:inner:c:999"],"UNKNOWN_EVENT");
run(decorated,"upper",["--event-id","grace:tail","--event-id","grace:tail"],"INVALID_SELECTION");
run(decorated,"home",["--event-id","grace:tail"],"STALE_SOURCE",hash(original));
// Four sixteenths per beat. Keep an independent split in beat two and
// two adjacent cuts in the bass, including a pair of isolated sixteenths.
const sixteenths = (prefix,pitch) => Array.from({length:8},(_,i) =>
  ({id:prefix+i,startTick:i*120,endTickExclusive:(i+1)*120,pitch:pitch+i}));
const rightRun = sixteenths("r:",60);
rightRun.push({...rightRun[2],id:"chord:upper",pitch:76});
const leftRun = sixteenths("l:",40);
const otherCuts = ["event:r:6:0","event:l:1:0","event:l:2:0"];
function beamed(cross, cuts) {
  const piano = stagePianoScore(1,rightRun,leftRun,cross,undefined,true).copyBytes();
  return Buffer.from(stageNotationBeams(piano,cuts).copyBytes());
}
const separate = beamed([],otherCuts);
const crossed = run(separate,"lower",["r:1","r:2"]);
assert.deepEqual(crossed,beamed(["r:1","r:2"],otherCuts));
const chordCut = ["--event-id","event:chord:upper:0"];
const split = run(crossed,"split",chordCut);
assert.deepEqual(split,beamed(["r:1","r:2"],[...otherCuts,"event:r:2:0"]));
const primary = bytes => JSON.parse(bytes).notation.spans.filter(s=>s.beamLevel===1).map(s=>s.eventIds);
assert.deepEqual(primary(split).slice(0,2),[
  ["event:r:0:0","event:r:1:0"],["event:r:2:0","event:chord:upper:0","event:r:3:0"]]);
assert.deepEqual(JSON.parse(split).tracks,JSON.parse(separate).tracks);
assert.deepEqual(events(split),events(crossed));
assert.deepEqual(run(split,"join",["--event-id","event:r:2:0"]),crossed);
assert.deepEqual(run(split,"home",["r:1","r:2"]),beamed([],[...otherCuts,"event:r:2:0"]));
assert.deepEqual(run(split,"join",["--event-id","event:l:1:0"]),
  beamed(["r:1","r:2"],["event:r:2:0","event:r:6:0","event:l:2:0"]));
run(split,"split",chordCut,"ALREADY_SPLIT");
run(crossed,"join",chordCut,"ALREADY_JOINED");
run(split,"join",["--event-id","event:r:4:0"],"NOT_BEAM_BOUNDARY");
run(split,"join",chordCut,"STALE_SOURCE",hash(crossed));
run(split,"join",["r:2"],"INVALID_SELECTION");
run(split,"join",["--event-id","missing"],"UNKNOWN_EVENT");
const beamArchive = (await packageScore(split,limits,"beam-study","Cross-staff beams")).original.copyBytes();
assert.deepEqual(Buffer.from((await openProject(beamArchive,limits)).score.original.copyBytes()),split);
// One 6/8 beat: eighth, sixteenth, sixteenth, eighth. Splitting the
// middle pair creates two facing-away hooks on different staves.
const mixed = [0,240,360,480].map((startTick,i,a) => ({
  id:"mix:"+i, startTick, endTickExclusive:a[i+1] ?? 720, pitch:60+i
}));
const otherHand = mixed.map(n=>({...n,id:"other:"+n.id,pitch:n.pitch-12}));
const mixedPiano = stagePianoScore(1,mixed,otherHand,["mix:2","mix:3"],
  undefined,true,[],[[0,6,8]]).copyBytes();
const grouped = Buffer.from(stageNotationBeams(mixedPiano).copyBytes());
const ids = mixed.map(n=>"event:"+n.id+":0");
const args = ["--event-id",ids[2]];
const preview = JSON.parse(run(grouped,"split",[...args,"--preview"]));
const applied = run(grouped,"split",args);
assert.deepEqual(applied,Buffer.from(stageNotationBeams(mixedPiano,[ids[2]]).copyBytes()));
const beam = (level,eventIds,hook=null) => ({level,eventIds,hook});
assert.deepEqual(preview,{
  action:"split",eventId:ids[2],sourceSha256:hash(grouped),candidateSha256:hash(applied),
  removed:[beam(1,ids),beam(2,ids.slice(1,3))],
  added:[beam(1,ids.slice(0,2)),beam(2,[ids[1]],"backward"),
         beam(1,ids.slice(2)),beam(2,[ids[2]],"forward")]
});
assert.deepEqual(events(applied),events(grouped));
assert.deepEqual(JSON.parse(applied).tracks,JSON.parse(grouped).tracks);
const inverse = JSON.parse(run(applied,"join",[...args,"--preview"]));
assert.deepEqual(inverse.added,preview.removed);
assert.deepEqual(inverse.removed,preview.added);
assert.equal(inverse.candidateSha256,hash(grouped));
assert.deepEqual(run(applied,"join",args),grouped);
run(applied,"join",[...args,"--preview"],"STALE_SOURCE",hash(grouped));
run(grouped,"upper",["mix:1","--preview"],"INVALID_SELECTION");
run(grouped,"split",["--event-id",ids[0],"--preview"],"NOT_BEAM_BOUNDARY");
console.log("PASS piano staff selection: mixed beam preview, local beam split/join, grace anchors, written segments, accidentals, both directions, retained crossings, tied chord, exact return, OSTFP and 18 rejections");
