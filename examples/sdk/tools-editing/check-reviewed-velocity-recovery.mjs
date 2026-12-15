// SPDX-License-Identifier: MIT
import assert from "node:assert/strict";
import { readFile, writeFile } from "node:fs/promises";
import { sdkModule } from "./reference-sdk.mjs";

const sdk = await import(sdkModule("index.js"));
const [archivePath, presetPath, outputPath] = process.argv.slice(2);
const archive = await readFile(archivePath);
const assets = new Map([["required-preset", await readFile(presetPath)]]);
const limits = { maxArchiveBytes: 1_000_000, maxExpandedBytes: 1_000_000, maxMembers: 64 };
const opened = await sdk.inspectEditionOstfp(archive, limits, assets);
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
assert.deepEqual(archive, await readFile(archivePath));
await writeFile(outputPath, result.copyBytes(), { flag: "wx" });
