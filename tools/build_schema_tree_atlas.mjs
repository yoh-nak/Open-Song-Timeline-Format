import { createHash } from "node:crypto";
import { mkdir, readFile, writeFile } from "node:fs/promises";
import { basename, dirname, join } from "node:path";
import { buildSchemaReference } from "./edition_schema_reference.mjs";
import { verifyPublicSchemaLayout } from "./check_public_schema_layout.mjs";

const [staged, destination, extra] = process.argv.slice(2);
if (!staged || !destination || extra !== undefined) {
  throw new Error("Usage: node tools/build_schema_tree_atlas.mjs PUBLIC_LAYOUT NEW_DIRECTORY");
}

const root = new URL("../", import.meta.url);
const lock = JSON.parse(await readFile(new URL("baseline.lock.json", root)));
const catalog = JSON.parse(await readFile(join(staged, "public-schema-catalog.json")));
const stagedSchemas = await verifyPublicSchemaLayout(staged);
const schemas = new Map([...stagedSchemas].map(([id, { schema }]) => [id, schema]));
const files = [...catalog.files];
const additions = new Map();

for (const entry of lock.members) {
  if (!entry.path.startsWith("schema/") || !entry.path.endsWith(".schema.json")) continue;
  const bytes = await readFile(new URL(`${lock.extractTo}/${entry.path}`, root));
  const sha256 = createHash("sha256").update(bytes).digest("hex");
  if (bytes.length !== entry.byteLength || sha256 !== entry.sha256) {
    throw new Error(`Baseline schema identity mismatch: ${entry.path}`);
  }
  const schema = JSON.parse(bytes);
  const id = schema.$id;
  if (!id) throw new Error(`Baseline schema missing an ID: ${entry.path}`);
  if (schemas.has(id)) {
    if (files.find(file => file.id === id)?.sha256 !== sha256) {
      throw new Error(`Conflicting schema bytes for ${id}`);
    }
    continue;
  }
  const path = `baseline/${basename(entry.path)}`;
  additions.set(path, bytes);
  schemas.set(id, schema);
  files.push({ id, path, sha256 });
}

const pages = buildSchemaReference(files, id => schemas.get(id));
await mkdir(destination);
async function write(path, bytes) {
  const target = join(destination, path);
  await mkdir(dirname(target), { recursive: true });
  await writeFile(target, bytes, { flag: "wx" });
}
for (const { path } of catalog.files) await write(path, await readFile(join(staged, path)));
for (const { path } of catalog.normativeSources) {
  const source = `normative/${path}`;
  await write(source, await readFile(join(staged, source)));
}
await write(catalog.baselineArchive, await readFile(join(staged, catalog.baselineArchive)));
for (const [path, bytes] of [...additions, ...pages]) await write(path, bytes);
console.log(`Generated ${schemas.size} connected schema trees. Open ${join(destination, "reference/index.html")}.`);
