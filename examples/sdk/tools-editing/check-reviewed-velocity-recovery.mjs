// SPDX-License-Identifier: MIT
import assert from "node:assert/strict";
import { createReadStream } from "node:fs";
import { writeFile } from "node:fs/promises";
import { sdkModule } from "./reference-sdk.mjs";

const sdk = await import(sdkModule("index.js"));
const args = process.argv.slice(2);
const verifySaved = args[0] === "--verify-saved";
const [archivePath, presetPath, outputPath] = verifySaved ? args.slice(1) : args;
if (!archivePath || (verifySaved ? args.length > 3 : args.length !== 3)) {
  throw new Error("Supply ARCHIVE PRESET OUTPUT, or --verify-saved ARCHIVE [PRESET].");
}
const limits = { maxArchiveBytes: 1_000_000, maxExpandedBytes: 1_000_000, maxMembers: 64 };
const archive = await readBounded(archivePath, limits.maxArchiveBytes);
const assets = presetPath === undefined ? undefined
  : new Map([["required-preset", await readBounded(presetPath, limits.maxExpandedBytes)]]);
const opened = await sdk.inspectEditionOstfp(archive, limits, assets);
if (verifySaved) {
  console.log(JSON.stringify({
    archive: await opened.original.identify(),
    score: await opened.score.original.identify(),
    attachment: await opened.readMember("assets/attachment.bin").identify(),
  }));
} else {
  await checkReviewedEdit();
}

async function readBounded(path, maxBytes) {
  const chunks = [];
  for await (const chunk of createReadStream(path, { end: maxBytes })) chunks.push(chunk);
  const bytes = Buffer.concat(chunks);
  if (bytes.length > maxBytes) throw new Error("The fixture exceeds its byte limit.");
  return bytes;
}

async function checkReviewedEdit() {
  const identity = await opened.original.identify();
  const target = { trackId: "lite.melody", clipId: "lite.clip.1" };
  const selection = ["lite.note.1.1"];
  const changes = [{ noteId: selection[0], before: 80, after: 77 }];
  const preview = sdk.writeDraftCoreNoteVelocities(opened.score.original.copyBytes(), limits.maxExpandedBytes,
    target, selection, changes);
  const reviewedScore = await preview.output.identify();
  const write = (options, proposed = changes) =>
    sdk.writeOstfpNoteVelocities(archive, identity, limits, target, selection, proposed, options);
  const reviewed = { candidate: true, externalAssets: assets, reviewedScore };

  await assert.rejects(write({ candidate: true, externalAssets: assets }),
    error => error.diagnostic?.code === "SDK.INVALID_ARGUMENT");
  await assert.rejects(write(reviewed, [{ noteId: selection[0], before: 80, after: 78 }]),
    error => error.diagnostic?.code === "SDK.STALE_ARTIFACT" && error.pointer === "/score");
  const result = await write(reviewed);
  const reopened = await sdk.inspectEditionOstfp(result.copyBytes(), limits, assets);
  assert.deepEqual(await reopened.score.original.identify(), reviewedScore);
  assert.deepEqual(archive, await readBounded(archivePath, limits.maxArchiveBytes));
  await writeFile(outputPath, result.copyBytes(), { flag: "wx" });
}
