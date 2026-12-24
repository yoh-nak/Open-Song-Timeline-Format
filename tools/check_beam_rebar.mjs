// node tools/check_beam_rebar.mjs sdk/typescript PYTHON sdk/python/src
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { createHash } from "node:crypto";
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";

const [root,python,site] = process.argv.slice(2);
const sdk = await import(pathToFileURL(resolve(root,"dist/core-entry.js")).href);
const hash = data => createHash("sha256").update(data).digest("hex");
const cases = [], results = [];
for (const piano of [false,true]) for (const id of ["up","low"])
for (const [ticks,breakTick] of [
  [[480],0], [[120,240,360,480],360], [[480,600,720,840,960],600],
  [[480,600,720,840,960],840], [[480,600,720,840,960],720]
]) {
  // Both voices share a rhythm. Only one has a break. Across the pickup
  // change tick 600 moves to a different bar and tick 840 changes segment ID.
  const notes = ["up","low"].map((name,i) => [{id:name,startTick:0,endTickExclusive:1440,pitch:66-i*12}]);
  const [a,b] = notes;
  const stage = (pickup,src) => (piano
    ? sdk.stagePianoScore(2,a,b,[id],src,false,undefined,undefined,pickup)
    : sdk.stageNotationMelody(2,a,src,true,b,false,undefined,undefined,pickup)).copyBytes();
  const splits = ["up","low"].flatMap(name => ticks.map(t => [name,t]));
  const split = data => sdk.stageNotationSplits(data,splits).copyBytes();
  const cut = (data, pickup) => {
    if (!breakTick) return data;
    const event = JSON.parse(Buffer.from(data)).notation.events.find(e =>
      e.id.startsWith("event:"+id+":") &&
      (e.measureId==="bar:0" ? 0 : pickup) + e.offsetQuarter.numerator*480/e.offsetQuarter.denominator === breakTick);
    assert.ok(event);
    return sdk.stageNotationBeams(data,[event.id]).copyBytes();
  };
  const base = stage(480);
  const source = cut(split(base),480);
  const original = hash(source);
  cases.push({piano,id,splits,breakTick});
  if (breakTick===720) {
    assert.throws(()=>stage(720,source),e=>e.diagnostic.code==="SDK.INVALID_ARGUMENT" && e.pointer==="/notation/spans" &&
      e.message === "Cannot retain primary beam break in "+(id==="up" ? "voice" : "lower-voice")+" at Source Tick 720.");
    results.push(null);
  } else {
    const changed = stage(720,source);
    const otherOrder = cut(split(stage(720,base)),720);
    assert.deepEqual(changed,otherOrder);
    assert.deepEqual(stage(480,changed),source);
    const doc = JSON.parse(Buffer.from(changed));
    const gates = score => score.tracks.map(track => track.clips[0].notes);
    assert.deepEqual(gates(doc),gates(JSON.parse(Buffer.from(base))));
    if (!breakTick) {
      const primary = doc.notation.spans.filter(s=>s.kind==="beam" && s.beamLevel===1);
      assert.deepEqual(primary.map(s=>s.eventIds),["up","low"].map(n=>["event:"+n+":1","event:"+n+":2"]));
    }
    results.push([original,hash(changed)]);
  }
  assert.equal(hash(source),original);
}

const replay = `
import json, sys
from hashlib import sha256
sys.path.insert(0, sys.argv[1])
from ostf_sdk.core import (CoreNotePlacement, SdkError, stage_notation_melody, stage_piano_score,
                           stage_notation_splits, stage_notation_beams)
def check(c):
    a, b = [CoreNotePlacement("up", 0, 1440, 66)], [CoreNotePlacement("low", 0, 1440, 54)]
    def stage(pickup, source=None):
        if c["piano"]:
            return stage_piano_score(2, a, b, [c["id"]], source, pickup_ticks=pickup).copy_bytes()
        return stage_notation_melody(2, a, source, allow_chords=True, lower_voice=b, pickup_ticks=pickup).copy_bytes()
    def split(data, pickup):
        data = stage_notation_splits(data, c["splits"]).copy_bytes()
        if not c["breakTick"]:
            return data
        for e in json.loads(data)["notation"]["events"]:
            q = e["offsetQuarter"]
            tick = (0 if e["measureId"] == "bar:0" else pickup) + q["numerator"] * 480 // q["denominator"]
            if tick == c["breakTick"] and e["id"].startswith("event:" + c["id"] + ":"):
                return stage_notation_beams(data, [e["id"]]).copy_bytes()
        raise AssertionError("missing break event")
    base = stage(480)
    source = split(base, 480)
    try:
        changed = stage(720, source)
    except SdkError as e:
        assert c["breakTick"] == 720 and e.pointer == "/notation/spans" and e.diagnostic.code == "SDK.INVALID_ARGUMENT"
        voice = "voice" if c["id"] == "up" else "lower-voice"
        assert str(e) == f"Cannot retain primary beam break in {voice} at Source Tick 720."
        return None
    assert c["breakTick"] != 720 and changed == split(stage(720, base), 720)
    assert stage(480, changed) == source
    return [sha256(data).hexdigest() for data in (source, changed)]
print(json.dumps([check(c) for c in json.load(sys.stdin)]))
`;
const output = execFileSync(python,["-ISB","-c",replay,resolve(site)],
  {input:JSON.stringify(cases),encoding:"utf8"});
assert.deepEqual(JSON.parse(output),results);
console.log("PASS",results.filter(Boolean).length,"order-independent edits and reversals,",results.filter(x=>!x).length,"break conflicts");
