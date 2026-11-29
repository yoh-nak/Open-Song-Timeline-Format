// Run with the published Node.js SDK: node chart.mjs four-bars.ostfl.json
import { readFile } from "node:fs/promises";
import { expandLiteBytes } from "ostf-sdk-development";

const [path] = process.argv.slice(2);
if (!path) throw new Error("Pass the path of an OSTF-Lite chart");
const { core } = expandLiteBytes(await readFile(path), 65536, 128);
for (const chord of core.harmony.chords) {
  console.log(chord.start, chord.label);
}
