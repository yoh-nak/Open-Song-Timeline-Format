// SPDX-License-Identifier: MIT
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { join, resolve } from "node:path";
import { pathToFileURL } from "node:url";

const directory = process.argv[2];
if (!directory) throw new Error("Pass the fixture directory created by check-midi-entry.py.");
const installed = process.env.OSTF_TEST_INSTALLED_NPM;
const sdk = await import(installed
  ? pathToFileURL(resolve(installed, "dist/index.js"))
  : new URL("../../sdk/typescript/dist/index.js", import.meta.url));
const vectors = JSON.parse(await readFile(new URL("midi-entry-vectors.json", import.meta.url)));
const previous = JSON.parse(await readFile(join(directory, "report.json"), "utf8"));
const limits = { maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 8 };

const cases = [];
for (const vector of vectors.cases) {
  const archive = await readFile(join(directory, `${vector.id}.ostfp`));
  const project = await sdk.inspectEditionOstfp(archive, limits);
  assert.deepEqual(Buffer.from(project.original.copyBytes()), archive);
  const entry = project.inspectVisitPlayback("excerpt", "entry", 0, 1000).fixedEvents;
  const program = entry.midiEntryOrder.find(row => row.event.eventId === "select-program");
  assert.ok(program);
  assert.ok(entry.midiEntryPrograms.length <= 1);
  const [selection] = entry.midiEntryPrograms;
  const bank = selection ? [selection.bankMsb, selection.bankLsb] : null;
  const status = selection?.status ?? program.orderStatus;
  const earlierIds = entry.midiEntryWarnings.map(row => row.eventId);
  assert.equal(program.event.sourceEntryTick, vectors.sourceTick);
  if (selection) assert.deepEqual(selection.program, program);
  const messages = [];
  let delivery = status;
  let umpDelivery = status;
  let umpWords = [];
  if (status === "explicit") {
    assert.equal(program.event.busId, vectors.busId);
    assert.equal(program.event.effectiveChannel, vectors.channel);
    delivery = "host-route-unavailable";
    umpDelivery = "ump-route-unavailable";
    const channelIndex = program.event.effectiveChannel - 1;
    if (vector.hostRoute !== false) {
      messages.push([0xB0 | channelIndex, 0, bank[0]],
        [0xB0 | channelIndex, 32, bank[1]], [0xC0 | channelIndex, program.value]);
      delivery = "prepared";
      if (vector.midi2Route !== false) {
        const header = 0x40C00001 | (vectors.umpGroup << 24) | (channelIndex << 16);
        const data = (program.value << 24) | (bank[0] << 8) | bank[1];
        umpWords = [header, data].map(word => word.toString(16).toUpperCase().padStart(8, "0"));
        umpDelivery = "prepared";
      }
    }
  }
  assert.deepEqual({ status, bank, earlierIds, delivery, messages, umpDelivery, umpWords }, {
    status: vector.status, bank: vector.bank, earlierIds: vector.earlierIds, delivery: vector.delivery,
    messages: vector.messages, umpDelivery: vector.umpDelivery, umpWords: vector.umpWords,
  });
  cases.push({ id: vector.id, eventId: program.event.eventId, status, bank,
    sourceTick: program.event.sourceEntryTick, busId: program.event.busId,
    channel: program.event.effectiveChannel, earlierIds, delivery, messages, umpDelivery, umpWords });
}
assert.deepEqual(cases, previous.cases);
console.log(JSON.stringify({ sdkVersion: sdk.SDK_VERSION, cases }));
