// Project writer and reader calls used by the draft reference preservation test.
import { readFile } from "node:fs/promises";
import { sdkModule } from "./reference-sdk.mjs";

const sdk = await import(sdkModule("index.js"));

const [operation, path, value] = process.argv.slice(2);
const limit = 1_000_000;
const limits = { maxArchiveBytes: limit, maxExpandedBytes: limit, maxMembers: 64 };
const source = await readFile(path);

try {
  if (operation === "read-member") {
    const project = await sdk.openProject(source, limits);
    if (!project.opaqueDocumentPaths.includes(value)) throw new Error("Expected an opaque package document.");
    process.stdout.write(project.readMember(value).copyBytes());
  } else if (operation === "replace-title") {
    const output = path.endsWith(".ostfp")
      ? (await sdk.replaceCandidateScoreTitle(source, limits, value)).output
      : await sdk.replaceCandidateCoreTitle(source, await sdk.ByteSequence.capture(source, limit).identify(), value, limit);
    process.stdout.write(output.copyBytes());
  } else {
    throw new Error("Unknown fixture operation.");
  }
} catch (error) {
  if (!(error instanceof sdk.SdkError)) throw error;
  process.stderr.write(error.diagnostic.code + "\n");
  process.exitCode = 1;
}
