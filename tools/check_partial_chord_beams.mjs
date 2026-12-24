// node tools/check_partial_chord_beams.mjs sdk/typescript PYTHON sdk/python/src
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { createHash } from "node:crypto";
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";

const [root, python, site] = process.argv.slice(2);
const sdk = await import(pathToFileURL(resolve(root, "dist/core-entry.js")).href);
const hash = bytes => createHash("sha256").update(bytes).digest("hex");
const matrix = [];
const results = [];
for (const piano of [false, true]) for (const lower of [false, true])
for (const pickup of [0, 480]) for (const short of [60, 64]) for (const cut of [false, true]) {
  const bar = pickup || 1920;
  const row = (id, end, pitch) => [id, bar - 480, bar + end, pitch];
  const partial = [row("early", 0, short), row("held", 240, 124 - short), ["tail", bar + 240, bar + 480, 67]];
  const extended = [row("early", 240, short), ...partial.slice(1)];
  const other = [row("other", 240, 124 - short), ["next", bar + 240, bar + 480, 62]];
  const breaks = cut ? ["event:tail:0"] : [];
  const splits = [["early", 240], ["held", 240], ["held", 600]];
  matrix.push({piano, lower, pickup, partial, extended, other, breaks, splits});

  function stage(rows, source) {
    const [a, b] = (lower ? [other, rows] : [rows, other]).map(voice =>
      voice.map(([id, startTick, endTickExclusive, pitch]) => ({id, startTick, endTickExclusive, pitch})));
    return (piano ? sdk.stagePianoScore(2, a, b, [], source, false, undefined, undefined, pickup)
      : sdk.stageNotationMelody(2, a, source, true, b, false, undefined, undefined, pickup)).copyBytes();
  }
  const beam = data => sdk.stageNotationBeams(data, breaks).copyBytes();
  const split = (data, requests) => sdk.stageNotationSplits(data, requests).copyBytes();
  const base = beam(stage(partial));
  const changed = stage(extended, base);
  // Compare with an independently built score carrying just the requested break.
  assert.deepEqual(changed, beam(stage(extended)));
  assert.deepEqual(stage(partial, changed), base);
  const shared = split(base, splits);
  const single = split(shared, splits.slice(1));
  assert.deepEqual(split(single, []), base);
  for (const data of [shared, single]) {
    const doc = JSON.parse(Buffer.from(data));
    assert.deepEqual(doc.tracks, JSON.parse(Buffer.from(base)).tracks);
    const primary = doc.notation.spans.filter(s => s.kind === "beam" && s.beamLevel === 1);
    assert.equal(primary.some(s => s.eventIds.includes("event:tail:0")), !cut);
    assert.ok(primary.some(s => s.eventIds.includes("event:next:0")));
    assert.ok(!doc.notation.events.some(e => e.id === "event:early:2"));
  }
  for (const offset of [480, 600])
    assert.throws(() => split(base, [["early", offset]]), e => e.diagnostic.code === "SDK.INVALID_ARGUMENT");
  results.push([base, changed, shared, single].map(hash));
}

const replay = `
import json, sys
from hashlib import sha256
sys.path.insert(0, sys.argv[1])
from ostf_sdk.core import (CoreNotePlacement, SdkError, stage_notation_beams, stage_notation_melody,
                           stage_notation_splits, stage_piano_score)
def check(case):
    def stage(rows, source=None):
        a, b = [[CoreNotePlacement(*r) for r in voice] for voice in (rows, case["other"])]
        if case["lower"]:
            a, b = b, a
        opts = dict(pickup_ticks=case["pickup"], dotted=False)
        if case["piano"]:
            return stage_piano_score(2, a, b, [], source, **opts).copy_bytes()
        return stage_notation_melody(2, a, source, allow_chords=True, lower_voice=b, **opts).copy_bytes()
    base = stage_notation_beams(stage(case["partial"]), case["breaks"]).copy_bytes()
    changed = stage(case["extended"], base)
    assert stage(case["partial"], changed) == base
    shared = stage_notation_splits(base, case["splits"]).copy_bytes()
    single = stage_notation_splits(shared, case["splits"][1:]).copy_bytes()
    assert stage_notation_splits(single, []).copy_bytes() == base
    for offset in (480, 600):
        try:
            stage_notation_splits(base, [("early", offset)])
        except SdkError as error:
            assert error.diagnostic.code == "SDK.INVALID_ARGUMENT"
        else:
            raise AssertionError("split at or after release")
    return [sha256(data).hexdigest() for data in (base, changed, shared, single)]
print(json.dumps([check(case) for case in json.load(sys.stdin)]))
`;
const actual = execFileSync(python, ["-ISB", "-c", replay, resolve(site)],
  {input: JSON.stringify(matrix), encoding: "utf8"});
assert.deepEqual(JSON.parse(actual), results);
console.log("PASS", results.length, "partial chord edits with beam retention, shared splits and exact restoration");
