import { readFileSync } from "node:fs";
import { readCorePhonemeWindow } from "ostf-sdk-development";

const score = readFileSync(new URL("./phrase.ostf", import.meta.url));
for (const event of readCorePhonemeWindow(score, "voice.lead", "chorus", 3800, 3960, 65536, 2000)) {
  console.log(event.symbol, event.clipOffsetTick, event.startTick, event.endTick, event.unitId);
}
