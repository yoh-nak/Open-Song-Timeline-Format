import { readFile } from "node:fs/promises";
import { readCoreMidiEventWindow } from "ostf-sdk-development";

const score = await readFile(new URL("./hold-the-d.ostf", import.meta.url));
const messages = readCoreMidiEventWindow(score, "lite.melody", "lite.clip.2", 4800, 6720, score.length, 2000);
for (const event of messages) {
  console.log(event.startTick, event.type, event.value14 ?? event.value);
}
