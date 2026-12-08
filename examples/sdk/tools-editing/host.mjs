import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { createReadStream } from "node:fs";
import { readFile, rename, writeFile, unlink } from "node:fs/promises";
import { join } from "node:path";
import { fileURLToPath } from "node:url";
import * as sdk from "../../../sdk/typescript/dist/index.js";

const [workingFile, caseFile, outputDir] = process.argv.slice(2);
const selection = JSON.parse(await readFile(caseFile));
const original = await readFile(workingFile);
const limit = 1_000_000;
const limits = { maxArchiveBytes: limit, maxExpandedBytes: limit, maxMembers: 64 };
const packaged = workingFile.endsWith(".ostfp");
const readScore = async bytes => packaged
  ? Buffer.from((await sdk.inspectNativeOstfpCandidate(bytes, limits)).score.original.copyBytes())
  : Buffer.from(sdk.inspectNativeCoreCandidate(bytes, limit).original.copyBytes());
const score = await readScore(original);
const { operation, mode, startTick, endTick, target } = selection;
const targetKind = operation === "edit-scale" ? "harmony-range" : "note-selection";
const toolPath = selection.stdioTool ?? fileURLToPath(new URL("./tool.mjs", import.meta.url));
const requestPath = join(outputDir, "request.json");
const adapter = fileURLToPath(new URL("./vst3-transport.mjs", import.meta.url));
function call(command, input) {
  if (selection.native) {
    const args = [adapter, ...selection.native, ...(command === "describe" ? [] : [requestPath])];
    return execFileSync(process.execPath, args, { input, maxBuffer: 65536, timeout: 15000 });
  }
  const [executable, ...prefix] = selection.stdioToolCommand ?? [process.execPath, toolPath];
  return execFileSync(executable, [...prefix, command], { input, maxBuffer: 65536, timeout: 15000 });
}
const host = { revisions: [1], operations: [
  { operation: "edit-note-velocity", target: "note-selection", requiredHostFeatures: [] },
  { operation: "split-notes", target: "note-selection", requiredHostFeatures: [] },
  { operation: "edit-scale", target: "harmony-range", requiredHostFeatures: [] },
] };
const features = new Set(mode === "unavailable" ? [] : ["edit-transaction"]);
const undo = [];
const undoDepth = [undo.length, undo.length];
let previewUndoDepth;

async function commit(bytes) {
  const temporary = workingFile + ".staged";
  await writeFile(temporary, bytes, { flag: "wx" });
  try {
    await rename(temporary, workingFile);
  } catch (error) {
    await unlink(temporary);
    throw error;
  }
}

function indexCapabilities(description) {
  const operations = new Map();
  for (const row of description.operations) {
    const key = JSON.stringify([row.operation, row.target]);
    if (operations.has(key)) return null;
    operations.set(key, new Set(row.requiredHostFeatures));
  }
  return operations;
}

function allowsRuntimeDescription(advertised, runtime) {
  const offered = indexCapabilities(advertised);
  const active = indexCapabilities(runtime);
  if (!offered || !active || runtime.revisions.some(revision => !advertised.revisions.includes(revision))) return false;
  for (const [key, features] of active) {
    const required = offered.get(key);
    if (!required || [...required].some(feature => !features.has(feature))) return false;
  }
  return true;
}

function supportsEdit(description) {
  return features.has("edit-transaction") &&
    sdk.negotiateDraftTool(host, description, targetKind, features)?.operations.includes(operation);
}

async function run() {
  let declared;
  if (selection.advertisedDescription) {
    const chunks = [];
    for await (const chunk of createReadStream(selection.advertisedDescription, { start: 0, end: 65536 })) {
      chunks.push(chunk);
    }
    const advertised = Buffer.concat(chunks);
    declared = sdk.parseDraftToolDescription(advertised);
    if (!indexCapabilities(declared)) return "capability-mismatch";
    await writeFile(join(outputDir, "advertised-description.json"), advertised, { flag: "wx" });
    if (!supportsEdit(declared)) return "prelaunch-unavailable";
  }
  const description = call("describe");
  if (selection.recordDescription) {
    await writeFile(join(outputDir, "description.json"), description, { flag: "wx" });
  }
  const descriptor = sdk.parseDraftToolDescription(description);
  if (declared && !allowsRuntimeDescription(declared, descriptor)) {
    return "capability-mismatch";
  }
  if (!supportsEdit(descriptor)) return "unavailable";
  const input = JSON.parse(score);
  const notes = operation === "edit-scale" ? [] : selectNotes(input);
  const requestInput = operation === "edit-scale"
    ? sdk.encodeDraftScaleContext(sdk.readDraftScaleContext(score, limit, startTick, endTick))
    : Buffer.from(JSON.stringify(notes.map(({ note, clip }) => operation === "edit-note-velocity"
      ? { noteId: note.id, before: note.velocity ?? null }
      : { noteId: note.id, startTick: clip.start + note.start, endTick: clip.start + note.start + note.duration })));
  const request = sdk.encodeDraftToolProposalRequest(host, descriptor, targetKind, features, operation, requestInput);
  await writeFile(requestPath, request);
  const reply = call(mode, request);
  if (!reply.length) return "declined";
  await writeFile(join(outputDir, "proposal.json"), reply);
  const saved = await edit(reply, notes.map(({ note }) => note.id), requestInput);
  if ((await readScore(saved)).equals(score)) return "noop";
  if (mode === "preview" || mode === "preview-apply") {
    const workingDuringPreview = await readFile(workingFile);
    previewUndoDepth = undo.length;
    assert.deepEqual(workingDuringPreview, original);
    await writeFile(join(outputDir, "preview" + (packaged ? ".ostfp" : ".ostf")), saved);
    await writeFile(join(outputDir, "preview-working" + (packaged ? ".ostfp" : ".ostf")), workingDuringPreview);
    if (mode === "preview") {
      undoDepth[1] = undo.length;
      return "previewed";
    }
  }

  // The fixture can insert a competing valid revision before the commit.
  if (selection.concurrent) await commit(await readFile(selection.concurrent));
  if (!(await readFile(workingFile)).equals(original)) return "stale";
  await commit(saved);
  undo.push(original);
  undoDepth[1] = undo.length;
  const committed = await readFile(workingFile);
  const reopened = await readScore(committed);
  await writeFile(join(outputDir, "reopened.ostf"), reopened);
  await writeFile(join(outputDir, "saved" + (packaged ? ".ostfp" : ".ostf")), committed);
  if (selection.concurrentUndo) await commit(await readFile(selection.concurrentUndo));
  if (!(await readFile(workingFile)).equals(committed)) return "undo-stale";
  await commit(undo.at(-1));
  undo.pop();
  assert.deepEqual(await readFile(workingFile), original);
  await readScore(original);
  return "committed-and-undone";
}

function selectNotes(input) {
  const track = input.tracks.find(row => row.id === target.trackId);
  const clip = track.clips.find(row => row.id === target.clipId);
  const ids = new Set(selection.noteIds);
  const notes = clip.notes.filter(note => ids.has(note.id));
  assert.equal(notes.length, ids.size);
  return notes.map(note => ({ note, clip }));
}

async function edit(reply, ids, requestInput) {
  const identity = await sdk.ByteSequence.capture(original, limit).identify();
  const options = { candidate: true };
  let result;
  if (operation === "edit-note-velocity") {
    const changes = sdk.parseDraftVelocityChanges(reply);
    result = packaged
      ? await sdk.writeOstfpNoteVelocities(original, identity, limits, target, ids, changes, options)
      : sdk.writeDraftCoreNoteVelocities(score, limit, target, ids, changes).output;
    if (changes.every(change => change.after === change.before)) return original;
  } else if (operation === "split-notes") {
    const count = sdk.parseDraftNoteSplits(reply, JSON.parse(requestInput)).reduce((sum, row) => sum + Math.max(0, row.strokes.length - 1), 0);
    const reserved = Array.from({ length: count }, (_, index) => "js.split." + (index + 1));
    result = packaged
      ? await sdk.writeOstfpNoteSplits(original, identity, limits, target.trackId, target.clipId, ids, reply, reserved, options)
      : (await sdk.writeDraftCoreNoteSplits(score, identity, limit, target.trackId, target.clipId, ids, reply, reserved)).output;
  } else {
    result = packaged
      ? await sdk.writeOstfpScaleAdditions(original, identity, limits, startTick, endTick, reply, options)
      : (await sdk.writeDraftCoreScaleAdditions(score, identity, limit, startTick, endTick, reply)).output;
  }
  return Buffer.from(result.copyBytes());
}

try {
  const status = await run();
  console.log(JSON.stringify({ status, undoDepth: [...undoDepth, undo.length], previewUndoDepth }));
} catch (error) {
  if (!(error instanceof sdk.SdkError)) throw error;
  console.log(JSON.stringify({ status: "rejected", diagnostic: error.diagnostic.code, undoDepth: [...undoDepth, undo.length] }));
}
