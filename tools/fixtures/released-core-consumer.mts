import {
  inspectOstfp, inspectOstfpVelocityEditScope, openProject, packageScore, readCoreNoteWindow,
  SdkError, writeOstfpNoteVelocities,
  type CoreInspection, type OstfpInspection, type OstfpLimits,
} from "ostf-sdk-development";

const limits: OstfpLimits = { maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 16 };

type Edition = "5.4.0" | "6.0.0";

function scoreOf(document: CoreInspection<Edition> | OstfpInspection<Edition>): CoreInspection<Edition> {
  return "score" in document ? document.score : document;
}

export async function editPackagedNote(scoreBytes: Uint8Array) {
  const packaged = await packageScore(scoreBytes, limits, "velocity-edit", "Velocity edit");
  const original = packaged.original.copyBytes();
  const scope = await inspectOstfpVelocityEditScope(original, limits);
  if (scope.packageReviewRequired || scope.reviews.length > 0) throw new Error("Unexpected package review");
  const target = { trackId: "lite.melody", clipId: "lite.clip.1" };
  const selection = ["lite.note.1.1"];
  const changes = [{ noteId: "lite.note.1.1", before: 80, after: 96 }];
  const edited = await writeOstfpNoteVelocities(original, scope.archiveIdentity, limits, target, selection, changes);
  const editedBytes = edited.copyBytes();
  const reopened = await inspectOstfp(editedBytes, limits);
  const selectedVelocity = (inspection: OstfpInspection<"5.4.0">) => {
    const score = JSON.parse(new TextDecoder().decode(inspection.score.original.copyBytes()));
    return score.tracks[0].clips[0].notes[0].velocity as number;
  };

  const updatedScope = await inspectOstfpVelocityEditScope(editedBytes, limits);
  const refusalCodes: string[] = [];
  for (const identity of [scope.archiveIdentity, updatedScope.archiveIdentity]) {
    try {
      await writeOstfpNoteVelocities(editedBytes, identity, limits, target, selection, changes);
    } catch (error) {
      if (!(error instanceof SdkError)) throw error;
      refusalCodes.push(error.diagnostic.code);
    }
  }
  return {
    originalVelocity: selectedVelocity(await inspectOstfp(original, limits)),
    editedVelocity: selectedVelocity(reopened),
    refusalCodes,
    originalArchive: original,
    retainedArchive: packaged.original.copyBytes(),
    editedArchive: editedBytes,
    editedScore: reopened.score.original.copyBytes(),
  };
}

export async function readScoreAndProject(scoreBytes: Uint8Array, projectBytes: Uint8Array) {
  const score = scoreOf(await openProject(scoreBytes, limits));
  const project = await openProject(projectBytes, limits);
  if (!("score" in project)) throw new Error("Expected an OSTFP project");
  const packaged: OstfpInspection<Edition> = await packageScore(score.original.copyBytes(), limits, "example", "Example");
  const readPitches = (input: CoreInspection<Edition>): number[] =>
    readCoreNoteWindow(input.original.copyBytes(), 0, 960, 65536, 1000).map(note => {
      if (note.pitch === undefined) throw new Error("Expected a pitched note");
      return note.pitch;
    });
  return {
    score: readPitches(score),
    project: readPitches(scoreOf(project)),
    repackaged: readPitches(scoreOf(packaged)),
    retainedScore: packaged.score.original.copyBytes(),
  };
}
