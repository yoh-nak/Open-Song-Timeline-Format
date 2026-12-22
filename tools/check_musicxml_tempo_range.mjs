// Additional development checks, kept separate from the published 1.1.27 replay.
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { readFile } from "node:fs/promises";
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";

const [npm, python, site] = process.argv.slice(2);
const { previewMusicXmlInitialTempo, MusicXmlTempoError } =
  await import(pathToFileURL(resolve(npm, "dist/index.js")).href);
const fixtures = new URL("../examples/sdk/musicxml-playback/", import.meta.url);
const xml = await readFile(new URL("two-endings.musicxml", fixtures), "utf8");
const core = JSON.parse(await readFile(new URL("tempo-placement.ostf", fixtures), "utf8"));
core.notation.marks = [];
const cases = [];
function add(bpm, later, expected) {
  core.timeline.tempoChanges = [{ at: 480, bpm: later }];
  cases.push([xml.replace('tempo="135"', 'tempo="' + bpm + '"'), JSON.stringify(core), expected]);
}
add("1000", 1000, "1000");
add("1001", 120, "tempo-out-of-range");
add("1000.00000000000000001", 120, "tempo-out-of-range");
for (const bpm of [undefined, null, true, "120", -1, 0, 1001]) add("135", bpm, "invalid-tempo-map");

const replay = `
import json, sys
sys.path.insert(0, sys.argv[1])
from ostf_sdk.conversion import MusicXmlTempoError, preview_musicxml_initial_tempo
results = []
for xml, score, _ in json.loads(sys.stdin.buffer.read()):
    try:
        preview = preview_musicxml_initial_tempo(xml.encode(), score.encode(),
            measure_id="opening-measure", mark_id="new")
        results.append(preview["playback"]["bpmDecimal"])
    except MusicXmlTempoError as error:
        results.append(error.code)
print(json.dumps(results))
`;
const outcomes = JSON.parse(execFileSync(python, ["-I", "-c", replay, resolve(site)],
  { input: JSON.stringify(cases), encoding: "utf8" }));
assert.deepEqual(outcomes, cases.map(row => row[2]));
for (const [source, score, expected] of cases) {
  let outcome;
  try {
    const preview = await previewMusicXmlInitialTempo(Buffer.from(source), Buffer.from(score),
      { measureId: "opening-measure", markId: "new" });
    outcome = preview.playback.bpmDecimal;
  } catch (error) {
    assert.ok(error instanceof MusicXmlTempoError);
    outcome = error.code;
  }
  assert.equal(outcome, expected);
}
console.log("PASS MusicXML playback tempo range in TypeScript and Python (" + cases.length + " cases)");
