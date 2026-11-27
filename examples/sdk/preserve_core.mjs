import { readFile, writeFile } from "node:fs/promises";
import { inspectCore, SdkError } from "../../sdk/typescript/dist/index.js";

const [input, output] = process.argv.slice(2);
if (!input || !output) {
  console.error("Usage: node examples/sdk/preserve_core.mjs INPUT.ostf OUTPUT.ostf");
  process.exitCode = 2;
} else {
  try {
    const core = inspectCore(await readFile(input), 16 * 1024 * 1024);
    await writeFile(output, core.original.copyBytes(), { flag: "wx" });
    console.log(JSON.stringify({ title: core.title, version: core.version, ppq: core.ppq }));
  } catch (error) {
    console.error(error instanceof SdkError ? error.diagnostic : error);
    process.exitCode = 1;
  }
}
