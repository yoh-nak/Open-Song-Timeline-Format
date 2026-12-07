import { readFile, writeFile } from "node:fs/promises";
import { bindOstfpProductionWave, inspectEditionOstfp } from "../../../sdk/typescript/dist/index.js";

const [input, output, resourceId, assetId, memberPath, waveFile, reviewFile] = process.argv.slice(2);
const limits = { maxArchiveBytes: 1_000_000, maxMembers: 16, maxExpandedBytes: 1_000_000 };
const source = await readFile(input);
const expected = await (await inspectEditionOstfp(source, limits)).original.identify();
const review = reviewFile === undefined ? undefined : JSON.parse(await readFile(reviewFile, "utf8"));
const candidate = await bindOstfpProductionWave(source, expected, limits, resourceId, assetId, memberPath, await readFile(waveFile), review);
await writeFile(output, candidate.copyBytes(), { flag: "wx" });
