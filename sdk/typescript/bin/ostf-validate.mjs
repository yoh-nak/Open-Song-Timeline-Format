#!/usr/bin/env node
import { limits, readBounded } from "./cli-input.mjs";
import { ByteSequence, validateCandidateCoreTakeGroups, inspectEditionOstfp, inspectEditionGenerationContext, validateReproducibilityGraph, inspectNativeOstfpCandidate, inspectOstfp, inspectOstfpHostInventory, inspectScorePerformancePlanRoute, SdkError, validateCoreInterchange, validateCoreResourceStructure, validateCoreSongReferences,
  validateCoreSpecialTrackReferences, validateCoreTakeGroups, validateCoreVocalReferences, validateCandidateAudioModel, validateOstfpAudioModel, validateCandidateAudioTakeGroups, validateOstfpAudioTakeGroups, validateOstfp, verifyPackagedPcmAudit } from "../dist/index.js";
import { parseJson } from "../dist/json.js";
import { readZip } from "../dist/zip.js";
import { inspectCoreTakeGroups } from "../dist/validation.js";

const usage = "Usage: ostf-validate FILE.ostfp | ostf-validate --core FILE.ostf\n"
  + "       ostf-validate --auto FILE.ostfp\n"
  + "       ostf-validate --auto-core FILE.ostf\n"
  + "       ostf-validate --candidate FILE.ostfp\n"
  + "       ostf-validate --candidate-inventory FILE.ostfp\n"
  + "       ostf-validate --candidate-core FILE.ostf\n"
  + "       ostf-validate --audio-model --auto FILE.ostfp\n"
  + "       ostf-validate --audio-take-groups --auto FILE.ostfp\n"
  + "       ostf-validate --prepared-session-route --auto FILE.ostfp\n"
  + "       ostf-validate --performance-plan PLAN_ID (--auto-core FILE.ostf | --auto FILE.ostfp)\n"
  + "       ostf-validate --pcm-audit [--scope SCOPE] AUDIT.json PROFILE.json CLAIM_ID EVIDENCE_INDEX FILE.ostfp MEMBER [RESOURCE_ID LOCAL_FILE ...]\n"
  + "       SCOPE: direct or a comma-separated selection of dependencies,process,environment";

async function validatePcmAudit(args) {
  let evidenceScope = {};
  if (args[0] === "--scope") {
    const scope = args[1];
    const tokens = scope === "direct" ? [] : scope?.split(",");
    const names = new Set(tokens);
    if (!tokens || names.size !== tokens.length ||
        [...names].some(name => !["dependencies", "process", "environment"].includes(name))) {
      console.error(usage);
      return 2;
    }
    evidenceScope = {
      includeDependencies: names.has("dependencies"),
      includeProcessResources: names.has("process"),
      includeObservationEnvironmentResources: names.has("environment"),
    };
    args = args.slice(2);
  }
  const [auditPath, profilePath, claimId, indexText, packagePath, memberPath, ...pairs] = args;
  const index = Number(indexText);
  if (args.length < 6 || pairs.length % 2 || !/^(0|[1-9][0-9]*)$/u.test(indexText) || !Number.isSafeInteger(index)) {
    console.error(usage);
    return 2;
  }
  let stage = "input";
  try {
    const files = new Map();
    for (let i = 0; i < pairs.length; i += 2) {
      if (files.has(pairs[i])) throw new SdkError("SDK.INVALID_ARGUMENT", "Duplicate external resource ID.");
      files.set(pairs[i], pairs[i + 1]);
    }
    const audit = parseJson(await readBounded(auditPath), "round-trip");
    const profile = await readBounded(profilePath);
    const packageBytes = await readBounded(packagePath);
    const externalResources = new Map();
    let remaining = limits.maxExpandedBytes;
    for (const [id, path] of files) {
      const bytes = await readBounded(path, Math.min(limits.maxArchiveBytes, remaining));
      externalResources.set(id, bytes);
      remaining -= bytes.byteLength;
    }
    stage = "pcm-audit";
    const project = await inspectOstfp(packageBytes, limits);
    const auditVerification = await verifyPackagedPcmAudit(audit, profile, limits.maxArchiveBytes, claimId, index,
      project, memberPath, limits.maxArchiveBytes, limits.maxArchiveBytes, limits.maxExpandedBytes,
      { ...evidenceScope, externalResources });
    console.log(JSON.stringify({ reportVersion: 1, stage, diagnostics: [], error: null, auditVerification }));
    return 0;
  } catch (error) {
    if (stage !== "input" && !(error instanceof SdkError)) throw error;
    const diagnostic = error instanceof SdkError ? error.diagnostic : { code: "CLI.IO", message: "Could not read the input file." };
    console.log(JSON.stringify({ reportVersion: 1, stage, diagnostics: [], error: diagnostic }));
    return stage === "input" ? 2 : 1;
  }
}

function validateCore(source) {
  let stage = "core-resources";
  let diagnostics = [];
  try {
    diagnostics = validateCoreResourceStructure(source, limits.maxArchiveBytes).diagnostics
      .map(item => ({ ...item, memberPath: null }));
    stage = "core-song-references";
    validateCoreSongReferences(source, limits.maxArchiveBytes);
    if (!diagnostics.length) {
      stage = "take-groups";
      diagnostics = validateCoreTakeGroups(source, limits.maxArchiveBytes, 100000).diagnostics
        .map(({ pointer, code }) => ({ pointer, keyword: code, memberPath: null }));
    }
    if (!diagnostics.length) {
      stage = "special-tracks";
      validateCoreSpecialTrackReferences(source, limits.maxArchiveBytes);
      stage = "core-vocal-references";
      validateCoreVocalReferences(source, limits.maxArchiveBytes);
      stage = "interchange";
      diagnostics = validateCoreInterchange(source, limits.maxArchiveBytes).deferredTargets
        .map(pointer => ({ memberPath: null, pointer, keyword: "requires-production-context" }));
    }
    return { stage, diagnostics, error: null };
  } catch (error) {
    if (!(error instanceof SdkError)) throw error;
    return { stage, diagnostics, error: error.diagnostic };
  }
}

export async function main(args) {
  if (args.length === 1 && ["-h", "--help"].includes(args[0])) {
    console.log(usage);
    return 0;
  }
  if (args[0] === "--pcm-audit") return validatePcmAudit(args.slice(1));
  const preparedSession = args[0] === "--prepared-session-route";
  const audioModel = args[0] === "--audio-model";
  const audioTakeGroups = args[0] === "--audio-take-groups";
  if (preparedSession || audioModel || audioTakeGroups) {
    if (args.length !== 3 || args[1] !== "--auto") {
      console.error(usage);
      return 2;
    }
    args = args.slice(1);
  }
  let planId;
  if (args[0] === "--performance-plan") {
    if (args.length !== 4 || !args[1] || !["--auto", "--auto-core"].includes(args[2])) {
      console.error(usage);
      return 2;
    }
    planId = args[1];
    args = args.slice(2);
  }
  let core = args.length === 2 && args[0] === "--core";
  const auto = args.length === 2 && args[0] === "--auto";
  const autoCore = args.length === 2 && args[0] === "--auto-core";
  const candidateInventory = args.length === 2 && args[0] === "--candidate-inventory";
  let candidate = candidateInventory || (args.length === 2 && args[0] === "--candidate");
  let candidateCore = args.length === 2 && args[0] === "--candidate-core";
  if (!auto && !autoCore && !core && !candidate && !candidateCore &&
      (args.length !== 1 || ["--auto", "--auto-core", "--core", "--candidate", "--candidate-core", "--candidate-inventory"].includes(args[0]))) {
    console.error(usage);
    return 2;
  }
  let source;
  try {
    source = await readBounded(args[auto || autoCore || core || candidate || candidateCore ? 1 : 0]);
  } catch (error) {
    const diagnostic = error instanceof SdkError ? error.diagnostic
      : { code: "CLI.IO", message: "Could not read the input file." };
    console.log(JSON.stringify({ reportVersion: 1, stage: "input", diagnostics: [], error: diagnostic }));
    return 2;
  }
  if (auto || autoCore) {
    try {
      if (autoCore) {
        const score = parseJson(source);
        if (score?.format !== "OSTF" || !["5.4.0", "6.0.0"].includes(score.version)) {
          throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected an OSTF Core 5.4.0 or 6.0.0 Score.");
        }
        core = score.version === "5.4.0";
        candidateCore = !core;
      } else {
        const members = await readZip(ByteSequence.capture(source, limits.maxArchiveBytes), limits);
        const manifest = parseJson(members.get("manifest.json").copyBytes());
        if (manifest?.packageFormat !== "OSTFP" || !["1.4.0", "2.0.0"].includes(manifest.packageVersion)) {
          throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected an OSTFP 1.4.0 or 2.0.0 Manifest.");
        }
        candidate = manifest.packageVersion === "2.0.0";
      }
    } catch (error) {
      if (!(error instanceof SdkError)) throw error;
      console.log(JSON.stringify({ reportVersion: 1, stage: "format-detection", diagnostics: [], error: error.diagnostic }));
      return 1;
    }
  }
  if (audioModel) {
    const report = { reportVersion: 1, stage: "audio-model", diagnostics: [] };
    try {
      const audit = await (candidate ? validateCandidateAudioModel : validateOstfpAudioModel)(source, limits);
      console.log(JSON.stringify({ ...report, ...audit, error: null }));
      return audit.diagnostics.length ? 1 : 0;
    } catch (error) {
      if (!(error instanceof SdkError)) throw error;
      console.log(JSON.stringify({ ...report, error: error.diagnostic }));
      return 1;
    }
  }
  if (audioTakeGroups) {
    const report = { reportVersion: 1, stage: "audio-take-groups", diagnostics: [] };
    try {
      const audit = await (candidate ? validateCandidateAudioTakeGroups : validateOstfpAudioTakeGroups)(source, limits);
      console.log(JSON.stringify({ ...report, ...audit, error: null }));
      return audit.diagnostics.length ? 1 : 0;
    } catch (error) {
      if (!(error instanceof SdkError)) throw error;
      console.log(JSON.stringify({ ...report, error: error.diagnostic }));
      return 1;
    }
  }
  if (preparedSession) {
    const report = { reportVersion: 1, stage: "prepared-session-route", diagnostics: [] };
    try {
      const project = await (candidate ? inspectNativeOstfpCandidate : inspectOstfp)(source, limits);
      console.log(JSON.stringify({ ...report, error: null, preparedSessionRoute: project.inspectPreparedSessionRoute() }));
      return 0;
    } catch (error) {
      if (!(error instanceof SdkError)) throw error;
      console.log(JSON.stringify({ ...report, error: error.diagnostic }));
      return 1;
    }
  }
  if (planId !== undefined) {
    const report = { reportVersion: 1, stage: "performance-plan", diagnostics: [] };
    try {
      const performancePlan = autoCore ? inspectScorePerformancePlanRoute(source, limits.maxArchiveBytes, planId)
        : (await (candidate ? inspectEditionOstfp : inspectOstfp)(source, limits)).inspectPerformancePlanRoute(planId);
      console.log(JSON.stringify({ ...report, error: null, performancePlan }));
      return 0;
    } catch (error) {
      if (!(error instanceof SdkError)) throw error;
      console.log(JSON.stringify({ ...report, error: error.diagnostic }));
      return 1;
    }
  }
  if (candidate || candidateCore) {
    const report = { reportVersion: 1, stage: candidateCore ? "candidate-core" : "candidate-package", diagnostics: [] };
    try {
      if (candidateCore) {
        const { core: score, diagnostics } = validateCandidateCoreTakeGroups(source, limits.maxArchiveBytes, 100000);
        report.diagnostics = diagnostics.map(({ code, pointer }) => ({ memberPath: null, pointer, keyword: code }));
        console.log(JSON.stringify({ ...report, error: null, candidateCore: {
          version: score.version, ...await score.original.identify(),
        } }));
        return report.diagnostics.length ? 1 : 0;
      }
      const project = await inspectEditionOstfp(source, limits);
      report.diagnostics = inspectCoreTakeGroups(project.score, 100000).diagnostics
        .map(({ code, pointer }) => ({ memberPath: project.scorePath, pointer, keyword: code }));
      const candidatePackage = { packageVersion: "2.0.0", archive: await project.original.identify(),
        score: { path: project.scorePath, version: project.score.version, ...await project.score.original.identify() } };
      const manifest = parseJson(project.readMember("manifest.json").copyBytes());
      for (const doc of manifest.documents) {
        if (doc.role === "generation" && doc.family === "OSTF-Generative-Music") {
          const context = await inspectEditionGenerationContext(project, limits);
          report.diagnostics.push(...context.diagnostics.map(row => ({ memberPath: doc.path, pointer: row.pointer, keyword: row.code })));
        }
        if (doc.role === "reproducibility" && doc.family === "OSTF-Reproducibility") {
          const graph = validateReproducibilityGraph(project.readMember(doc.path).copyBytes(), limits.maxExpandedBytes, 32);
          report.diagnostics.push(...graph.findings.map(row => ({ memberPath: doc.path, pointer: row.pointer, keyword: row.code })));
          if (graph.truncated) report.diagnostics.push({ memberPath: doc.path, pointer: "", keyword: "SDK.RESOURCE_LIMIT" });
        }
      }
      const inventory = candidateInventory ? await inspectOstfpHostInventory(project) : undefined;
      console.log(JSON.stringify({ ...report, error: null, candidatePackage, inventory }));
      return report.diagnostics.length ? 1 : 0;
    } catch (error) {
      if (!(error instanceof SdkError)) throw error;
      console.log(JSON.stringify({ ...report, error: error.diagnostic }));
      return 1;
    }
  }
  const result = core ? validateCore(source) : await validateOstfp(source, limits);
  const { stage, diagnostics, error } = result;
  const availability = result.evidenceAvailability;
  console.log(JSON.stringify({ reportVersion: 1, stage, diagnostics, error,
    ...(availability?.unbound.length ? { evidenceAvailability: availability } : {}) }));
  return error || diagnostics.length ? 1 : 0;
}

process.exitCode = await main(process.argv.slice(2));
