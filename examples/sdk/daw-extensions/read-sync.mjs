import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import {
  ByteSequence, ProjectSyncClient, ProjectSyncHost, readCoreLyricWindow,
} from "../../../sdk/typescript/dist/index.js";

const maxBytes = 65536;
const start = 4800;
const end = 6720;
const source = new URL("../lyric-window/chorus.ostf", import.meta.url);
const originalBytes = await readFile(source);
const original = JSON.parse(originalBytes);
const capture = data => ByteSequence.capture(Buffer.from(JSON.stringify(data)), maxBytes);
const decode = bytes => JSON.parse(Buffer.from(bytes.copyBytes()));

function views(score) {
  const lyric = readCoreLyricWindow(
    Buffer.from(JSON.stringify(score)), "lead", start, end, maxBytes, 2000,
  );
  const clock = { unit: "sourceTick", ppq: score.ppq, start, end };
  return new Map([
    ["vocal", capture({
      clock, trackId: "lead", notes: lyric.notes, alignments: lyric.alignments, unitText: lyric.unitText,
    })],
    ["sections", capture({
      clock,
      sections: score.timeline.sections
        .filter(section => section.start < end && section.start + section.duration > start)
        .map(({ id, start, duration }) => ({ id, start, duration })),
    })],
  ]);
}

function refresh(host, client) {
  const request = client.readRequest();
  const reply = host.read(request.subscriptionId, request.projectRevision);
  assert.equal(client.accept(reply), true);
  return decode(client.snapshot.view);
}

// Work on an imported copy without changing the source or attaching to the host.
const imported = structuredClone(original);
imported.lyrics.units[0].text = "Oh";
imported.lyrics.phrases[0].text = "Oh";
assert.equal(decode(views(imported).get("vocal")).unitText["syllable.ah"], "Oh");

const host = new ProjectSyncHost("open-song", views(original));
const otherProject = new ProjectSyncHost("other-open-song", views(original));
const vocalInitial = host.subscribe("vocal");
const effectInitial = host.subscribe("sections");
const otherInitial = otherProject.subscribe("sections");
const vocal = new ProjectSyncClient(vocalInitial);
const effect = new ProjectSyncClient(effectInitial);
const vocalBefore = decode(vocalInitial.view);
const effectBefore = decode(effectInitial.view);
assert.equal(vocalBefore.unitText["syllable.ah"], "Ah");
assert.deepEqual(vocalBefore.notes.map(note => note.id), ["lead.f", "lead.e"]);
assert.equal(effectBefore.sections[0].duration, 3840);
assert.deepEqual(Object.keys(effectBefore).sort(), ["clock", "sections"]);
assert.deepEqual(Object.keys(vocalBefore).sort(), ["alignments", "clock", "notes", "trackId", "unitText"]);

const edited = structuredClone(imported);
edited.timeline.sections[1].duration = 1920;
assert.equal(host.publishCommitted(1, views(edited)), 2);
assert.equal(otherProject.notice(otherInitial.subscriptionId, 1), undefined);
assert.equal(effect.notify(host.notice(effectInitial.subscriptionId, 1)), true);
assert.equal(vocal.notify(host.notice(vocalInitial.subscriptionId, 1)), true);
assert.equal(vocal.snapshot, undefined);
assert.equal(effect.snapshot, undefined);
assert.equal(vocal.accept(host.read(effectInitial.subscriptionId, 2)), false);
assert.equal(refresh(host, vocal).unitText["syllable.ah"], "Oh");
assert.deepEqual(refresh(host, effect).sections, [{ id: "lite.section.2", start: 3840, duration: 1920 }]);
const delayed = vocal.snapshot;

assert.equal(host.publishCommitted(2, views(original)), 3);
assert.equal(vocal.notify(host.notice(vocalInitial.subscriptionId, 2)), true);
assert.equal(effect.notify(host.notice(effectInitial.subscriptionId, 2)), true);
assert.equal(vocal.accept(delayed), false);
assert.deepEqual(refresh(host, vocal), vocalBefore);
assert.deepEqual(refresh(host, effect), effectBefore);

// Revocation also requires the subscriber to discard its current view.
host.unsubscribe(vocalInitial.subscriptionId);
vocal.disconnect();
assert.throws(() => host.read(vocalInitial.subscriptionId, 3), /subscription is not active/i);
assert.equal(vocal.accept(delayed), false);
assert.equal(vocal.snapshot, undefined);
const replacement = host.subscribe("sections");
const reconnected = new ProjectSyncClient(replacement);
assert.equal(reconnected.accept(delayed), false);
assert.deepEqual(decode(reconnected.snapshot.view), effectBefore);
const removed = structuredClone(original);
removed.timeline.sections.pop();
assert.equal(host.publishCommitted(3, views(removed)), 4);
assert.equal(reconnected.notify(host.notice(replacement.subscriptionId, 3)), true);
assert.deepEqual(refresh(host, reconnected).sections, []);
assert.throws(() => host.read(vocalInitial.subscriptionId, 4), /subscription is not active/i);
assert.deepEqual(await readFile(source), originalBytes);
console.log("PASS: import isolation, scoped views, commit/Undo, stale reply, revocation and empty view");
