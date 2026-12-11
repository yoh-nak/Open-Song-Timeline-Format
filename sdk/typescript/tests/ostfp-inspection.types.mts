import { inspectOstfp, type OstfpInspection } from "../src/index.js";
import type { OpenedOstfp } from "../src/core-entry.js";

type ReaderOperations =
  | "inspectFitAudioRegionFrame" | "inspectPlanSourceTicks" | "inspectFitAudioRegionFrames"
  | "inspectNativeAudioRegionFrames" | "inspectNativeAudioRegionPlacement" | "inspectNativeAudioRegionPlacements"
  | "inspectProductionSidechain" | "inspectProductionSidechains" | "inspectNativeSidechainBinding";

declare const existingInspection: Omit<OpenedOstfp, ReaderOperations>;
const base: OstfpInspection = existingInspection;

declare const opened: Awaited<ReturnType<typeof inspectOstfp>>;
const reader: Pick<OpenedOstfp, ReaderOperations> = opened;
void [base, reader];
