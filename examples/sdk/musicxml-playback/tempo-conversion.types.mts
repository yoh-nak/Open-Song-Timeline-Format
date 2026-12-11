import { ByteSequence, MusicXmlTempoError } from "ostf-sdk-development";
import {
  previewMusicXmlInitialTempo, stageMusicXmlInitialTempo,
  type MusicXmlInitialTempoPreview, type MusicXmlTempoOptions,
  type MusicXmlTempoResult, type MusicXmlTempoStageOptions,
} from "ostf-sdk-development/conversion";

export async function prepareOpeningTempo(xml: Uint8Array, score: Uint8Array): Promise<ByteSequence | undefined> {
  const location: MusicXmlTempoOptions = { measureId: "opening-measure", markId: "imported-tempo" };
  const preview: MusicXmlInitialTempoPreview = await previewMusicXmlInitialTempo(xml, score, location);
  const stage: MusicXmlTempoStageOptions = {
    ...location, expectedSourceSha256: preview.sourceSha256, expectedBaseSha256: preview.baseSha256,
  };
  const result: MusicXmlTempoResult = await stageMusicXmlInitialTempo(xml, score, stage);
  if (result.status === "rejected") {
    const candidate: undefined = result.candidate;
    return candidate;
  }
  const outputDigest: string = result.report.output.sha256;
  if (!outputDigest) throw new MusicXmlTempoError("candidate-mismatch", "Missing candidate digest.");
  return result.candidate;
}
