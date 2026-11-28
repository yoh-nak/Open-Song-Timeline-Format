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

export function proposedSchemaId(filename, proposal) {
  if (proposal.status !== "proposed") throw new Error("Expected a proposed schema namespace.");
  const base = new URL(proposal.base);
  if (base.protocol !== "https:" || base.username || base.password || base.search || base.hash ||
      !base.pathname.endsWith("/") || !/^native-[a-z0-9-]+\.draft-1\.schema\.json$/u.test(filename)) {
    throw new Error(`Invalid proposed schema namespace or filename: ${filename}`);
  }
  return new URL(filename.replace(/^native-/u, "").replace(".draft-1.", "."), base).href;
}
