#!/usr/bin/env node
import { limits, readBounded } from "./cli-input.mjs";
import { SdkError, validateCoreInterchange, validateCoreResourceStructure, validateCoreSongReferences, validateCoreSpecialTrackReferences, validateCoreTakeGroups, validateOstfp } from "../dist/index.js";

const usage = "Usage: ostf-validate FILE.ostfp | ostf-validate --core FILE.ostf";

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
  const core = args.length === 2 && args[0] === "--core";
  if (!core && (args.length !== 1 || args[0] === "--core")) {
    console.error(usage);
    return 2;
  }
  let source;
  try {
    source = await readBounded(args[core ? 1 : 0]);
  } catch (error) {
    const diagnostic = error instanceof SdkError ? error.diagnostic
      : { code: "CLI.IO", message: "Could not read the input file." };
    console.log(JSON.stringify({ reportVersion: 1, stage: "input", diagnostics: [], error: diagnostic }));
    return 2;
  }
  const result = core ? validateCore(source) : await validateOstfp(source, limits);
  const { stage, diagnostics, error } = result;
  const availability = result.evidenceAvailability;
  console.log(JSON.stringify({ reportVersion: 1, stage, diagnostics, error,
    ...(availability?.unbound.length ? { evidenceAvailability: availability } : {}) }));
  return error || diagnostics.length ? 1 : 0;
}

process.exitCode = await main(process.argv.slice(2));
