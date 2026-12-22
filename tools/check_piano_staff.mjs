// Exercise the Python consumer, then independently reconstruct every candidate in TypeScript.
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { createHash } from "node:crypto";
import { readFileSync } from "node:fs";
import { resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const [npm, python, site] = process.argv.slice(2);
const { stagePianoScore, stageNotationSpelling, openProject, packageScore } =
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
console.log("PASS piano staff selection: accidentals, both directions, retained crossings, tied chord, exact return, OSTFP and 5 rejections");
