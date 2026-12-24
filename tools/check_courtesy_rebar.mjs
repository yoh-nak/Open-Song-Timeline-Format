// node tools/check_courtesy_rebar.mjs sdk/typescript PYTHON sdk/python/src
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { createHash } from "node:crypto";
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";

const [root, python, site] = process.argv.slice(2);
const sdk = await import(pathToFileURL(resolve(root, "dist/core-entry.js")).href);
const hash = bytes => createHash("sha256").update(bytes).digest("hex");
const layout = (pickup, meters = [[0,4,4]]) => ({pickup, meters});
const p = layout(480), q = layout(960), r = layout(720), full = layout(0), triple = layout(0,[[0,3,4]]);
const change = layout(0,[[0,4,4],[1,3,4]]);
const cases = [], results = [];
// Positions are authored independently: [zero-based measure, local tick].
for (const [before, after, tick, from, to, manual, reject] of [
  [p,q,480,[1,0],[0,480]], [q,p,480,[0,480],[1,0]],
  [p,r,480,[1,0],[0,480],true], [p,r,480,[1,0],[0,480],false,true],
  [p,full,960,[1,480],[0,960],true], [full,p,960,[0,960],[1,480],true],
  [triple,full,1440,[1,0],[0,1440],true], [full,triple,1920,[1,0],[1,480],true],
  [triple,full,1440,[1,0],[0,1440],false,true], [full,triple,1920,[1,0],[1,480],false,true],
  [change,full,3360,[2,0],[1,1440],true], [full,change,3360,[1,1440],[2,0],true]
]) for (const piano of [false,true]) for (const lower of [false,true]) {
  const end = tick < 1440 ? 1440 : tick < 3360 ? 2400 : 4320;
  const count = tick < 3360 ? 2 : 3;
  cases.push({before,after,tick,from,to,manual:!!manual,reject:!!reject,piano,lower,end,count});
  const note = {id:"id:held",startTick:0,endTickExclusive:end,pitch:66};
  const [a,b] = lower ? [[],[note]] : [[note],[]];
  const stage = ({meters,pickup},source) => (piano
    ? sdk.stagePianoScore(count,a,b,[note.id],source,false,undefined,meters,pickup)
    : sdk.stageNotationMelody(count,a,source,true,b,false,undefined,meters,pickup)).copyBytes();
  function marked(map, position) {
    let data = stage(map);
    if (manual) data = sdk.stageNotationSplits(data,[[note.id,tick]]).copyBytes();
    return sdk.stageNotationCourtesyAccidentals(data,[["tie",note.id,"bracket",...position]]).copyBytes();
  }
  const source = marked(before,from);
  const original = hash(source);
  if (tick === 1920 && manual) {
    const shortened = [{...note,endTickExclusive:1920}];
    const [x,y] = lower ? [[],shortened] : [shortened,[]];
    assert.throws(() => piano ? sdk.stagePianoScore(1,x,y,[note.id],source)
      : sdk.stageNotationMelody(1,x,source,true,y), e => e.pointer === "/notation/events" &&
        e.diagnostic.code === "SDK.INVALID_ARGUMENT" && e.message.includes("Source Tick 1920"));
  }
  if (reject) {
    assert.throws(() => stage(after,source), e => e.diagnostic.code === "SDK.INVALID_ARGUMENT" &&
      e.pointer === "/notation/events" && e.message.endsWith("bar:"+to[0]+", offset "+to[1]+" ticks."));
    results.push(null);
  } else {
    const changed = stage(after,source);
    // Splitting after the meter edit can auto-beam newly created eighths.
    // Compare written events and tie ownership independently of that choice.
    const expected = JSON.parse(Buffer.from(marked(after,to))).notation;
    const actual = JSON.parse(Buffer.from(changed)).notation;
    assert.deepEqual(actual.events,expected.events);
    assert.deepEqual(actual.spans.filter(s=>s.kind==="tie"),expected.spans.filter(s=>s.kind==="tie"));
    assert.equal(hash(stage(before,changed)),original,JSON.stringify(cases.at(-1)));
    const doc = JSON.parse(Buffer.from(changed));
    const signs = doc.notation.events.filter(e=>e.accidental?.cautionary);
    assert.equal(signs.length,1);
    const sign = signs[0];
    assert.equal(sign.measureId,"bar:"+to[0]);
    assert.equal(sign.offsetQuarter.numerator*480/sign.offsetQuarter.denominator,to[1]);
    assert.ok(sign.accidental.bracket);
    assert.deepEqual(doc.tracks[Number(lower)].clips[0].notes,[{id:note.id,start:0,duration:end,pitch:66}]);
    results.push([original,hash(changed)]);
  }
  assert.equal(hash(source),original);
}

const replay = `
import json, sys
from hashlib import sha256
sys.path.insert(0, sys.argv[1])
from ostf_sdk.core import (CoreNotePlacement, SdkError, stage_notation_melody, stage_piano_score,
                           stage_notation_splits, stage_notation_courtesy_accidentals)
def check(c):
    notes = [CoreNotePlacement("id:held", 0, c["end"], 66)]
    a, b = ([], notes) if c["lower"] else (notes, [])
    def stage(layout, source=None):
        opts = dict(meters=layout["meters"], pickup_ticks=layout["pickup"], dotted=False)
        if c["piano"]:
            return stage_piano_score(c["count"], a, b, ["id:held"], source, **opts).copy_bytes()
        return stage_notation_melody(c["count"], a, source, allow_chords=True, lower_voice=b, **opts).copy_bytes()
    data = stage(c["before"])
    if c["manual"]:
        data = stage_notation_splits(data, [("id:held", c["tick"])]).copy_bytes()
    source = stage_notation_courtesy_accidentals(data, [("tie", "id:held", "bracket", *c["from"])]).copy_bytes()
    if c["tick"] == 1920 and c["manual"]:
        shorter = [CoreNotePlacement("id:held", 0, 1920, 66)]
        x, y = ([], shorter) if c["lower"] else (shorter, [])
        try:
            if c["piano"]:
                stage_piano_score(1, x, y, ["id:held"], source)
            else:
                stage_notation_melody(1, x, source, allow_chords=True, lower_voice=y)
        except SdkError as e:
            assert e.pointer == "/notation/events" and e.diagnostic.code == "SDK.INVALID_ARGUMENT"
            assert "Source Tick 1920" in str(e)
        else:
            raise AssertionError("target outside shortened score")
    try:
        changed = stage(c["after"], source)
    except SdkError as e:
        assert c["reject"] and e.diagnostic.code == "SDK.INVALID_ARGUMENT" and e.pointer == "/notation/events"
        bar, offset = c["to"]
        assert str(e).endswith(f"bar:{bar}, offset {offset} ticks.")
        return None
    assert not c["reject"] and stage(c["before"], changed) == source
    return [sha256(data).hexdigest() for data in (source, changed)]
print(json.dumps([check(case) for case in json.load(sys.stdin)]))
`;
const output = execFileSync(python, ["-ISB","-c",replay,resolve(site)],
  {input:JSON.stringify(cases),encoding:"utf8"});
assert.deepEqual(JSON.parse(output),results);
console.log("PASS",results.filter(Boolean).length,"exact courtesy round trips,",results.filter(x=>!x).length,"missing targets rejected");
