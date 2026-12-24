// node tools/check_partial_chord_anchors.mjs sdk/typescript PYTHON sdk/python/src
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { createHash } from "node:crypto";
import { resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const [root, python, site] = process.argv.slice(2);
const sdk = await import(pathToFileURL(resolve(root, "dist/core-entry.js")).href);
const examples = fileURLToPath(new URL("../examples/sdk/notation-melody/", import.meta.url));
const cases = [], results = [];
for (const lower of [false, true]) for (const pickup of [0, 480])
for (const pitch of [54, 66]) for (const target of ["grace:g", "event:held:2"]) {
  const bar = pickup || 1920;
  const rows = [["early", bar - 480, bar, 60], ["held", bar - 480, bar + 480, pitch]];
  const hands = lower ? [[], rows] : [rows, []];
  const graces = [["g","held","after",65,"16th",false], ["b","early","before",59,"16th",true]];
  const keep = [["tie","held","bracket",1], ["grace","g","plain"]];
  const signs = [...keep, ["tie","held","parentheses",0,bar-240]];
  cases.push({hands, graces, signs, pickup, lower, target});
  const [a,b] = hands.map(hand => hand.map(([id,startTick,endTickExclusive,pitch]) =>
    ({id,startTick,endTickExclusive,pitch})));
  const stage = (cross, source) => sdk.stagePianoScore(2,a,b,cross,source,false,undefined,undefined,pickup).copyBytes();
  const split = (src, cuts) => sdk.stageNotationSplits(src,cuts).copyBytes();
  const mark = (src, marks) => sdk.stageNotationCourtesyAccidentals(src,marks).copyBytes();
  const base = stage([], undefined);
  const cut = split(base,[["early",240]]);
  const source = mark(sdk.stageNotationGraceNotes(cut,graces).copyBytes(),signs);
  const moved = stage(["held"],source);
  assert.deepEqual(stage([],moved),source);
  assert.throws(() => split(moved,[]), e => e.pointer === "/notation/events" &&
    e.diagnostic.code === "SDK.INVALID_ARGUMENT" &&
    e.message === "Missing courtesy accidental target for held at bar:0, offset " + (bar-240) + " ticks.");
  assert.throws(() => mark(moved,[keep[0],keep[0]]), e => !e.pointer && e.diagnostic.code === "SDK.INVALID_ARGUMENT");
  const shorten = voice => voice.map(n => ({...n,endTickExclusive:bar}));
  assert.throws(() => sdk.stagePianoScore(2,shorten(a),shorten(b),["held"],moved),
    e => e.pointer === "/notation/events" && e.message.endsWith("bar:1, offset 0 ticks."));
  const joined = split(mark(moved,keep),[]);
  const doc = data => JSON.parse(Buffer.from(data));
  for (const [data, index] of [[moved,2],[joined,1]]) {
    assert.deepEqual(doc(data).tracks,doc(base).tracks);
    assert.deepEqual(doc(data).timeline,doc(base).timeline);
    const events = new Map(doc(data).notation.events.map(e => [e.id,e]));
    const anchor = events.get("event:held:" + index);
    assert.equal(anchor.measureId,"bar:1");
    assert.equal(anchor.staffId,lower ? "staff" : "bass");
    assert.ok(anchor.accidental.bracket && anchor.accidental.cautionary);
    const grace = events.get("grace:g");
    assert.equal(grace.staffId,anchor.staffId);
    assert.equal(grace.grace.anchorEventId,anchor.id);
    assert.ok(grace.accidental.cautionary);
    assert.equal(events.get("grace:b").staffId,lower ? "bass" : "staff");
  }
  assert.deepEqual(mark(split(joined,[["early",240]]),signs),moved);
  results.push([source,moved,joined].map(data => createHash("sha256").update(data).digest("hex")));
}

const replay = `
import json, sys
from hashlib import sha256
sys.path[:0] = sys.argv[1:]
from ostf_sdk.core import (CoreNotePlacement, SdkError, stage_piano_score, stage_notation_splits,
                           stage_notation_grace_notes, stage_notation_courtesy_accidentals)
from move_staff import inspect_ties, move_staff, edit_tie, StaffEditError
def digest(data):
    return sha256(data).hexdigest()
def check(c):
    hands = [[CoreNotePlacement(*r) for r in voice] for voice in c["hands"]]
    base = stage_piano_score(2, *hands, [], pickup_ticks=c["pickup"]).copy_bytes()
    cut = stage_notation_splits(base, [("early", 240)]).copy_bytes()
    decorated = stage_notation_grace_notes(cut, c["graces"]).copy_bytes()
    source = stage_notation_courtesy_accidentals(decorated, c["signs"]).copy_bytes()
    moved = move_staff(source, digest(source), [], "upper" if c["lower"] else "lower", event_ids=[c["target"]])
    assert move_staff(moved, digest(moved), ["held"], "home") == source
    tick = (c["pickup"] or 1920) - 240
    try:
        stage_notation_courtesy_accidentals(moved, [c["signs"][0]] * 2)
    except SdkError as e:
        assert e.pointer is None and e.diagnostic.code == "SDK.INVALID_ARGUMENT"
    else:
        raise AssertionError("duplicate target")
    shorter = [[CoreNotePlacement(n.id, n.start_tick, tick + 240, n.pitch) for n in hand] for hand in hands]
    try:
        stage_piano_score(2, *shorter, ["held"], moved)
    except SdkError as e:
        assert e.pointer == "/notation/events" and str(e).endswith("bar:1, offset 0 ticks.")
    else:
        raise AssertionError("unsafe release")
    scan = inspect_ties(moved, "event:early:0")
    assert [e["reason"] for e in scan["excluded"] if e["sourceTick"] == tick] == ["COURTESY_ANCHOR_CONFLICT"]
    try:
        stage_notation_splits(moved, [])
    except SdkError as e:
        assert e.pointer == "/notation/events" and e.diagnostic.code == "SDK.INVALID_ARGUMENT"
        assert str(e) == f"Missing courtesy accidental target for held at bar:0, offset {tick} ticks."
    else:
        raise AssertionError("missing target")
    try:
        edit_tie(moved, digest(moved), "early", tick, "join-note")
    except StaffEditError as e:
        assert str(e) == "COURTESY_ANCHOR_CONFLICT"
    else:
        raise AssertionError("unsafe join")
    safe = stage_notation_courtesy_accidentals(moved, c["signs"][:-1]).copy_bytes()
    joined = edit_tie(safe, digest(safe), "early", tick, "join-note")
    return list(map(digest, [source, moved, joined]))
print(json.dumps([check(c) for c in json.load(sys.stdin)]))
`;
const output = execFileSync(python, ["-ISB","-c",replay,resolve(site),examples],
  {input:JSON.stringify(cases),encoding:"utf8"});
assert.deepEqual(JSON.parse(output),results);
console.log("PASS",cases.length,"partial chord staff moves, grace anchors and courtesy conflicts");
