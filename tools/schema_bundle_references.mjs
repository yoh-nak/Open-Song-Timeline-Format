import assert from "node:assert/strict";
import { isDeepStrictEqual } from "node:util";

export function schemaDifferences(source, draft, declared, pointer = "") {
  if (isDeepStrictEqual(source, draft)) return [];
  if (declared.has(pointer)) return [pointer];
  const isObject = value => value !== null && typeof value === "object" && !Array.isArray(value);
  if (!isObject(source) || !isObject(draft)) return [pointer];
  const keys = new Set([...Object.keys(source), ...Object.keys(draft)]);
  return [...keys].flatMap(key => {
    const token = key.replaceAll("~", "~0").replaceAll("/", "~1");
    const before = Object.hasOwn(source, key) ? source[key] : undefined;
    const after = Object.hasOwn(draft, key) ? draft[key] : undefined;
    return schemaDifferences(before, after, declared, `${pointer}/${token}`);
  });
}

export function* schemaReferences(value) {
  if (!value || typeof value !== "object") return;
  if (typeof value.$ref === "string") yield value.$ref;
  for (const child of Object.values(value)) yield* schemaReferences(child);
}

export function parseBundleReference(source, reference) {
  const [dependency, fragment = "", extra] = reference.split("#");
  const target = dependency || source;
  const pointer = decodeURIComponent(fragment);
  if (!/^(?:native|ostf)-[a-z0-9.-]+\.schema\.json$/u.test(target) ||
      (pointer && !pointer.startsWith("/")) || extra !== undefined) {
    throw new Error(`Unsupported bundle reference: ${source} ${reference}`);
  }
  return { target, pointer };
}

export function requireBundlePointer(schema, pointer, source, reference) {
  if (!pointer) return;
  let value = schema;
  for (const token of pointer.slice(1).split("/")) {
    const key = token.replace(/~1/g, "/").replace(/~0/g, "~");
    if (!value || typeof value !== "object" || !Object.hasOwn(value, key)) {
      throw new Error(`Missing schema fragment: ${source} ${reference}`);
    }
    value = value[key];
  }
}

const catalogV2SourcePaths = Object.freeze([
  "LICENSE",
  "registry/native-migration-draft-1.json",
  "spec/6.0/COMPATIBILITY_AND_MIGRATION.md",
  "spec/6.0/CONFORMANCE_AND_VERSIONING.md",
  "spec/6.0/NATIVE_MIGRATION_DRAFT.md",
  "spec/6.0/PACKAGE_READER_BOUNDARIES.md",
]);

const catalogV3SourcePaths = Object.freeze([
  ...catalogV2SourcePaths, "baseline.lock.json", "registry/specification-plan.json",
].sort());

export const specificationSourcePath = "spec/6.0/SPECIFICATION.md";
const catalogV4Through7SourcePaths = Object.freeze([
  ...catalogV3SourcePaths, specificationSourcePath, "registry/conformance-inventory.json",
  "spec/6.0/INSPECTION_AND_CONVERSION.md", "spec/6.0/OSTF_TOOLS_DRAFT.ja.md",
].sort());

export const candidateNormativeSourcePaths = Object.freeze([
  ...catalogV4Through7SourcePaths,
  "spec/6.0/notation-multi-measure-rest.schema.json",
  "examples/sdk/notation-melody/native-multi-rests.ostf",
].sort());

export function normativeSourcePathsForCatalog(version) {
  if (version === 2) return catalogV2SourcePaths;
  if (version === 3) return catalogV3SourcePaths;
  if ([4, 5, 6, 7].includes(version)) return catalogV4Through7SourcePaths;
  if (version === 8) return candidateNormativeSourcePaths;
  throw new Error(`Unknown normative source catalog version: ${version}`);
}

export function opaqueDocumentRules(contract) {
  const recognized = Object.entries(contract.recognizedSupplements).map(([family, versions]) => ({ properties: {
    role: { const: "supplement" }, family: { const: family }, version: { enum: versions },
  } }));
  return [...recognized, { properties: {
    role: { enum: contract.roles },
    family: { not: { anyOf: [{ enum: contract.reservedFamilies }, { pattern: "^" + contract.distributedFamilyPrefix }] } },
  } }];
}

export function assertPublicCandidateCatalogMembership(paths, proposal, version) {
  const expected = [
    ...proposal.candidateFiles.map(name => "schema/" + version + "/" + name),
    ...proposal.inheritedFiles.map(name => "baseline/" + name),
  ].sort();
  assert.deepEqual([...paths].sort(), expected, "Public candidate catalog membership");
}

export function proposedSchemaId(filename, proposal) {
  if (!["proposed", "adopted-for-6.0"].includes(proposal.status)) throw new Error("Unknown schema namespace decision.");
  const base = new URL(proposal.base);
  if (base.protocol !== "https:" || base.username || base.password || base.search || base.hash ||
      !base.pathname.endsWith("/") || !/^native-[a-z0-9-]+\.(?:draft-1|candidate)\.schema\.json$/u.test(filename)) {
    throw new Error(`Invalid proposed schema namespace or filename: ${filename}`);
  }
  return new URL(filename.replace(/^native-/u, "").replace(/\.(?:draft-1|candidate)\./u, "."), base).href;
}

export function identifySchemaReferences(value, source, ids) {
  if (!value || typeof value !== "object") return;
  if (typeof value.$ref === "string") {
    const { target } = parseBundleReference(source, value.$ref);
    if (target !== source) {
      const id = ids.get(target);
      if (!id) throw new Error(`Missing rehearsal schema ID: ${target}`);
      const hash = value.$ref.indexOf("#");
      value.$ref = id + (hash === -1 ? "" : value.$ref.slice(hash));
    }
  }
  for (const child of Object.values(value)) identifySchemaReferences(child, source, ids);
}
