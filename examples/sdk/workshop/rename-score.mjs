// Save a retitled Core beside its media folder. Take the output name from the caller.
import { createReadStream } from "node:fs";
import { writeFile } from "node:fs/promises";
import { buffer } from "node:stream/consumers";
import { basename, dirname, join } from "node:path";
import { identifyBytes, replaceCandidateCoreTitle } from "ostf-sdk-development";

const [sourcePath, title, name] = process.argv.slice(2);
if (!sourcePath || !title || !name || name !== basename(name) || !name.endsWith(".ostf")) {
  throw new Error("Usage: node rename-score.mjs SOURCE TITLE OUTPUT_FILENAME.ostf");
}
const limit = 1024 * 1024;
const source = await buffer(createReadStream(sourcePath, { end: limit }));
const revised = await replaceCandidateCoreTitle(source, await identifyBytes(source, limit), title, limit);
await writeFile(join(dirname(sourcePath), name), revised.copyBytes(), { flag: "wx" });
