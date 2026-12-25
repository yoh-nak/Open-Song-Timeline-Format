// One owner per offline mix. Issue the ID before dispatching work to a renderer.
import assert from "node:assert/strict";
import {createHash, randomUUID} from "node:crypto";
import {isDeepStrictEqual} from "node:util";
import {validateResources} from "./preview_resources.mjs";
import {createPreviewCache} from "./preview_window.mjs";

export function createPreviewHost({reuse = false} = {}) {
  const update = createPreviewCache();
  let pending, accepted;

  function begin(scoreBytes, singers, rate, resources) {
    assert.ok(Buffer.isBuffer(scoreBytes) && scoreBytes.length > 0);
    assert.ok([24000, 44100, 48000, 96000].includes(rate));
    assert.ok(singers && typeof singers === "object" && !Array.isArray(singers));
    const tracks = Object.entries(singers);
    assert.ok(tracks.length > 0 && tracks.length <= 8 &&
              tracks.every(([id, voice]) => id && typeof voice === "string" && voice.trim() &&
                (resources !== undefined || ["warm", "bright"].includes(voice))));
    if (resources !== undefined) validateResources(resources, singers);
    const sourceSha256 = createHash("sha256").update(scoreBytes).digest("hex");
    pending = {requestId: randomUUID(), sourceSha256, singers: Object.fromEntries(tracks), rate,
               resources:structuredClone(resources)};
    return pending.requestId;
  }

  function cancel(requestId) {
    if (!pending || pending.requestId !== requestId) return false;
    pending = undefined;
    return true;
  }

  // Run on the host's serialized completion loop with trusted JSON reports.
  // A failed check leaves the most recent request retryable and the mix intact.
  function accept(path, report) {
    if (!pending || pending.requestId !== report.requestId) return null;
    assert.equal(report.sourceSha256, pending.sourceSha256, "score mismatch");
    assert.deepEqual(report.singers, pending.singers, "singer mismatch");
    if (pending.resources !== undefined) {
      assert.deepEqual(report.renderProfile, pending.resources.renderProfile, "render profile mismatch");
      assert.deepEqual(report.singerBindings, pending.resources.singerBindings, "singer binding mismatch");
    } else {
      assert.ok(!Object.hasOwn(report, "renderProfile") && !Object.hasOwn(report, "singerBindings"),
                "unexpected resource binding");
    }
    const snapshot = reuse ? structuredClone(report) : undefined;
    const result = update(path, report, pending.rate);
    accepted = snapshot;
    result.requestId = pending.requestId;
    pending = undefined;
    return result;
  }

  // Opt in only for the fixed renderer and controls used by preview_runner.
  function replay(requestId) {
    if (!accepted || !pending || pending.requestId !== requestId ||
        pending.sourceSha256 !== accepted.sourceSha256 ||
        !isDeepStrictEqual(pending.resources?.renderProfile, accepted.renderProfile) ||
        !isDeepStrictEqual(pending.resources?.singerBindings, accepted.singerBindings) ||
        JSON.stringify(Object.entries(pending.singers)) !== JSON.stringify(Object.entries(accepted.singers)))
      return null;
    const result = update.replay(pending.rate);
    result.requestId = requestId;
    result.sourceReport = structuredClone(accepted);
    pending = undefined;
    return result;
  }

  return {begin, cancel, accept, replay};
}
