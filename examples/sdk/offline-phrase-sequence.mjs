// SPDX-License-Identifier: MIT
import { readFile } from "node:fs/promises";
import { generatePhrase, materializePhraseCandidate } from "ostf-sdk-development";

const maxBytes = 65536;
let core = await readFile(process.argv[2] ?? new URL("./phrase-two-bars.ostf", import.meta.url));
for (const [bar, startTick, leadRoot] of [[1, 0, 60], [2, 1920, 65]]) {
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
