import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { createHash } from "node:crypto";
import { createReadStream } from "node:fs";
import { open, readFile, rename, writeFile, unlink } from "node:fs/promises";
import { join } from "node:path";
import { fileURLToPath } from "node:url";
import { parseArgs } from "node:util";
import { DraftConnectionError, withFramedTool } from "./draft-stdio.mjs";
import { reserveSplitNoteIds, sdkModule } from "./reference-sdk.mjs";

const sdk = await import(sdkModule("index.js"));

const { positionals: [workingFile, caseFile, outputDir], values } = parseArgs({
  allowPositionals: true,
  options: {
    "project-sha256": { type: "string" },
    "external-asset": { type: "string", multiple: true },
    "review-external-dependencies": { type: "boolean" },
    "reviewed-score-sha256": { type: "string" },
    "reviewed-proposal": { type: "string" },
  },
});
const expectedSha256 = values["project-sha256"];
const assetPaths = new Map();
for (const entry of values["external-asset"] ?? []) {
  const delimiter = entry.indexOf("=");
  const id = entry.slice(0, delimiter);
  if (delimiter <= 0 || delimiter === entry.length - 1 || assetPaths.has(id)) {
    throw new Error("Pass one --external-asset ID=FILE per Manifest asset ID.");
  }
  assetPaths.set(id, entry.slice(delimiter + 1));
}
const selection = JSON.parse(await readFile(caseFile));
const limit = 1_000_000;
const limits = { maxArchiveBytes: limit, maxExpandedBytes: limit, maxMembers: 64 };
const packaged = workingFile.endsWith(".ostfp");
if ((expectedSha256 !== undefined || assetPaths.size) &&
    (!packaged || !/^[a-f0-9]{64}$/u.test(expectedSha256 ?? ""))) {
  throw new Error("Supply an OSTFP and --project-sha256 from the opening assessment.");
}
async function readProject(path, maxBytes) {
  const chunks = [];
  for await (const chunk of createReadStream(path, { end: maxBytes })) chunks.push(chunk);
  return Buffer.concat(chunks);
}
async function projectMatches(expected) {
  try {
    return (await readProject(workingFile, expected.length)).equals(expected);
  } catch {
    return false;
  }
}
let readDiagnostic;
let readCause;
let original;
try {
  original = await readProject(workingFile, limit);
} catch {
  readDiagnostic = "SDK.UNRESOLVED_RESOURCE";
  readCause = "The selected project could not be read.";
}
if (!readDiagnostic && original.length > limit) {
  readDiagnostic = "SDK.RESOURCE_LIMIT";
  readCause = "The selected project exceeds the host byte limit.";
}
if (readDiagnostic) {
  console.log(JSON.stringify({ status: "project-read-refused", undoDepth: [0, 0, 0],
    diagnostic: readDiagnostic, pointer: "/project", cause: readCause }));
  process.exit(0);
}
async function readScore(bytes) {
  if (!packaged) return Buffer.from(sdk.inspectNativeCoreCandidate(bytes, limit).original.copyBytes());
  const opened = recoveredAssets === undefined
    ? await sdk.inspectNativeOstfpCandidate(bytes, limits)
    : await sdk.inspectEditionOstfp(bytes, limits, recoveredAssets);
  return Buffer.from(opened.score.original.copyBytes());
}
let score;
const { operation, mode, startTick, endTick, target } = selection;
const reviewDependencies = values["review-external-dependencies"];
const reviewedSha256 = values["reviewed-score-sha256"];
const reviewedProposalPath = values["reviewed-proposal"];
if (reviewDependencies || reviewedSha256 !== undefined || reviewedProposalPath !== undefined) {
  const isPreview = mode === "preview";
  if (!reviewDependencies || !packaged || !expectedSha256 || operation !== "edit-note-velocity" ||
      !["preview", "preview-apply", "preview-stale"].includes(mode) ||
      isPreview !== (reviewedSha256 === undefined) || isPreview !== (reviewedProposalPath === undefined) ||
      (!isPreview && !/^[a-f0-9]{64}$/u.test(reviewedSha256))) {
    throw new Error("Recovered edits require a pinned OSTFP. Preview first, then supply the approved Score hash and proposal.");
  }
}
let approvedProposal;
if (reviewedProposalPath !== undefined) {
  const chunks = [];
  for await (const chunk of createReadStream(reviewedProposalPath, { end: 65536 })) chunks.push(chunk);
  approvedProposal = Buffer.concat(chunks);
  if (approvedProposal.length === 0 || approvedProposal.length > 65536) {
    throw new Error("Supply a nonempty reviewed proposal within 65536 bytes.");
  }
}
let recoveredAssets;
let reviewedIdentity;
const reviewObservation = {};
const targetKind = operation === "edit-scale" ? "harmony-range" : "note-selection";
const toolPath = selection.stdioTool ?? fileURLToPath(new URL("./tool.mjs", import.meta.url));
const requestPath = join(outputDir, "request.json");
const adapter = fileURLToPath(new URL("./vst3-transport.mjs", import.meta.url));
const startupResolver = fileURLToPath(new URL("./resolve_approved_tool_startup.py", import.meta.url));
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

async function commit(bytes, expected) {
  const temporary = workingFile + ".staged";
  let staged;
  try {
    staged = await open(temporary, "wx");
  } catch (error) {
    if (expected && error.code === "EEXIST") return false;
    throw error;
  }
  let committed = false;
  try {
    try {
      await staged.writeFile(bytes);
    } finally {
      await staged.close();
    }
    if (expected && !await projectMatches(expected)) return false;
    await rename(temporary, workingFile);
    committed = true;
    return true;
  } finally {
    if (!committed) await unlink(temporary);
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

function supportsSavedEdit(description, reference) {
  return features.has("edit-transaction") && reference.profileRevision === 1 &&
    description.revisions.includes(1) && reference.requiredOperations.every(({ operation, target }) =>
      sdk.negotiateDraftTool(host, description, target, features)?.operations.includes(operation));
}

class ToolStartupError extends DraftConnectionError {
  constructor(diagnostic, reason) {
    super(reason);
    this.diagnostic = diagnostic;
  }
}

function resolveFramedStartup({ candidate, reference, approval, interpreter, fixtureArgs = [] }) {
  if (!features.has("edit-transaction")) {
    throw new ToolStartupError("host-feature-unavailable", "host cannot commit edits");
  }
  if (candidate.toolId !== reference.toolId ||
      (reference.settings && !candidate.settingsSchemas.includes(reference.settings.schema)) ||
      !supportsSavedEdit(candidate.capabilities, reference) || !supportsEdit(candidate.capabilities)) {
    throw new ToolStartupError("reference-incompatible", "candidate does not support the saved reference and requested edit");
  }
  const input = JSON.stringify({ candidate, reference, approval, host, features: [...features] });
  const result = JSON.parse(execFileSync(interpreter, [startupResolver], { input, maxBuffer: 65536, timeout: 15000 }));
  if (!result.entryPoint) throw new ToolStartupError(result.diagnostic, result.reason);
  return [interpreter, result.entryPoint, ...fixtureArgs];
}

async function initializeFramedTool(exchange, setAcknowledgedShutdown) {
  const { candidate, reference } = selection.framedTool;
  const request = { id: "r1", method: "initialize", params: {
    transportVersion: 1,
    hostRevisions: host.revisions,
    hostOperations: host.operations.map(({ operation, target }) => ({ operation, target })),
    hostFeatures: [...features].sort(),
  } };
  const response = await exchange(Buffer.from(JSON.stringify(request)), "r1", 5000);
  const live = response.result;
  if (response.status !== "ok" || live?.transportVersion !== 1 ||
      live.toolId !== candidate.toolId || live.version !== candidate.version) {
    throw new DraftConnectionError("initialization identity or transport mismatch");
  }
  const bytes = Buffer.from(JSON.stringify(live.capabilities ?? null));
  const descriptor = sdk.parseDraftToolDescription(bytes);
  const settings = live.settingsSchemas;
  if (!Array.isArray(settings) || settings.some(schema => !candidate.settingsSchemas.includes(schema)) ||
      (reference.settings && !settings.includes(reference.settings.schema))) {
    throw new DraftConnectionError("runtime settings do not match the saved reference");
  }
  if (!allowsRuntimeDescription(candidate.capabilities, descriptor) || !supportsSavedEdit(descriptor, reference)) {
    throw new DraftConnectionError("runtime capabilities do not match the saved reference");
  }
  if (Object.hasOwn(live, "shutdownAcknowledgement") && typeof live.shutdownAcknowledgement !== "boolean") {
    throw new DraftConnectionError("invalid shutdown acknowledgement capability");
  }
  setAcknowledgedShutdown(live.shutdownAcknowledgement === true);
  return bytes;
}

async function framedProposal(exchange, request) {
  const { settings } = selection.framedTool.reference;
  const body = Buffer.concat([
    Buffer.from('{"id":"r2","method":"propose","params":{"request":'),
    Buffer.from(request),
    Buffer.from((settings === undefined ? "" : ',"settings":' + JSON.stringify(settings)) + "}}"),
  ]);
  const response = await exchange(body, "r2", 30000, { final: true });
  if (response.status === "declined") return Buffer.alloc(0);
  if (response.status !== "proposal" || !Array.isArray(response.result)) {
    throw new DraftConnectionError("invalid proposal response");
  }
  const bytes = Buffer.from(JSON.stringify(response.result));
  if (bytes.length > 65536) throw new DraftConnectionError("proposal exceeds the Editing Profile byte limit");
  return bytes;
}

async function run(exchange, setAcknowledgedShutdown) {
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
  const description = exchange ? await initializeFramedTool(exchange, setAcknowledgedShutdown) : call("describe");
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
  const reply = approvedProposal ?? (exchange ? await framedProposal(exchange, request) : call(mode, request));
  if (!reply.length) return "declined";
  await writeFile(join(outputDir, "proposal.json"), reply);
  const ids = notes.map(({ note }) => note.id);
  if (reviewDependencies) {
    const preview = sdk.writeDraftCoreNoteVelocities(score, limit, target, ids,
      sdk.parseDraftVelocityChanges(reply)).output;
    reviewedIdentity = await preview.identify();
    if (!await projectMatches(original)) {
      Object.assign(reviewObservation, { diagnostic: "SDK.STALE_ARTIFACT", pointer: "/project/sha256" });
      return "stale-before-preview";
    }
    if (mode === "preview") {
      await writeFile(join(outputDir, "preview.ostf"), preview.copyBytes());
      reviewObservation.reviewedScore = reviewedIdentity;
      return "previewed";
    }
    if (reviewedIdentity.sha256 !== reviewedSha256) {
      Object.assign(reviewObservation, { diagnostic: "SDK.STALE_ARTIFACT", pointer: "/score" });
      return "stale-reviewed-score";
    }
  }
  const saved = await edit(reply, ids, requestInput);
  if ((await readScore(saved)).equals(score)) return "noop";
  if (mode === "preview" || mode === "preview-apply" || mode === "preview-stale") {
    if (!await projectMatches(original)) {
      Object.assign(reviewObservation, { diagnostic: "SDK.STALE_ARTIFACT", pointer: "/project/sha256" });
      return "stale-before-preview";
    }
    previewUndoDepth = undo.length;
    await writeFile(join(outputDir, "preview" + (packaged ? ".ostfp" : ".ostf")), saved);
    await writeFile(join(outputDir, "preview-working" + (packaged ? ".ostfp" : ".ostf")), original);
    if (mode === "preview") {
      undoDepth[1] = undo.length;
      return "previewed";
    }
  }

  // The fixture can insert a competing valid revision before the commit.
  if (selection.concurrent) await commit(await readFile(selection.concurrent));
  if (!await commit(saved, original)) return "stale";
  undo.push(original);
  undoDepth[1] = undo.length;
  if (!await projectMatches(saved)) return "undo-stale";
  const reopened = await readScore(saved);
  await writeFile(join(outputDir, "reopened.ostf"), reopened);
  await writeFile(join(outputDir, "saved" + (packaged ? ".ostfp" : ".ostf")), saved);
  if (selection.concurrentUndo) await commit(await readFile(selection.concurrentUndo));
  if (!await commit(undo.at(-1), saved)) return "undo-stale";
  undo.pop();
  assert(await projectMatches(original));
  await readScore(original);
  return "committed-and-undone";
}

function selectNotes(input) {
  if (!target || typeof target !== "object" || Array.isArray(target)) {
    throw new sdk.SdkError("SDK.INVALID_ARGUMENT", "Expected a Track and Clip target.");
  }
  const tracks = input.tracks.filter(row => row.id === target.trackId);
  const clips = tracks.length === 1 ? (tracks[0].clips ?? []).filter(row => row.id === target.clipId) : [];
  if (clips.length !== 1) throw new sdk.SdkError("SDK.UNRESOLVED_RESOURCE", "Missing or ambiguous Clip owner.");
  const [clip] = clips;
  const ids = new Set(selection.noteIds);
  const notes = (clip.notes ?? []).filter(note => ids.has(note.id));
  if (notes.length !== ids.size || new Set(notes.map(note => note.id)).size !== ids.size) {
    throw new sdk.SdkError("SDK.INVALID_ARGUMENT", "Incomplete note selection.");
  }
  return notes.map(note => ({ note, clip }));
}

async function edit(reply, ids, requestInput) {
  const identity = await sdk.ByteSequence.capture(original, limit).identify();
  const options = reviewedIdentity === undefined
    ? { candidate: true }
    : { candidate: true, externalAssets: recoveredAssets, reviewedScore: reviewedIdentity };
  let result;
  if (operation === "edit-note-velocity") {
    const changes = sdk.parseDraftVelocityChanges(reply);
    result = packaged
      ? await sdk.writeOstfpNoteVelocities(original, identity, limits, target, ids, changes, options)
      : sdk.writeDraftCoreNoteVelocities(score, limit, target, ids, changes).output;
    if (changes.every(change => change.after === change.before)) return original;
  } else if (operation === "split-notes") {
    const reserved = reserveSplitNoteIds(selection, sdk.parseDraftNoteSplits(reply, JSON.parse(requestInput)));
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

async function inspectSelectedAssets() {
  const assets = new Map();
  let remaining = limits.maxExpandedBytes;
  for (const [targetId, file] of assetPaths) {
    const pointer = `/suppliedAssets/${assets.size}`;
    if (assets.size === limits.maxMembers) return { diagnostic: "SDK.RESOURCE_LIMIT", targetId, pointer };
    const chunks = [];
    try {
      for await (const chunk of createReadStream(file, { end: remaining })) chunks.push(chunk);
    } catch {
      return { diagnostic: "SDK.UNRESOLVED_RESOURCE", targetId, pointer };
    }
    const data = Buffer.concat(chunks);
    if (data.length > remaining) return { diagnostic: "SDK.RESOURCE_LIMIT", targetId, pointer };
    remaining -= data.length;
    assets.set(targetId, data);
  }
  return { assets, opening: await sdk.preflightEditionOstfp(original, limits, assets) };
}

async function main() {
  if (operation === "edit-note-velocity") {
    const ids = selection.noteIds;
    if (!Array.isArray(ids) || !ids.length || ids.some(id => typeof id !== "string" || !id) ||
        new Set(ids).size !== ids.length) {
      throw new sdk.SdkError("SDK.INVALID_ARGUMENT", "Expected unique selected Note IDs.");
    }
  }
  let externalAssets, opening;
  if (expectedSha256 !== undefined) {
    if (createHash("sha256").update(original).digest("hex") !== expectedSha256) {
      console.log(JSON.stringify({ status: "stale-before-proposal", diagnostic: "SDK.STALE_ARTIFACT",
        pointer: "/project/sha256", cause: "The project changed while the Tool was opening.",
        undoDepth: [...undoDepth, undo.length] }));
      return;
    }
    const { assets, ...assessment } = await inspectSelectedAssets();
    if (!assets || assessment.opening.operations.read.status !== "ready") {
      console.log(JSON.stringify({ status: "asset-recovery-required", ...assessment, undoDepth: [...undoDepth, undo.length] }));
      return;
    }
    externalAssets = assets;
    opening = assessment.opening;
  }
  const dependencies = packaged && host.operations.some(item => item.operation === operation)
    ? await sdk.inspectOstfpToolsEditScope(original, limits, { candidate: true, externalAssets })
    : undefined;
  if (dependencies?.reviews.length || (dependencies?.packageReviewRequired && !reviewDependencies)) {
    const { packageReviewRequired, reviews } = dependencies;
    const packageDependencies = {
      packageReviewRequired,
      reviews: reviews.map(({ documentPath, role, reasons }) => ({ memberPath: documentPath, role, reasons })),
    };
    console.log(JSON.stringify({ status: "dependency-review-required", diagnostic: "TOOLS.PROJECT_DEPENDENCIES_REQUIRE_CHECK",
      packageDependencies, opening, undoDepth: [...undoDepth, undo.length] }));
  } else {
    recoveredAssets = externalAssets;
    score = await readScore(original);
    if (operation === "edit-note-velocity") selectNotes(JSON.parse(score));
    if (reviewDependencies) {
      reviewObservation.opening = opening;
      // Exercise the writer's exact dependency checks before contacting the Tool.
      const probe = selectNotes(JSON.parse(score)).find(({ note }) => Object.hasOwn(note, "velocity"))?.note;
      let refusal = { diagnostic: "TOOLS.PROJECT_DEPENDENCIES_REQUIRE_CHECK", pointer: "/project/score" };
      if (probe) {
        try {
          const identity = await sdk.ByteSequence.capture(original, limit).identify();
          const originalScore = await sdk.ByteSequence.capture(score, limit).identify();
          await sdk.writeOstfpNoteVelocities(original, identity, limits, target, selection.noteIds,
            [{ noteId: probe.id, before: probe.velocity, after: probe.velocity }],
            { candidate: true, externalAssets: recoveredAssets, reviewedScore: originalScore });
          refusal = undefined;
        } catch (error) {
          if (!(error instanceof sdk.SdkError)) throw error;
          refusal = { diagnostic: error.diagnostic.code, pointer: error.pointer, cause: error.diagnostic.message };
        }
      }
      if (refusal) {
        console.log(JSON.stringify({ status: "dependency-review-required", ...refusal, opening,
          undoDepth: [...undoDepth, undo.length] }));
        return;
      }
    }
    let sourceError;
    if (operation === "split-notes") {
      const identity = await sdk.ByteSequence.capture(score, limit).identify();
      try {
        await sdk.writeDraftCoreNoteSplits(score, identity, limit, target.trackId, target.clipId,
          selection.noteIds, Buffer.from("[]"), []);
      } catch (error) {
        if (!(error instanceof sdk.SdkError)) throw error;
        sourceError = { diagnostic: error.diagnostic.code, cause: error.diagnostic.message,
          pointer: "/project/score" + (error.pointer ?? ""), targetId: target.clipId };
      }
    }
    let status = "source-review-required";
    if (!sourceError) {
      status = selection.framedTool ? await withFramedTool(resolveFramedStartup(selection.framedTool), run) : await run();
    }
    const stalePreview = (mode === "preview-stale" && status === "stale") ||
      (reviewDependencies && ["stale", "undo-stale"].includes(status))
      ? { diagnostic: "SDK.STALE_ARTIFACT", pointer: "/project/sha256" } : undefined;
    console.log(JSON.stringify({ status, undoDepth: [...undoDepth, undo.length], previewUndoDepth, ...sourceError, ...stalePreview, ...reviewObservation }));
  }
}

try {
  await main();
} catch (error) {
  if (error instanceof DraftConnectionError) {
    console.log(JSON.stringify({ status: "connection-failed", reason: error.message,
      diagnostic: error instanceof ToolStartupError ? error.diagnostic : undefined,
      undoDepth: [...undoDepth, undo.length] }));
  } else if (error instanceof sdk.SdkError) {
    console.log(JSON.stringify({ status: "rejected", diagnostic: error.diagnostic.code, undoDepth: [...undoDepth, undo.length] }));
  } else {
    throw error;
  }
}
