import { writeFileSync } from "node:fs";
import { bpmFraction, frameFraction } from "../../typescript/dist/package.js";

const output = process.argv[2];
if (!output) throw new Error("Supply the output filename");
const rows = [];
const tempos = [[0, 128], [17, 89.5], [38, 63.25]];
for (const ppq of [96, 480, 960, 960000]) {
  for (const rate of [44100, 48000, 96000, 768000]) {
    for (const [start, end] of [[0, 0], [0, 99], [0, 17], [16, 18], [17, 38], [36, 90], [40, 10007]]) {
      let [n, d] = [0n, 1n];
      for (const [index, [at, bpm]] of tempos.entries()) {
        const from = Math.max(at, start);
        const to = Math.min(tempos[index + 1]?.[0] ?? end, end);
        if (to <= from) continue;
        const [bpmN, bpmD] = bpmFraction(bpm);
        const divisor = BigInt(ppq) * bpmN;
        const frames = 60n * BigInt(rate) * BigInt(to - from) * bpmD;
        [n, d] = frameFraction(n * divisor + frames * d, d * divisor);
      }
      rows.push([ppq, rate, start, end, ...tempos.flat(), n, d].join(" "));
    }
  }
}
writeFileSync(output, rows.join("\n") + "\n");
