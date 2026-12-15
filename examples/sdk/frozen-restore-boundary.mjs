// SPDX-License-Identifier: MIT
// Control-side reference for JavaScript hosts. Publish the selected ticket to the audio callback separately.

const hashes = ["archiveSha256", "reviewSha256", "stateSha256", "waveSha256"];
const ids = ["channelId", "rendererKind", "rendererId", "routeId"];
const counters = ["generation", "sampleRateHz", "boundaryFrame"];
const integerTokens = new Set([...counters, "readyFrame"]);
const fields = ["format", ...hashes, ...ids, ...counters];

function exactKeys(value, names) {
  return value !== null && typeof value === "object" && !Array.isArray(value) &&
    Object.keys(value).length === names.length && names.every((name) => Object.hasOwn(value, name));
}

function digest(value) {
  return typeof value === "string" && value.length === 64 && /^[0-9a-f]+$/.test(value);
}

function counter(value) {
  return Number.isSafeInteger(value) && value >= 0;
}

function validBinding(value) {
  return exactKeys(value, fields) && value.format === "OSTF-FrozenRestoreBoundary-1" &&
    hashes.every((key) => digest(value[key])) &&
    ids.every((key) => typeof value[key] === "string" && /[^\p{White_Space}\u001c-\u001f]/u.test(value[key])) &&
    counters.every((key) => counter(value[key])) && value.sampleRateHz > 0;
}

// Keep wire counters as JSON integer tokens. Number alone cannot distinguish 1 from 1.0 or 1e0.
export function parseFrozenBoundaryJson(text) {
  return JSON.parse(text, (key, value, context) => {
    if (!integerTokens.has(key) || typeof value !== "number") return value;
    if (typeof context?.source !== "string") throw new TypeError("Boundary JSON replay needs JSON.parse source tokens.");
    return /^-?(0|[1-9][0-9]*)$/.test(context.source) ? value : null;
  });
}

const bindingChecks = [
  [["archiveSha256", "reviewSha256"], "wrong-project", "The source belongs to another reviewed project."],
  [["channelId", "rendererKind", "rendererId"], "wrong-target", "The source belongs to another channel or renderer."],
  [["routeId"], "wrong-transport-route", "The source belongs to another playback activation."],
  [["generation"], "wrong-transport-generation", "The source belongs to another transport generation."],
  [["sampleRateHz", "boundaryFrame"], "wrong-playback-boundary", "The source uses another frame clock or boundary."],
  [["stateSha256", "waveSha256"], "wrong-asset-binding", "The source belongs to different approved bytes."],
];

function admit(binding, source, native) {
  const root = native ? "/prepared" : "/retained";
  const identity = native ? "readbackSha256" : "verifiedWaveSha256";
  const expected = native ? "stateSha256" : "waveSha256";
  const format = native ? "OSTF-FrozenNativeReady-1" : "OSTF-FrozenRetainedSource-1";
  const fail = (code, suffix, cause) => ({ code, pointer: root + suffix, targetId: binding.channelId, cause });
  if (source === null) return fail("source-unavailable", "", "No source was published for the boundary.");
  const keys = native ? ["format", "binding", identity, "readyFrame"] : ["format", "binding", identity];
  if (!exactKeys(source, keys) || source.format !== format || !digest(source[identity]) ||
      (native && !counter(source.readyFrame))) {
    return fail("invalid-source-receipt", "", "The receipt fields or their types are invalid.");
  }
  if (!validBinding(source.binding)) {
    return fail("invalid-source-receipt", "/binding", "The receipt binding is invalid.");
  }
  for (const [names, code, cause] of bindingChecks) {
    for (const key of names) {
      if (source.binding[key] !== binding[key]) return fail(code, "/binding/" + key, cause);
    }
  }
  if (source[identity] !== binding[expected]) {
    return fail("source-identity-mismatch", "/" + identity, "The observed bytes differ from the approved source.");
  }
  if (native && source.readyFrame >= binding.boundaryFrame) {
    return fail("restore-ready-too-late", "/readyFrame", "Readiness was observed at or after this boundary.");
  }
  return null;
}

export function selectFrozenSource(binding, retained = null, prepared = null) {
  if (!validBinding(binding)) throw new TypeError("Invalid frozen boundary binding.");
  const native = admit(binding, prepared, true);
  const fallback = admit(binding, retained, false);
  let selectedSource = "silence";
  if (native === null) selectedSource = "native";
  else if (fallback === null) selectedSource = "retained";
  return { selectedSource, diagnostics: [native, fallback].filter((value) => value !== null) };
}
