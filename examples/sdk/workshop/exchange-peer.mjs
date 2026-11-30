// Local transport for the two peers in exchange-pair.py. Each reply is an OSTF message.
import { readFile } from "node:fs/promises";
import { readFileSync } from "node:fs";
import {
  assembleEfficientBlob, ByteSequence, readBlobRange, restoreEfficientBlobChunk,
} from "ostf-sdk-development";

const limit = 65536;
async function runPeer() {
  const [operation, digest, length] = process.argv.slice(2);
  const input = readFileSync(0);
  if (operation === "reply") {
    const original = ByteSequence.capture(await readFile(new URL("song/variation.ostfp", import.meta.url)), limit);
    const identity = await original.identify();
    const replyId = JSON.parse(input.toString("utf8")).messageId + ".reply";
    const reply = await readBlobRange(input, replyId, request =>
      request.blob.sha256 === identity.sha256 && request.blob.byteLength === identity.byteLength ? original : null,
      { maxBlobBytes: limit, maxChunkBytes: limit, maxMessageBytes: limit });
    process.stdout.write(reply.copyBytes());
  } else if (operation === "assemble") {
    // The digest and size come from the selected project, independently of the replies.
    const identity = { sha256: digest, byteLength: Number(length) };
    const pairs = JSON.parse(input.toString("utf8"));
    const chunks = await Promise.all(pairs.map(([request, reply]) =>
      restoreEfficientBlobChunk(Buffer.from(request), Buffer.from(reply), limit, limit)));
    const result = await assembleEfficientBlob(identity, chunks, limit, 4);
    process.stdout.write(result.copyBytes());
  } else {
    throw new Error("Expected reply or assemble.");
  }
}

try {
  await runPeer();
} catch (error) {
  if (!error.diagnostic) throw error;
  console.error(error.diagnostic.code, error.message);
  process.exitCode = 1;
}
