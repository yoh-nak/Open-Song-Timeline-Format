// SPDX-License-Identifier: MIT
import { readFile } from "node:fs/promises";
import { generatePhrase, materializePhraseCandidate } from "ostf-sdk-development";

const maxBytes = 65536;
let core = await readFile(process.argv[2] ?? new URL("./phrase-two-bars.ostf", import.meta.url));
const score = JSON.parse(core);
const [meter] = score.timeline.meterChanges;
if (score.timeline.meterChanges.length !== 1 || meter.at !== 0 ||
    !["3/4", "4/4", "6/8"].includes(`${meter.numerator}/${meter.denominator}`)) {
  throw new Error("The two-bar example expects fixed 3/4, 4/4 or 6/8 from Source Tick zero.");
}
const ticksPerBar = score.ppq * 4 * meter.numerator / meter.denominator;
for (const [bar, startTick, leadRoot] of [[1, 0, 60], [2, ticksPerBar, 65]]) {
  const request = {
    id: `bar-${bar}`,
    melody: {id: `lead-${bar}`, trackId: "lead", clipId: `lead-${bar}`, startTick, rootPitch: leadRoot},
    bass: {id: `bass-${bar}`, trackId: "bass", clipId: `bass-${bar}`, startTick, rootPitch: leadRoot - 24},
    rhythm: {id: `drums-${bar}`, trackId: "drums", clipId: `drums-${bar}`, startTick,
      kitId: "band-kit", kickSlotId: "bd", snareSlotId: "sd", hatSlotId: "hh"},
  };
  const candidate = await generatePhrase(core, request, maxBytes);
  const reviewed = await materializePhraseCandidate(core, request, candidate, maxBytes);
  core = reviewed.output.copyBytes();
}
process.stdout.write(core);
