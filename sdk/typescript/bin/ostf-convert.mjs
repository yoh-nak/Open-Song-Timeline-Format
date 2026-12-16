#!/usr/bin/env node
import { pathToFileURL } from "node:url";
import { extractOstfpInterchangeOriginal, extractOstfpMigrationReviewCompanions, inspectDraftAudioRenderProvenance, inspectNativeOstfpCandidate, inspectNativeOstfpDraft, inspectOstfpMigrationSource, migrateOstfpToNativeDraft,
  convertOstfpToLite, LiteCollapseError,
  migrateDraftCoreToCandidate, migrateDraftOstfpToCandidate, planNativeOstfpMigration, projectCandidateCoreToBaseline, projectCandidateOstfpToBaseline,
  appendCandidateHistorySnapshot, appendCandidateHistorySnapshotAndReissueEvidence, restoreCandidateHistorySnapshot, restoreCandidateMigrationSource, restoreDraftHistorySnapshot, restoreDraftMigrationSource, SdkError,
  ByteSequence, replaceCandidateCoreTitle, setCandidateCoreSubtitle, replaceCandidateScoreTitle, replaceCandidatePackageTitleAndReissueEvidence, setCandidateScoreSubtitle, validateBaselineAudioRenderProjections, validateDraftAudioRenderMigrations, verifyCandidateAudioRenderMigration } from "../dist/index.js";
import { limits, readBounded, writeNew } from "./cli-input.mjs";
import { parseJson } from "../dist/json.js";

const usage = [
  "Usage: ostf-convert extract-original FILE.ostfp SOURCE_ID OUTPUT",
  "       ostf-convert collapse-package-lite FILE.ostfp OUTPUT.ostfl [--wrapper-project-id ID]",
  "       ostf-convert extract-migration-review FILE.ostfp MEMBER_PATH OUTPUT",
  "       ostf-convert restore-source DRAFT.ostfp OUTPUT",
  "       ostf-convert restore-candidate-source CANDIDATE.ostfp OUTPUT",
  "       ostf-convert restore-snapshot DRAFT.ostfp HISTORY_ID OUTPUT",
  "       ostf-convert append-candidate-snapshot CANDIDATE.ostfp HISTORY_ID MEMBER_PATH OUTPUT",
  "       ostf-convert append-candidate-snapshot-with-evidence CANDIDATE.ostfp HISTORY_ID MEMBER_PATH GENERATION_ID_OR_DASH REPRODUCIBILITY_ID_OR_DASH OUTPUT",
  "       ostf-convert restore-candidate-snapshot CANDIDATE.ostfp HISTORY_ID OUTPUT",
  "       ostf-convert plan-migration FILE.ostfp [--archive-reproducibility PATH] [--archive-generation PATH] [--archive-optional-supplement PATH] [--reissue-audio-renders]",
  "       ostf-convert migrate-draft FILE.ostfp OUTPUT [--archive-reproducibility PATH] [--archive-generation PATH] [--archive-optional-supplement PATH] [--reissue-audio-renders]",
  "       ostf-convert migrate-candidate DRAFT.ostfp OUTPUT [--reissue-audio-renders]",
  "       ostf-convert migrate-candidate-core DRAFT.ostf OUTPUT",
  "       ostf-convert project-candidate-core CANDIDATE.ostf OUTPUT",
  "       ostf-convert project-candidate CANDIDATE.ostfp OUTPUT [--max-archived-evidence-bytes N] [--prepared-session FILE.json]",
  "       ostf-convert extract-candidate-evidence CANDIDATE.ostfp MEMBER_PATH OUTPUT",
  "       ostf-convert set-candidate-core-title CANDIDATE.ostf TITLE OUTPUT",
  "       ostf-convert set-candidate-core-subtitle CANDIDATE.ostf SUBTITLE OUTPUT",
  "       ostf-convert remove-candidate-core-subtitle CANDIDATE.ostf OUTPUT",
  "       ostf-convert reissue-candidate-package-title CANDIDATE.ostfp TITLE GENERATION_ID_OR_DASH REPRODUCIBILITY_ID_OR_DASH OUTPUT",
  "       ostf-convert set-candidate-score-title CANDIDATE.ostfp TITLE OUTPUT",
  "       ostf-convert set-candidate-score-subtitle CANDIDATE.ostfp SUBTITLE OUTPUT",
  "       ostf-convert remove-candidate-score-subtitle CANDIDATE.ostfp OUTPUT",
  "       ostf-convert verify-render-migrations DRAFT.ostfp",
  "       ostf-convert verify-candidate-render CANDIDATE.ostfp HISTORY_ID",
  "       ostf-convert verify-candidate-render-projection BASELINE.ostfp CANDIDATE.ostfp [--max-archived-evidence-bytes N] [--prepared-session FILE.json]",
  "       ostf-convert trace-render DRAFT.ostfp RENDER_ID [--max-hops N]",
].join("\n");

function readMigrationOptions(args) {
  const options = {};
  const pathOptions = new Map([["--archive-reproducibility", "archiveReproducibilityPath"], ["--archive-generation", "archiveGenerationPath"],
    ["--archive-optional-supplement", "archiveOptionalSupplementPath"]]);
  for (let i = 0; i < args.length; i++) {
    const flag = args[i];
    const pathOption = pathOptions.get(flag);
    if (flag === "--reissue-audio-renders" && !options.reissueAudioRenders) {
      options.reissueAudioRenders = true;
    } else if (pathOption && options[pathOption] === undefined && args[i + 1] && !args[i + 1].startsWith("--")) {
      options[pathOption] = args[++i];
    } else {
      return null;
    }
  }
  return options;
}

function readProjectionOptions(args) {
  if (args.length % 2) return null;
  const options = {};
  for (let index = 0; index < args.length; index += 2) {
    const [flag, value] = args.slice(index, index + 2);
    if (flag === "--max-archived-evidence-bytes" && options.maxArchivedEvidenceBytes === undefined &&
        /^[0-9]+$/u.test(value) && Number.isSafeInteger(Number(value))) {
      options.maxArchivedEvidenceBytes = Number(value);
    } else if (flag === "--prepared-session" && !options.sessionFile && value && !value.startsWith("--")) {
      options.sessionFile = value;
    } else return null;
  }
  return options;
}

async function resolveProjectionOptions(parsed) {
  const { sessionFile, ...options } = parsed;
  if (sessionFile) {
    const value = parseJson(await readBounded(sessionFile));
    if (!value || Object.keys(value).length !== 2 || !Array.isArray(value.participants) ||
        !Number.isSafeInteger(value.maxDocumentBytes) || value.maxDocumentBytes < 1) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Expected participants and a positive maxDocumentBytes in the prepared session options.");
    }
    options.preparedSession = value;
  }
  return options;
}

async function auditRenderMigrations(source) {
  try {
    return await validateDraftAudioRenderMigrations(source, limits, limits);
  } catch (error) {
    if (!(error instanceof SdkError)) throw error;
    return { verified: [], diagnostics: [{ ...error.diagnostic, documentPath: null, pointer: null }] };
  }
}

async function main(args) {
  if (args.length === 1 && ["-h", "--help"].includes(args[0])) {
    console.log(usage);
    return 0;
  }
  const [operation, input] = args;
  const collapsePackage = operation === "collapse-package-lite" &&
    (args.length === 3 || (args.length === 5 && args[3] === "--wrapper-project-id" && !!args[4]));
  const extractReview = operation === "extract-migration-review" && args.length === 4;
  const restore = operation === "restore-source" && args.length === 3;
  const restoreCandidate = operation === "restore-candidate-source" && args.length === 3;
  const restoreSnapshot = args.length === 4
    ? operation === "restore-candidate-snapshot" ? restoreCandidateHistorySnapshot
      : operation === "restore-snapshot" ? restoreDraftHistorySnapshot : null
    : null;
  const verifyRenders = operation === "verify-render-migrations" && args.length === 2;
  const verifyCandidate = operation === "verify-candidate-render" && args.length === 3 && !!args[2];
  const removeCoreSubtitle = operation === "remove-candidate-core-subtitle" && args.length === 3;
  const editCandidateCore = removeCoreSubtitle ||
    (["set-candidate-core-title", "set-candidate-core-subtitle"].includes(operation) && args.length === 4);
  const setSubtitle = operation === "set-candidate-score-subtitle" && args.length === 4;
  const removeSubtitle = operation === "remove-candidate-score-subtitle" && args.length === 3;
  const appendSnapshot = operation === "append-candidate-snapshot" && args.length === 5;
  const reissueSnapshot = operation === "append-candidate-snapshot-with-evidence" && args.length === 7;
  const reissueTitle = operation === "reissue-candidate-package-title" && args.length === 6;
  const editCandidate = (operation === "set-candidate-score-title" && args.length === 4) || setSubtitle || removeSubtitle;
  const candidateCore = ["migrate-candidate-core", "project-candidate-core"].includes(operation) && args.length === 3;
  const projectionOptions = operation === "project-candidate" && args.length >= 3 ? readProjectionOptions(args.slice(3)) : null;
  const projectCandidate = projectionOptions !== null;
  const replayOptions = operation === "verify-candidate-render-projection" && args.length >= 3
    ? readProjectionOptions(args.slice(3)) : null;
  const extractCandidateEvidence = operation === "extract-candidate-evidence" && args.length === 4;
  const maxHops = args.length === 3 ? 16 : Number(args[4]);
  const trace = operation === "trace-render" && !!args[2] && (args.length === 3 ||
    (args.length === 5 && args[3] === "--max-hops" && /^[0-9]+$/u.test(args[4]) && Number.isSafeInteger(maxHops)));
  const planOnly = operation === "plan-migration";
  const migrate = operation === "migrate-draft";
  const candidate = operation === "migrate-candidate" &&
    (args.length === 3 || (args.length === 4 && args[3] === "--reissue-audio-renders"));
  const required = planOnly ? 2 : 3;
  const options = (planOnly || migrate) && args.length >= required ? readMigrationOptions(args.slice(required)) : null;
  const migrationCommand = options !== null;
  if (!collapsePackage && !extractReview && !restore && !restoreCandidate && !restoreSnapshot && !verifyRenders && !verifyCandidate && !trace &&
      !migrationCommand && !candidate && !appendSnapshot && !reissueSnapshot && !reissueTitle && !editCandidate && !editCandidateCore && !candidateCore && !projectCandidate && replayOptions === null && !extractCandidateEvidence &&
      (args.length !== 4 || operation !== "extract-original")) {
    console.error(usage);
    return 2;
  }
  try {
    const source = await readBounded(input);
    if (collapsePackage) {
      const output = args[2];
      const result = await convertOstfpToLite(source, limits, args[4] ?? null, limits.maxExpandedBytes, 250000,
        { sourceUri: pathToFileURL(input).href, outputUri: pathToFileURL(output).href });
      await writeNew(output, result.output.copyBytes());
      console.log(JSON.stringify(result.report));
    } else if (extractReview) {
      const [, , path, output] = args;
      const report = await extractOstfpMigrationReviewCompanions(source, limits, limits.maxExpandedBytes);
      const entry = report.entries.find(item => item.blocker.path === path);
      if (!entry) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "No migration review member at the selected path.");
      await writeNew(output, entry.bytes.copyBytes());
      console.log(JSON.stringify({ reportVersion: 1, operation, path, code: entry.blocker.code,
        sourceIdentity: report.originalIdentity, identity: entry.identity }));
    } else if (trace) {
      const draft = await inspectNativeOstfpDraft(source, limits);
      const result = await inspectDraftAudioRenderProvenance(draft, args[2], { historyLimits: limits, maxHops,
        maxTotalArchiveBytes: 64 * 1024 * 1024, maxTotalExpandedBytes: 256 * 1024 * 1024 });
      console.log(JSON.stringify({ reportVersion: 1, operation, ...result }));
      return result.status === "baseline" ? 0 : 1;
    } else if (verifyRenders) {
      const { verified, diagnostics } = await auditRenderMigrations(source);
      const status = diagnostics.length ? "invalid" : verified.length ? "verified" : "absent";
      console.log(JSON.stringify({ reportVersion: 1, operation, status, verified, diagnostics }));
      return status === "verified" ? 0 : 1;
    } else if (replayOptions !== null) {
      const candidateBytes = await readBounded(args[2]);
      const { verified, diagnostics } = await validateBaselineAudioRenderProjections(source, limits,
        candidateBytes, limits, { ...await resolveProjectionOptions(replayOptions), candidateSource: true });
      const status = diagnostics.length ? "invalid" : verified.length ? "verified" : "absent";
      const records = verified.map(({ draftIdentity, ...record }) => ({ ...record, sourceIdentity: draftIdentity }));
      console.log(JSON.stringify({ reportVersion: 1, operation, status, verified: records, diagnostics }));
      return status === "verified" ? 0 : 1;
    } else if (verifyCandidate) {
      const report = { reportVersion: 1, operation };
      try {
        const verified = await verifyCandidateAudioRenderMigration(source, limits, args[2], limits);
        console.log(JSON.stringify({ ...report, status: "verified", verified, error: null }));
        return 0;
      } catch (error) {
        if (!(error instanceof SdkError)) throw error;
        console.log(JSON.stringify({ ...report, status: "invalid", verified: null, error: error.diagnostic }));
        return 1;
      }
    } else if (extractCandidateEvidence) {
      const project = await inspectNativeOstfpCandidate(source, limits);
      const [, , path, output] = args;
      const { documents } = JSON.parse(new TextDecoder().decode(project.readMember("manifest.json").copyBytes()));
      const descriptor = documents.find(row => row.path === path && ["generation", "reproducibility"].includes(row.role));
      if (!descriptor) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "No candidate evidence at the selected path.");
      const member = project.readMember(path);
      await writeNew(output, member.copyBytes());
      console.log(JSON.stringify({ reportVersion: 1, operation, path, role: descriptor.role,
        sourceIdentity: await project.original.identify(), identity: await member.identify() }));
    } else if (projectCandidate) {
      const options = await resolveProjectionOptions(projectionOptions);
      const result = await projectCandidateOstfpToBaseline(source, limits, options);
      const archivedEvidence = result.archivedEvidence?.entries.map(({ blocker, identity }) =>
        ({ path: blocker.path, role: blocker.role, identity }));
      await writeNew(args[2], result.output.copyBytes());
      console.log(JSON.stringify({ reportVersion: 1, operation, sourceIdentity: result.originalIdentity,
        identity: result.outputIdentity, targetPackageVersion: "1.4.0", targetScoreVersion: result.inspection.score.version,
        omittedHistoryIds: result.omittedHistoryIds, ...(archivedEvidence === undefined ? {} : { archivedEvidence }),
        ...(result.preparedSession === undefined ? {} : { preparedSession: {
          identity: result.preparedSession.outputIdentity, anchor: result.preparedSession.anchor,
        } }) }));
    } else if (candidateCore) {
      const convert = operation === "migrate-candidate-core" ? migrateDraftCoreToCandidate : projectCandidateCoreToBaseline;
      const result = await convert(source, limits.maxArchiveBytes);
      await writeNew(args[2], result.output.copyBytes());
      console.log(JSON.stringify({ reportVersion: 1, operation, sourceIdentity: result.originalIdentity,
        identity: result.outputIdentity, targetScoreVersion: result.inspection.version }));
    } else if (editCandidateCore) {
      const sourceIdentity = await ByteSequence.capture(source, limits.maxArchiveBytes).identify();
      const output = operation === "set-candidate-core-title"
        ? await replaceCandidateCoreTitle(source, sourceIdentity, args[2], limits.maxArchiveBytes)
        : await setCandidateCoreSubtitle(source, sourceIdentity, removeCoreSubtitle ? null : args[2], limits.maxArchiveBytes);
      await writeNew(args.at(-1), output.copyBytes());
      console.log(JSON.stringify({ reportVersion: 1, operation, sourceIdentity, identity: await output.identify() }));
    } else if (appendSnapshot) {
      const [, , historyId, path, output] = args;
      const result = await appendCandidateHistorySnapshot(source, limits, historyId, path);
      await writeNew(output, result.output.copyBytes());
      console.log(JSON.stringify({ reportVersion: 1, operation, historyId, path,
        sourceIdentity: await result.original.identify(), identity: result.outputIdentity }));
    } else if (reissueTitle || reissueSnapshot) {
      const [generation, reproducibility, output] = args.slice(-3);
      const ids = { ...(generation === "-" ? {} : { generation }),
        ...(reproducibility === "-" ? {} : { reproducibility }) };
      const result = reissueSnapshot
        ? await appendCandidateHistorySnapshotAndReissueEvidence(source, limits, args[2], args[3], ids, limits.maxExpandedBytes)
        : await replaceCandidatePackageTitleAndReissueEvidence(source, limits, args[2], ids, limits.maxExpandedBytes);
      const reissued = result.reissued.map(({ role, path, oldId, id, identity }) => ({ role, path, oldId, id, identity }));
      await writeNew(output, result.output.copyBytes());
      console.log(JSON.stringify({ reportVersion: 1, operation, sourceIdentity: await result.original.identify(),
        identity: await result.output.identify(), reissued, ...(reissueSnapshot ? { historyId: args[2], path: args[3] } : {}) }));
    } else if (editCandidate) {
      const result = setSubtitle || removeSubtitle
        ? await setCandidateScoreSubtitle(source, limits, removeSubtitle ? null : args[2])
        : await replaceCandidateScoreTitle(source, limits, args[2]);
      const report = { reportVersion: 1, operation, sourceIdentity: await result.original.identify(),
        identity: await result.output.identify(), rebound: result.rebound };
      await writeNew(args.at(-1), result.output.copyBytes());
      console.log(JSON.stringify(report));
    } else if (candidate) {
      const result = await migrateDraftOstfpToCandidate(source, limits, { reissueAudioRenders: args.length === 4 });
      await writeNew(args[2], result.output.copyBytes());
      console.log(JSON.stringify({ reportVersion: 1, operation, sourceIdentity: result.originalIdentity,
        identity: result.outputIdentity, targetPackageVersion: "2.0.0", targetScoreVersion: result.inspection.score.version }));
    } else if (migrationCommand) {
      const plan = planNativeOstfpMigration(await inspectOstfpMigrationSource(source, limits), options);
      const report = { reportVersion: 1, operation, eligible: plan.eligible, blockers: plan.blockers,
        sourceIdentity: plan.historyIdentity, targetPackageVersion: plan.targetPackageVersion,
        targetScoreVersion: plan.targetScoreVersion, archiveReproducibilityPath: plan.archiveReproducibilityPath ?? null,
        archiveGenerationPath: plan.archiveGenerationPath ?? null, reissueAudioRenders: plan.reissueAudioRenders,
        ...(plan.archiveOptionalSupplementPath === undefined ? {} : { archiveOptionalSupplementPath: plan.archiveOptionalSupplementPath }) };
      if (!plan.eligible || planOnly) {
        console.log(JSON.stringify(report));
        return plan.eligible ? 0 : 1;
      }
      const result = await migrateOstfpToNativeDraft(source, limits, options);
      await writeNew(args[2], result.output.copyBytes());
      console.log(JSON.stringify({ ...report, identity: result.outputIdentity }));
    } else if (restore || restoreCandidate || restoreSnapshot) {
      const result = restoreSnapshot ? await restoreSnapshot(source, limits, args[2], limits)
        : await (restoreCandidate ? restoreCandidateMigrationSource : restoreDraftMigrationSource)(source, limits, limits);
      await writeNew(args[restoreSnapshot ? 3 : 2], result.output.copyBytes());
      console.log(JSON.stringify({ reportVersion: 1, operation, historyId: result.historyId, identity: result.outputIdentity }));
    } else {
      const [, , sourceId, output] = args;
      const result = await extractOstfpInterchangeOriginal(source, limits, sourceId);
      await writeNew(output, result.output.copyBytes());
      console.log(JSON.stringify({ reportVersion: 1, operation, sourceId, resourceId: result.resourceId,
        mediaType: result.mediaType, identity: result.identity }));
    }
    return 0;
  } catch (error) {
    if (error instanceof LiteCollapseError && error.report) console.log(JSON.stringify(error.report));
    else if (error instanceof SdkError) console.error(`${error.diagnostic.code}: ${error.diagnostic.message}`);
    else if (error?.code === "EEXIST") console.error("CLI.OUTPUT_EXISTS: Output already exists.");
    else if (error?.syscall === "link")
      console.error("CLI.IO: Could not publish the new output. Choose a destination that supports hard links and is writable.");
    else if (typeof error?.code === "string" && error.syscall) console.error("CLI.IO: Could not read input or create output.");
    else throw error;
    return 1;
  }
}

process.exitCode = await main(process.argv.slice(2));
