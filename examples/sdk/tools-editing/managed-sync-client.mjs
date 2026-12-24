import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { sdkModule } from "./reference-sdk.mjs";

const { ByteSequence } = await import(sdkModule("index.js"));
const { ProjectSyncClient } = await import(sdkModule("tools-entry.js"));
const { replies, notice } = JSON.parse(readFileSync(0, "utf8"));
const [initial, edit, undo, broad, narrow, latest] = replies.map(reply => ({
  ...reply, view: ByteSequence.capture(Uint8Array.from(reply.view), 1_000_000),
}));
const client = new ProjectSyncClient(initial);
assert.equal(client.notify(notice), true);
assert.equal(client.notify(notice), false);
assert.equal(client.accept(edit), false);
assert.equal(client.accept(undo), true);
assert.equal(client.accept(edit), false);
assert.deepEqual(client.snapshot.view.copyBytes(), initial.view.copyBytes());
const restricted = new ProjectSyncClient(narrow);
assert.equal(restricted.accept(broad), false);
assert.equal(restricted.notify(latest), true);
assert.equal(restricted.accept(latest), true);
assert.deepEqual(restricted.snapshot.view.copyBytes(), narrow.view.copyBytes());
