import { ByteSequence, packageScore, readCoreNoteWindow, type OstfpLimits } from "ostf-sdk-development/core";
import {
  previewMusicXmlInitialTempo, stageMusicXmlInitialTempo,
  type MusicXmlTempoResult,
} from "ostf-sdk-development/conversion";
import { ProjectSyncClient, ProjectSyncHost } from "ostf-sdk-development/tools";
import { validateEditionOstfp } from "ostf-sdk-development/validation";

export async function reviewOpeningTempo(xml: Uint8Array, score: Uint8Array) {
  const limits: OstfpLimits = { maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 16 };
  const location = { measureId: "opening-measure", markId: "imported-tempo" };
  const host = new ProjectSyncHost("grouped-consumer", new Map([
    ["score", ByteSequence.capture(score, limits.maxExpandedBytes)],
  ]));
  const client = new ProjectSyncClient(host.subscribe("score"));
  const initial = client.snapshot;
  if (!initial) throw new Error("Missing authorized score view");
  const base = initial.view.copyBytes();
  const preview = await previewMusicXmlInitialTempo(xml, base, location);
  const result: MusicXmlTempoResult = await stageMusicXmlInitialTempo(xml, base, {
    ...location, expectedBaseSha256: preview.baseSha256, expectedSourceSha256: preview.sourceSha256,
  });
  if (result.status !== "complete") throw new Error("Opening tempo was not applied completely");
  host.publishCommitted(initial.projectRevision, new Map([["score", result.candidate]]));
  const notice = host.notice(initial.subscriptionId, initial.projectRevision);
  if (!notice || !client.notify(notice)) throw new Error("Missing score update");
  const request = client.readRequest();
  if (!request || !client.accept(host.read(request.subscriptionId, request.projectRevision))) {
    throw new Error("Updated score view was not accepted");
  }
  const updated = client.snapshot;
  if (!updated) throw new Error("Missing updated score view");
  const revisedScore = updated.view.copyBytes();
  const packageResult = await packageScore(revisedScore, limits, "grouped-consumer", "Grouped consumer");
  const validation = await validateEditionOstfp(packageResult.original.copyBytes(), limits);
  if (validation.error || !validation.project || validation.diagnostics.length) {
    throw new Error("Packaged score did not pass validation: " + JSON.stringify(validation.error ?? validation.diagnostics));
  }
  return {
    bpm: preview.playback.bpmDecimal, revision: updated.projectRevision,
    noteIds: readCoreNoteWindow(revisedScore, 0, 960, limits.maxExpandedBytes, 100).map(note => note.id),
    staged: result.candidate.copyBytes(), revisedScore, packagedScore: validation.project.score.original.copyBytes(),
  };
}
