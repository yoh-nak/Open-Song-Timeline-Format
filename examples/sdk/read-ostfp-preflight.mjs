// SPDX-License-Identifier: MIT
import { execFile } from "node:child_process";
import { createHash } from "node:crypto";
import { createReadStream } from "node:fs";
import { fileURLToPath } from "node:url";
import { parseArgs, promisify } from "node:util";
import { sdkModule } from "./tools-editing/reference-sdk.mjs";

const { preflightEditionOstfp } = await import(sdkModule("validation-entry.js"));
const run = promisify(execFile);
const replayScript = fileURLToPath(new URL("./replay-sidechain-daw-captures.py", import.meta.url));
const policies = ["replay", "zero-callback-activity"];

async function readLimited(path, limit) {
  const chunks = [];
  for await (const chunk of createReadStream(path, { end: limit })) chunks.push(chunk);
  return Buffer.concat(chunks);
}

function refuseInput(code, targetId, pointer, cause, assessmentWithoutSuppliedAssets) {
  const result = { status: "host-input-refused", findings: [{ code, targetId, pointer, cause }] };
  if (assessmentWithoutSuppliedAssets !== undefined) result.assessmentWithoutSuppliedAssets = assessmentWithoutSuppliedAssets;
  console.log(JSON.stringify(result));
  process.exit(1);
}

function finding(code, pointer, cause) {
  return { code, targetId: "sidechain", pointer, cause };
}

async function sustainedReplay(source, capture, nativeReport, python, project, graphId) {
  const archive = { sha256: createHash("sha256").update(source).digest("hex"), byteLength: source.length };
  try {
    const extra = graphId === undefined ? [] : ["--saved-graph", project, graphId];
    const { stdout } = await run(python, ["-B", replayScript, capture, nativeReport, "--sustained", "--json-errors", ...extra], {
      encoding: "utf8", timeout: 30_000, maxBuffer: 4 * 1024 * 1024, windowsHide: true,
    });
    const evidence = JSON.parse(stdout);
    const runs = evidence.comparison.runs;
    const identityMatches = value => value.sha256 === archive.sha256 && value.byteLength === archive.byteLength;
    if (graphId !== undefined ? !identityMatches(evidence.savedGraph.graphProject)
                              : runs.some(row => !identityMatches(row.sourceArchive))) {
      throw new Error("The capture source OSTFP differs from the project being opened.");
    }
    const hosts = Object.fromEntries(["primary", "peer"].map((label, index) => {
      const row = runs[index];
      return [label, { host: evidence.hosts[label], pcm: row.playback, callbackTiming: row.callbackPeriodBudget,
                       callbackActivity: row.wholeCallbackActivity }];
    }));
    return {
      status: "replayed-retained-captures", scope: evidence.scope,
      projectBindingScope: graphId === undefined ? "exact-source-archive-projection" : "saved-graph-and-projected-inputs",
      ...(graphId === undefined ? {} : { savedGraph: evidence.savedGraph }), hostIdentityScope: evidence.hostIdentityScope,
      sourceArchive: archive, sampleRateHz: runs[0].playback.sampleRateHz, frames: runs[0].playback.frames,
      fixtureRepeatCount: runs[0].fixtureRepeatCount, strictCallbackActivity: evidence.strictCallbackActivity, hosts,
    };
  } catch (error) {
    const raw = error.stderr?.trim() || error.message;
    let detail;
    try {
      detail = JSON.parse(raw);
    } catch {
      detail = { cause: raw };
    }
    const diagnostic = finding("sustained-sidechain-evidence-mismatch", "/sustainedSidechainReplay",
                               (typeof detail?.cause === "string" ? detail.cause : raw).slice(0, 1200));
    if (typeof detail?.detailCode === "string") {
      Object.assign(diagnostic, { detailCode: detail.detailCode, detailPointer: detail.detailPointer });
    }
    return { status: "refused", findings: [{ ...diagnostic, targetId: graphId ?? "sidechain" }] };
  }
}

function withSustainedPolicy(opening, replay, policy, targetId = "sidechain") {
  const result = { ...opening, sustainedSidechainReplay: replay };
  if (!policy) return result;
  let status = replay.status;
  let findings = [];
  if (opening.operations.read.status === "blocked") {
    status = "blocked";
    findings.push({ ...finding("edition-unreadable", "/operations/read", "The receiving project cannot be read."),
                    targetId });
  } else if (status === "refused") {
    status = "blocked";
    findings = replay.findings;
  } else if (status === "not-supplied") {
    status = "requires-check";
    findings.push(finding("sustained-sidechain-evidence-unavailable", "/sustainedSidechainReplay",
                          "Supply the retained pair and native report."));
  } else if (policy === "zero-callback-activity" && replay.strictCallbackActivity.status === "refused") {
    status = "blocked";
    for (const [label, outcome] of Object.entries(replay.strictCallbackActivity.hosts)) {
      if (outcome !== "unmet") continue;
      const location = `/sustainedSidechainReplay/hosts/${label}/callbackActivity`;
      const diagnostic = finding("sustained-sidechain-callback-activity-observed", location,
                                 "The retained capture recorded resource activity during a callback window.");
      const firstCallback = replay.hosts[label].callbackActivity.activeSpans?.[0];
      if (firstCallback) Object.assign(diagnostic, { detailPointer: `${location}/activeSpans/0`, firstCallback });
      findings.push(diagnostic);
    }
  }
  const operations = { ...opening.operations };
  if (status === "blocked" && operations.realTime?.status !== "blocked") {
    operations.realTime = { status, reason: findings[0].code };
  } else if (!["blocked", "requires-check"].includes(operations.realTime?.status)) {
    operations.realTime = { status: "requires-check", reason: status === "requires-check"
      ? "sustained-sidechain-evidence-unavailable" : "requested-host-callback-unverified" };
  }
  return { ...result, operations, sustainedSidechainRequirement: { status, policy, findings } };
}

const { values, positionals } = parseArgs({
  allowPositionals: true,
  options: {
    "expected-archive-sha256": { type: "string" },
    "score-overview": { type: "boolean" },
    asset: { type: "string", multiple: true },
    "sustained-sidechain-capture": { type: "string" },
    "sustained-sidechain-native-report": { type: "string" },
    "require-sustained-sidechain": { type: "string" },
    "sustained-sidechain-graph": { type: "string" },
    python: { type: "string" },
  },
});
const [project] = positionals;
if (positionals.length !== 1) throw new Error("Pass the path to a project to assess.");
const expectedSha256 = values["expected-archive-sha256"];
const assetPaths = new Map();
for (const value of values.asset ?? []) {
  const delimiter = value.indexOf("=");
  const id = value.slice(0, delimiter);
  if (delimiter <= 0 || delimiter === value.length - 1 || assetPaths.has(id)) {
    throw new Error("Pass one --asset ID=FILE per Manifest asset ID.");
  }
  assetPaths.set(id, value.slice(delimiter + 1));
}
if ((expectedSha256 !== undefined || assetPaths.size) && !/^[a-f0-9]{64}$/u.test(expectedSha256 ?? "")) {
  throw new Error("Supply --expected-archive-sha256 from the earlier assessment.");
}
const capture = values["sustained-sidechain-capture"];
const nativeReport = values["sustained-sidechain-native-report"];
const policy = values["require-sustained-sidechain"];
const graphId = values["sustained-sidechain-graph"];
if (graphId !== undefined && !capture) throw new Error("A saved graph requires the capture and native report.");
if (policy !== undefined && !policies.includes(policy)) throw new Error("Choose replay or zero-callback-activity.");
if ([capture, nativeReport, values.python].some(value => value !== undefined)) {
  if (!capture || !nativeReport || !values.python) {
    throw new Error("Supply the capture, native report and trusted Python executable together.");
  }
}
const limits = { maxArchiveBytes: 2_000_000, maxExpandedBytes: 2_000_000, maxMembers: 32 };
const source = await readLimited(project, limits.maxArchiveBytes);
if (expectedSha256 !== undefined && source.length <= limits.maxArchiveBytes &&
    createHash("sha256").update(source).digest("hex") !== expectedSha256) {
  refuseInput("SDK.STALE_ARTIFACT", "archive", "/originalIdentity/sha256",
              "The archive changed since the previous assessment.");
}
const options = { includeScoreOverview: values["score-overview"] === true };
const assets = new Map();
if (source.length <= limits.maxArchiveBytes) {
  async function refuseAsset(code, id, pointer, cause) {
    const assessment = await preflightEditionOstfp(source, limits, undefined, options);
    refuseInput(code, id, pointer, cause, assessment);
  }
  let remaining = limits.maxExpandedBytes;
  for (const [id, assetPath] of assetPaths) {
    const pointer = `/suppliedAssets/${assets.size}`;
    if (assets.size === limits.maxMembers) {
      await refuseAsset("SDK.RESOURCE_LIMIT", id, pointer, "The host-supplied files exceed the assessment limits.");
    }
    let bytes;
    try {
      bytes = await readLimited(assetPath, remaining);
    } catch {
      await refuseAsset("SDK.UNRESOLVED_RESOURCE", id, pointer, "The host-supplied file could not be read.");
    }
    if (bytes.length > remaining) {
      await refuseAsset("SDK.RESOURCE_LIMIT", id, pointer, "The host-supplied files exceed the assessment limits.");
    }
    remaining -= bytes.length;
    assets.set(id, bytes);
  }
}
const opening = await preflightEditionOstfp(source, limits, assets, options);
let result = opening;
if (capture || policy) {
  let replay = { status: "not-supplied" };
  if (capture) {
    replay = opening.operations.read.status === "blocked"
      ? { status: "not-checked", reason: "edition-unreadable" }
      : await sustainedReplay(source, capture, nativeReport, values.python, project, graphId);
  }
  result = withSustainedPolicy(opening, replay, policy, graphId);
}
console.log(JSON.stringify(result, null, 2));
