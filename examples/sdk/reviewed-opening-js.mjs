// SPDX-License-Identifier: MIT
import { readFile } from "node:fs/promises";
import { pathToFileURL } from "node:url";

const [entry, archivePath, presetPath, pin, replacementHex] = process.argv.slice(2);
const { preflightEditionOstfp } = await import(pathToFileURL(entry));
const archive = await readFile(archivePath);
const preset = await readFile(presetPath);
const replacement = Buffer.from(replacementHex, "hex");
const limits = { maxArchiveBytes: 2_000_000, maxExpandedBytes: 2_000_000, maxMembers: 32 };
const assets = new Map([["required-preset", preset]]);
const wrongPreset = Buffer.from(preset);
wrongPreset[0] ^= 1;
const obsoleteAssets = new Map([["?", preset]]);
const options = { includeScoreOverview: true, expectedArchiveSha256: pin };

const stdin = [];
for await (const chunk of process.stdin) stdin.push(chunk);
const embeddedInputs = JSON.parse(Buffer.concat(stdin).toString("utf8"));
const embedded = {};
for (const [kind, [encoded, expectedArchiveSha256]] of Object.entries(embeddedInputs)) {
  embedded[kind] = await preflightEditionOstfp(Buffer.from(encoded, "base64"), limits, assets,
    { includeScoreOverview: true, expectedArchiveSha256 });
}

console.log(JSON.stringify({
  embedded,
  recovered: await preflightEditionOstfp(archive, limits, assets, options),
  missing: await preflightEditionOstfp(archive, limits, undefined, options),
  mismatch: await preflightEditionOstfp(archive, limits,
    new Map([["required-preset", wrongPreset]]), options),
  stale: await preflightEditionOstfp(replacement, limits, obsoleteAssets, options),
  damaged: await preflightEditionOstfp(replacement, limits, undefined, { includeScoreOverview: true }),
}));
