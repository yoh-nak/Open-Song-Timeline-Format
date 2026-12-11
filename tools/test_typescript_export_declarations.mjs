import assert from "node:assert/strict";
import { mkdir, mkdtemp, rm, writeFile } from "node:fs/promises";
import { tmpdir } from "node:os";
import { join, resolve } from "node:path";
import { pathToFileURL } from "node:url";
import { readTypeScriptExports } from "./read_typescript_export_declarations.mjs";

const ts = (await import(pathToFileURL(resolve(process.argv[2])))).default;
const directory = await mkdtemp(join(tmpdir(), "ostf-export-declarations-"));
try {
  const packages = {};
  for (const [label, beats, newline] of [["released", "2 | 3", "\n"], ["altered", "2", "\r\n"]]) {
    const folder = join(directory, label);
    packages[label] = folder;
    await mkdir(folder);
    const files = {
      "package.json": '{"type":"module"}',
      "index.d.ts": 'export { generate, other } from "./generation.js";',
      "generation.d.ts": [
        'import type { Request } from "./request.js";',
        'export declare function generate(request: Request): string;',
        'export declare function other(): string;',
      ].join(newline),
      "request.d.ts": [
        'export interface Request { melody: Melody; }',
        'interface Melody { beats: ' + beats + '; next?: Request; }',
      ].join(newline),
    };
    await Promise.all(Object.entries(files).map(([name, contents]) => writeFile(join(folder, name), contents + newline)));
  }
  for (const entry of ["index.d.ts", "generation.d.ts"]) {
    const read = label => readTypeScriptExports(ts, join(packages[label], entry), packages[label]);
    const before = read("released"), after = read("altered");
    assert.equal(before.get("generate").direct, after.get("generate").direct, entry);
    assert.notEqual(before.get("generate").digest, after.get("generate").digest, entry);
    assert.deepEqual(before.get("other"), after.get("other"), entry);
  }
  console.log("PASS both public entry points track a change in a transitive, recursive request type.");
} finally {
  await rm(directory, { recursive: true, force: true });
}
