// Playback only. No external singer, command or path is read from the project.
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { closeSync, fstatSync, openSync, readFileSync, readSync } from "node:fs";
import { openProject } from "../../../sdk/typescript/dist/index.js";

const hash = b => createHash("sha256").update(b).digest("hex");
const request = JSON.parse(readFileSync(0, "utf8"));
const file = process.argv[2];
// Check and read the same open file. Never follow a second path lookup
// or allocate beyond the cap if the archive grows during the read.
function snapshot(path) {
  const fd = openSync(path, "r");
  try {
    const stat = fstatSync(fd);
    assert.ok(stat.isFile() && stat.size <= 4_000_000);
    const bytes = Buffer.alloc(stat.size);
    for (let offset = 0; offset < bytes.length;) {
      const n = readSync(fd, bytes, offset, bytes.length - offset, null);
      assert.ok(n > 0, "truncated archive");
      offset += n;
    }
    assert.equal(readSync(fd, Buffer.alloc(1), 0, 1, null), 0, "archive grew");
    return bytes;
  } finally {
    closeSync(fd);
  }
}
const bytes = snapshot(file);
assert.equal(hash(bytes), request.approved);
const project = await openProject(bytes, {
  maxArchiveBytes: 4_000_000, maxExpandedBytes: 4_000_000, maxMembers: 23
});
const read = name => Buffer.from(project.readMember(name).copyBytes());
const manifest = JSON.parse(read("manifest.json"));
assert.equal(manifest.projectId, "offline-cast");
assert.equal(manifest.score.path, "score.ostf");
assert.equal(hash(read("score.ostf")), request.score);
assert.equal(manifest.score.sha256, request.score);
function asset(key, ext = "json") {
  const rows = manifest.assets.filter(a => a.id === key);
  assert.equal(rows.length, 1);
  const [row] = rows;
  assert.equal(row.path, `assets/${key}.${ext}`);
  const data = read(row.path);
  assert.equal(row.sizeBytes, data.length);
  assert.equal(row.sha256, hash(data));
  return data;
}
const cast = asset("cast");
assert.equal(hash(cast), request.cast);
assert.equal(JSON.parse(cast).sourceSha256, request.score);
const editHash = hash(asset("edits"));
assert.ok(editHash === request.edits || editHash === request.profileEdits,
  "stored edits or render profile mismatch");
const { startFrame, frameCount, rateHz, channels, format, stems } = JSON.parse(asset("clock"));
const { start, end } = request;
assert.ok([startFrame, frameCount, start, end, startFrame + frameCount].every(Number.isSafeInteger));
assert.ok(0 <= startFrame && startFrame <= start && start < end && end <= startFrame + frameCount);
assert.deepEqual([rateHz, channels, format], [48000, 1, "s16le"]);
function samples(key, frames) {
  const wav = asset(key, "wav");
  assert.equal(wav.length, 44 + 2 * frames);
  assert.equal(wav.toString("hex", 0, 4), "52494646");
  assert.equal(wav.readUInt32LE(4), wav.length - 8);
  assert.equal(wav.toString("hex", 8, 40), "57415645666d7420100000000100010080bb0000007701000200100064617461");
  assert.equal(wav.readUInt32LE(40), wav.length - 44);
  return wav;
}
const mix = samples("mix", frameCount);
const wanted = request.voiceId ?? null;
let selected = mix, bundle;
if (stems !== undefined) {
  const ids = Object.keys(JSON.parse(cast).voices)
    .sort((a, b) => Buffer.compare(Buffer.from(a), Buffer.from(b)));
  assert.ok(Array.isArray(stems) && stems.length === ids.length && ids.length > 0 && ids.length <= 16);
  const tracks = stems.map(({voiceId, frameCount: frames, wavSha256}, i) => {
    assert.equal(voiceId, ids[i]);
    assert.ok(Number.isSafeInteger(frames) && frames > 0 && frames <= frameCount);
    const wav = samples(`stem.${i}`, frames);
    assert.equal(hash(wav), wavSha256);
    return wav;
  });
  assert.ok(tracks.some(track => track.length === mix.length));
  // Python's // rounds negative sums down. Shorter tails contribute zero.
  for (let offset = 44; offset < mix.length; offset += 2) {
    let sum = 0;
    for (const track of tracks) if (offset < track.length) sum += track.readInt16LE(offset);
    assert.equal(Math.floor(sum / tracks.length), mix.readInt16LE(offset));
  }
  if (request.hybrid === true) {
    assert.equal(wanted, null);
    bundle = {startFrame, frameCount, stems: stems.map((stem, i) => ({
      ...stem, audio: tracks[i].subarray(44).toString("base64")
    }))};
  }
  if (wanted !== null) {
    assert.ok(ids.includes(wanted));
    selected = tracks[ids.indexOf(wanted)];
  }
} else {
  assert.notEqual(request.hybrid, true);
  assert.equal(wanted, null, "no isolated stems in this project");
}
const output = Buffer.alloc(2 * (end - start));
selected.subarray(44 + 2*(start-startFrame), 44 + 2*(end-startFrame)).copy(output);
process.stdout.write(bundle ? JSON.stringify(bundle) : output);
