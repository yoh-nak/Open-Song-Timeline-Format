import { readFileSync } from "node:fs";
import { readCoreNoteWindow } from "ostf-sdk-development";
const score = readFileSync("examples/sdk/core-note-window/selection.ostf");
for (const n of readCoreNoteWindow(score, 360, 600, 65536, 2000)) {
  console.log(n.trackId, n.clipId, n.id, n.startTick, n.endTick);
}
