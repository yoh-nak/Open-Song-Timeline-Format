import { readFile } from "node:fs/promises";
import { readCoreVisitNoteWindow } from "ostf-sdk-development";

const score = await readFile(process.argv[2] ?? new URL("./repeat.ostf", import.meta.url));
for (const gate of readCoreVisitNoteWindow(score, "repeat", 0, 1200, 65536, 2000)) {
  console.log(gate.visitId, gate.note.id, gate.note.startTick, gate.performanceStartTick, gate.performanceEndTick);
}
