// SPDX-License-Identifier: MIT
import { readFile } from "node:fs/promises";
import { pathToFileURL } from "node:url";

const [entry, archivePath, presetPath, pin, replacementHex, multiPath, audioPath, multiPin] = process.argv.slice(2);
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

const multipleAssets = {};
if (multiPath !== undefined) {
  const multiArchive = await readFile(multiPath);
  const audio = await readFile(audioPath);
  for (const [name, supplied] of Object.entries({
    missingBoth: [],
    presetOnly: [["required-preset", preset]],
    audioOnly: [["required-audio", audio]],
    wrongAudio: [["required-preset", preset], ["required-audio", preset]],
    recovered: [["required-audio", audio], ["required-preset", preset]],
  })) {
    multipleAssets[name] = await preflightEditionOstfp(multiArchive, limits, new Map(supplied),
      { includeScoreOverview: true, expectedArchiveSha256: multiPin });
  }
}

console.log(JSON.stringify({
  ...(multiPath !== undefined ? { multipleAssets } : {}),
  embedded,
  recovered: await preflightEditionOstfp(archive, limits, assets, options),
  missing: await preflightEditionOstfp(archive, limits, undefined, options),
  mismatch: await preflightEditionOstfp(archive, limits,
    new Map([["required-preset", wrongPreset]]), options),
  stale: await preflightEditionOstfp(replacement, limits, obsoleteAssets, options),
  damaged: await preflightEditionOstfp(replacement, limits, undefined, { includeScoreOverview: true }),
}));
