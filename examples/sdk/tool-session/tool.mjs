// SPDX-License-Identifier: MIT
// Separate process. No project write access or host implementation imports.
import {readFileSync} from "node:fs";
const {parseDraftToolProposalRequest} = process.env.OSTF_MIDI_INSTALLED === "1"
  ? await import("ostf-sdk-development/tools")
  : await import("../../../sdk/typescript/dist/tools-entry.js");

const target = "track-tick-range";
const operations = [
  {operation:"example.org/audition-midi-v1", target,
   requiredHostFeatures:["audition-start","audition-stop","track-instrument-output"]},
  {operation:"example.org/add-adopt-midi-take-v1", target,
   requiredHostFeatures:["midi-take-add","comp-select","edit-transaction","undo"]},
];
if (process.argv[2] === "describe") {
  console.log(JSON.stringify({revisions:[1], operations}));
} else {
  const q = parseDraftToolProposalRequest(readFileSync(0));
  const index = operations.findIndex(o => o.operation === q.operation && o.target === q.target);
  if (index < 0 || q.revision !== 1) throw Error("unsupported request");
  const context = q.input;
  const length = context.endTick - context.startTick;
  if (!Number.isSafeInteger(length) || length < 2) throw Error("need two ticks");
  const half = Math.floor(length / 2);
  const notes = [{start:0, duration:half, pitch:64, velocity:90},
                 {start:half, duration:length-half, pitch:71, velocity:84}];
  const result = {operation:q.operation, context, notes};
  if (index === 1) result.id = "idea-" + context.revision;
  console.log(JSON.stringify(result));
}
