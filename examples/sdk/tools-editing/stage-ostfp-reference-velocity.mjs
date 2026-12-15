// SPDX-License-Identifier: MIT
// Independent, opt-in JavaScript staging example for the draft Tool companion.
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { createReadStream } from "node:fs";
import { writeFile } from "node:fs/promises";
import { parseArgs } from "node:util";
import { reserveSplitNoteIds, sdkModule } from "./reference-sdk.mjs";

const sdk = await import(sdkModule("index.js"));
const { parseJson } = await import(sdkModule("json.js"));
const { writeStoredOstfp } = await import(sdkModule("zip.js"));
const limit = 1_000_000;
const limits = { maxArchiveBytes: limit, maxExpandedBytes: limit, maxMembers: 64 };
const velocity = "edit-note-velocity";
const split = "split-notes";
const family = "OSTF-Tool-References";
const toolId = /^[a-z0-9](?:[a-z0-9-]*[a-z0-9])?(?:\.[a-z0-9](?:[a-z0-9-]*[a-z0-9])?){2,}$/u;
const instanceKeys = ["instanceId", "toolId", "profileRevision", "versionRange", "requiredOperations", "settings"];
const hash = bytes => createHash("sha256").update(bytes).digest("hex");
const object = value => value !== null && typeof value === "object" && !Array.isArray(value);
const nonempty = value => typeof value === "string" && value.length > 0;
const readMember = (project, path) => Buffer.from(project.readMember(path).copyBytes());

function versionKey(value) {
  const match = typeof value === "string" &&
    /^(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)(?:-([0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?(?:\+[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?$/u.exec(value);
  if (!match || match[0] !== value) throw new Error("Expected a SemVer package version.");
  const terms = match[4]?.split(".") ?? [];
  if (terms.some(term => /^0[0-9]+$/u.test(term))) throw new Error("Expected a SemVer package version.");
  return { release: match.slice(1, 4).map(BigInt), terms };
}

function compareVersions(left, right) {
  for (let index = 0; index < 3; index++) {
    if (left.release[index] !== right.release[index]) return left.release[index] < right.release[index] ? -1 : 1;
  }
  if (!left.terms.length || !right.terms.length) return Number(!left.terms.length) - Number(!right.terms.length);
  for (let index = 0; index < Math.min(left.terms.length, right.terms.length); index++) {
    const first = left.terms[index];
    const second = right.terms[index];
    if (first === second) continue;
    const numeric = /^[0-9]+$/u.test(first);
    const otherNumeric = /^[0-9]+$/u.test(second);
    if (numeric !== otherNumeric) return numeric ? -1 : 1;
    if (numeric) return BigInt(first) < BigInt(second) ? -1 : 1;
    return first < second ? -1 : 1;
  }
  return left.terms.length - right.terms.length;
}

function validateVersionRange(range) {
  if (object(range) && Object.keys(range).length === 1 && Object.hasOwn(range, "exact")) {
    versionKey(range.exact);
    return;
  }
  if (object(range) && Object.keys(range).length === 2 &&
    compareVersions(versionKey(range.minInclusive), versionKey(range.maxExclusive)) < 0) return;
  throw new Error("Expected an exact version or a nonempty minInclusive/maxExclusive range.");
}

function selectInstance(instances, instanceId) {
  if (!Array.isArray(instances)) throw new Error("Expected an array of Tool instances.");
  const seen = new Set();
  for (const row of instances) {
    if (!object(row) || !nonempty(row.instanceId) || seen.has(row.instanceId)) {
      throw new Error("Expected unique nonempty instanceId.");
    }
    seen.add(row.instanceId);
    if (Object.keys(row).some(key => !instanceKeys.includes(key))) {
      throw new Error("A saved instance contains fields that require write review.");
    }
    if (!nonempty(row.toolId) || toolId.exec(row.toolId)?.[0] !== row.toolId ||
      !Number.isInteger(row.profileRevision) || row.profileRevision < 1) {
      throw new Error("Expected a reverse-domain toolId and positive profileRevision.");
    }
    validateVersionRange(row.versionRange);
    if (!Array.isArray(row.requiredOperations) || !row.requiredOperations.length ||
      row.requiredOperations.some(item => !object(item) || !nonempty(item.operation) || !nonempty(item.target))) {
      throw new Error("Expected requiredOperations with operation and target.");
    }
    if (Object.hasOwn(row, "settings") &&
      (!object(row.settings) || !nonempty(row.settings.schema) || !Object.hasOwn(row.settings, "value"))) {
      throw new Error("Expected settings schema and value.");
    }
  }
  return instances.find(row => row.instanceId === instanceId);
}

async function openArchive(bytes) {
  const project = await sdk.openProject(bytes, limits);
  if (typeof project.readMember !== "function") throw new Error("Expected an OSTFP project.");
  return { project, manifest: parseJson(readMember(project, "manifest.json"), "round-trip") };
}

function packageBytes(project, manifest, memberPath, member) {
  const reserved = new Set(["mimetype", "manifest.json", project.scorePath, memberPath]);
  const trailing = project.memberPaths.filter(path => !reserved.has(path)).map(path => [path, project.readMember(path)]);
  if (member) trailing.push([memberPath, member]);
  const manifestBytes = sdk.ByteSequence.capture(Buffer.from(JSON.stringify(manifest)), limit);
  return Buffer.from(writeStoredOstfp(
    project.scorePath, project.readMember("mimetype"), manifestBytes, project.score.original, trailing, limits,
  ).copyBytes());
}

function stale(message) {
  return new sdk.SdkError("SDK.STALE_ARTIFACT", message);
}

async function writeNoteEdit(source, identity, selection, reply, scoreBytes) {
  const { target, noteIds, operation } = selection;
  if (operation === velocity) {
    const changes = sdk.parseDraftVelocityChanges(reply);
    const result = await sdk.writeOstfpNoteVelocities(source, identity, limits, target, noteIds, changes, { candidate: true });
    return changes.every(change => change.before === change.after) ? source : Buffer.from(result.copyBytes());
  }

  const score = parseJson(scoreBytes, "round-trip");
  const track = score.tracks.find(row => row.id === target.trackId);
  const clip = track?.clips.find(row => row.id === target.clipId);
  const selected = new Set(noteIds);
  const notes = clip?.notes.filter(note => selected.has(note.id)) ?? [];
  if (notes.length !== selected.size) throw new Error("Incomplete note selection.");
  const input = notes.map(note => ({
    noteId: note.id, startTick: clip.start + note.start, endTick: clip.start + note.start + note.duration,
  }));
  const reserved = reserveSplitNoteIds(selection, sdk.parseDraftNoteSplits(reply, input));
  const result = await sdk.writeOstfpNoteSplits(
    source, identity, limits, target.trackId, target.clipId, notes.map(note => note.id), reply, reserved, { candidate: true },
  );
  return Buffer.from(result.copyBytes());
}

async function stage(source, expected, selection, reply, instanceId, operation) {
  if (hash(source) !== expected) throw stale("The selected OSTFP bytes changed.");
  if (selection?.operation !== operation) throw new Error(`The selection must declare ${operation}.`);
  const ids = selection.noteIds;
  if (!Array.isArray(ids) || !ids.length || !ids.every(nonempty) || new Set(ids).size !== ids.length) {
    throw new Error("Expected unique nonempty note IDs.");
  }
  const { project, manifest } = await openArchive(source);
  if (manifest.packageVersion !== "2.0.0") throw new Error("The draft companion writer accepts only Manifest 2.0.0.");
  const references = manifest.documents.filter(row => row.family === family);
  if (references.length !== 1) throw new Error("Expected a single draft Tool reference document.");
  const [declaration] = references;
  const path = declaration.path;
  if (declaration.role !== "metadata" || declaration.required !== false || declaration.version !== "1" ||
    !project.opaqueDocumentPaths.includes(path)) throw new Error("Expected optional opaque Tool metadata.");
  const member = project.readMember(path);
  const rawMember = readMember(project, path);
  const companion = parseJson(rawMember);
  if (!object(companion) || companion.companionVersion !== 1 || !nonempty(companion.projectId) ||
    companion.projectId !== manifest.projectId) throw new Error("Expected a project-bound companion version 1.");
  if (Object.keys(companion).length !== 3 || !Object.hasOwn(companion, "instances")) {
    throw new Error("The companion contains fields that require write review.");
  }
  const instance = selectInstance(companion.instances, instanceId);
  if (!instance?.requiredOperations.some(row => Object.keys(row).length === 2 &&
    row.operation === operation && row.target === "note-selection")) {
    const label = operation === velocity ? "velocity edit" : "note split";
    throw new Error(`The saved instance does not declare the requested ${label}.`);
  }
  if (manifest.bindings.some(row => row.documentPath === path)) {
    throw new Error("The companion has additional resource bindings that require write review.");
  }

  const index = manifest.documents.indexOf(declaration);
  const projected = packageBytes(project, {
    ...manifest, documents: manifest.documents.filter(row => row !== declaration),
  }, path);
  const identity = await sdk.ByteSequence.capture(projected, limit).identify();
  const result = await writeNoteEdit(projected, identity, selection, reply, project.score.original.copyBytes());
  const binding = { projectId: manifest.projectId, instanceId, memberPath: path, memberSha256: hash(rawMember) };
  if (result.equals(projected)) return { bytes: source, binding };
  const edited = await sdk.inspectNativeOstfpCandidate(result, limits);
  const editedManifest = parseJson(readMember(edited, "manifest.json"), "round-trip");
  editedManifest.documents.splice(index, 0, declaration);
  const bytes = packageBytes(edited, editedManifest, path, member);
  const reopened = await openArchive(bytes);
  assert.deepEqual(reopened.manifest, editedManifest);
  assert.deepEqual(new Set(reopened.project.memberPaths), new Set(project.memberPaths));
  assert.deepEqual(readMember(reopened.project, path), rawMember);
  assert.deepEqual(reopened.project.score.original.copyBytes(), edited.score.original.copyBytes());
  return { bytes, binding };
}

async function readBounded(path) {
  const chunks = [];
  for await (const chunk of createReadStream(path, { start: 0, end: limit })) chunks.push(chunk);
  const bytes = Buffer.concat(chunks);
  if (bytes.length > limit) throw new sdk.SdkError("SDK.RESOURCE_LIMIT", "Input exceeds the example byte limit.");
  return bytes;
}

try {
  const { positionals, values } = parseArgs({ allowPositionals: true, options: {
    "instance-id": { type: "string" }, "expected-sha256": { type: "string" },
    "operation": { type: "string", default: velocity },
  } });
  if (positionals.length !== 4 || !values["instance-id"] || !values["expected-sha256"]) {
    throw new Error("Usage: node stage-ostfp-reference-velocity.mjs SOURCE SELECTION PROPOSAL OUTPUT --instance-id ID --expected-sha256 SHA256 [--operation split-notes]");
  }
  if (![velocity, split].includes(values.operation)) throw new Error("Expected edit-note-velocity or split-notes.");
  const [input, selection, proposal, output] = positionals;
  const source = await readBounded(input);
  const expected = values["expected-sha256"];
  const { bytes, binding } = await stage(source, expected, parseJson(await readBounded(selection)),
    await readBounded(proposal), values["instance-id"], values.operation);
  if (!(await readBounded(input)).equals(source)) throw stale("The source changed during proposal staging.");
  await writeFile(output, bytes, { flag: "wx" });
  process.stdout.write(JSON.stringify({
    sdkVersion: sdk.SDK_VERSION, nodeVersion: process.version, sourceSha256: expected,
    candidate: { ...binding, packageSha256: hash(bytes) },
  }, null, 2) + "\n");
} catch (error) {
  process.stderr.write(error instanceof sdk.SdkError ? `${error.diagnostic.code}: ${error.diagnostic.message}\n` : `${error.message}\n`);
  process.exitCode = 1;
}
