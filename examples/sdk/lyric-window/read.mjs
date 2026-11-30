import { readFileSync } from "node:fs";
import { readCoreLyricWindow } from "ostf-sdk-development";

const score = readFileSync(new URL("./chorus.ostf", import.meta.url));
const result = readCoreLyricWindow(score, "lead", 4800, 6720, 65536, 2000);
console.log(result.notes.map(note => note.id));
for (const group of result.alignments) {
  console.log(group.unitIds.map(id => result.unitText[id]), group.noteIds);
}
