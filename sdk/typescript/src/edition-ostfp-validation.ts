import { SdkError } from "./errors.js";
import type { Diagnostic } from "./errors.js";
import type { ByteSequence } from "./index.js";
import { inspectEditionGenerationContext } from "./generation_exchange.js";
import { validateReproducibilityGraph } from "./implementation-profile.js";
import { parseJson } from "./json.js";
import { inspectEditionOstfpForValidation } from "./package.js";
import type { OstfpInspection } from "./package.js";
import { inspectCoreTakeGroups } from "./validation.js";
import type { OstfpLimits } from "./zip.js";

/** Result and available locations from the bounded 6.0 package checks. */
export interface EditionOstfpValidationReport {
  readonly project: OstfpInspection<"6.0.0"> | null;
  readonly diagnostics: readonly Readonly<{ memberPath: string; pointer: string; keyword: string }>[];
  readonly error: Readonly<Diagnostic> | null;
  readonly errorMemberPath: string | null;
  readonly errorPointer: string | null;
}

/** Check a 6.0 OSTFP's bound members, Take Groups, Generation Context and Reproducibility graph. */
export async function validateEditionOstfp(
  source: Uint8Array, limits: OstfpLimits,
): Promise<EditionOstfpValidationReport> {
  let project: EditionOstfpValidationReport["project"] = null;
  let memberPath: string | null = null;
  const diagnostics: Array<EditionOstfpValidationReport["diagnostics"][number]> = [];
  function reportGraph(path: string, data: ByteSequence): void {
    const graph = validateReproducibilityGraph(data.copyBytes(), limits.maxExpandedBytes, 32);
    for (const { code, pointer } of graph.findings) {
      diagnostics.push(Object.freeze({ memberPath: path, pointer, keyword: code }));
    }
    if (graph.truncated) diagnostics.push(Object.freeze({ memberPath: path, pointer: "", keyword: "SDK.RESOURCE_LIMIT" }));
  }
  try {
    project = await inspectEditionOstfpForValidation(source, limits, (path, reproducibility) => {
      memberPath = path;
      if (path !== null && reproducibility !== undefined) {
        try {
          reportGraph(path, reproducibility);
        } catch (error) {
          // Keep the package reader's original rejection if the graph cannot be inspected.
          if (!(error instanceof SdkError)) throw error;
        }
      }
    });
    memberPath = project.scorePath;
    for (const { code, pointer } of inspectCoreTakeGroups(project.score, 100000).diagnostics) {
      diagnostics.push(Object.freeze({ memberPath, pointer, keyword: code }));
    }
    memberPath = "manifest.json";
    const manifest = parseJson(project.readMember(memberPath).copyBytes()) as {
      documents: Array<{ role: string; family: string; path: string }>;
    };
    for (const doc of manifest.documents) {
      memberPath = doc.path;
      if (doc.role === "generation" && doc.family === "OSTF-Generative-Music") {
        const context = await inspectEditionGenerationContext(project, limits);
        for (const { code, pointer } of context.diagnostics) {
          diagnostics.push(Object.freeze({ memberPath, pointer, keyword: code }));
        }
      }
      if (doc.role === "reproducibility" && doc.family === "OSTF-Reproducibility") {
        reportGraph(memberPath, project.readMember(memberPath));
      }
    }
  } catch (error) {
    if (!(error instanceof SdkError)) throw error;
    return Object.freeze({ project, diagnostics: Object.freeze(diagnostics), error: error.diagnostic,
      errorMemberPath: memberPath, errorPointer: error.pointer ?? null });
  }
  return Object.freeze({ project, diagnostics: Object.freeze(diagnostics), error: null,
    errorMemberPath: null, errorPointer: null });
}
