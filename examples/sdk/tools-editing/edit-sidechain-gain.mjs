import { readFile, writeFile } from "node:fs/promises";
import { sdkModule } from "./reference-sdk.mjs";

const { inspectEditionOstfp, replaceOstfpSidechainGain } = await import(sdkModule("index.js"));

// The saved connection edit is shared by the CLAP and AU reference tests.
const [input, output, connectionId, targetDeviceId, gainDb] = process.argv.slice(2);
const limits = { maxArchiveBytes: 1_000_000, maxMembers: 64, maxExpandedBytes: 1_000_000 };
const source = await readFile(input);
const project = await inspectEditionOstfp(source, limits);
const expected = await project.original.identify();
const candidate = await replaceOstfpSidechainGain(source, expected, limits, connectionId, targetDeviceId, Number(gainDb));
await writeFile(output, candidate.copyBytes(), { flag: "wx" });
